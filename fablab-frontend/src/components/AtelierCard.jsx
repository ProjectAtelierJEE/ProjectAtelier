import { useState } from "react";
import { api } from "../api.js";
import { formatDate } from "../format.js";
import Badge from "./Badge.jsx";

export default function AtelierCard({ atelier, idEtudiant, onMessage }) {
  const [open, setOpen] = useState(false);
  const [groupes, setGroupes] = useState([]);
  const [loading, setLoading] = useState(false);
  const [registeredGroupIds, setRegisteredGroupIds] = useState(() => new Set());
  const [submittingGroupIds, setSubmittingGroupIds] = useState(() => new Set());

  async function loadGroupes() {
    setLoading(true);
    try {
      const [nextGroupes, inscriptions] = await Promise.all([
        api.groupes(atelier.id_atelier),
        api.mesInscriptions(idEtudiant),
      ]);
      setGroupes(nextGroupes);
      setRegisteredGroupIds(new Set(
        inscriptions
          .filter((inscription) => inscription.status !== "ANNULEE")
          .map((inscription) => inscription.id_groupe)
      ));
    } catch (e) {
      onMessage({ type: "error", text: e.message });
    } finally {
      setLoading(false);
    }
  }

  function toggle() {
    if (!open) loadGroupes();
    setOpen(!open);
  }

  async function inscrire(groupe) {
    if (groupe.status === "FERMEE" || registeredGroupIds.has(groupe.id_groupe)
      || submittingGroupIds.has(groupe.id_groupe)) return;

    setSubmittingGroupIds((current) => new Set(current).add(groupe.id_groupe));
    try {
      const { statut } = await api.inscrire(idEtudiant, groupe.id_groupe);
      setRegisteredGroupIds((current) => new Set(current).add(groupe.id_groupe));
      onMessage(
        statut === "CONFIRMEE"
          ? { type: "success", text: `Place confirmée dans ${groupe.nom_groupe}.` }
          : { type: "info", text: `${groupe.nom_groupe} est complet : vous êtes sur la liste d'attente.` }
      );
      loadGroupes(); // refresh the available seats
    } catch (e) {
      onMessage({ type: "error", text: e.message });
    } finally {
      setSubmittingGroupIds((current) => {
        const next = new Set(current);
        next.delete(groupe.id_groupe);
        return next;
      });
    }
  }

  return (
    <article className="rounded-xl border border-ocean-200 bg-white">
      <button
        onClick={toggle}
        className="flex w-full items-center justify-between p-5 text-left"
        aria-expanded={open}
      >
        <h2 className="text-lg font-semibold text-ocean-800">{atelier.titre}</h2>
        <span className="text-ocean-500">{open ? "Masquer les groupes" : "Voir les groupes"}</span>
      </button>

      {open && (
        <div className="border-t border-ocean-200 p-5">
          {loading && <p>Chargement…</p>}
          {!loading && groupes.length === 0 && <p>Aucun groupe n'est proposé pour cet atelier.</p>}

          <ul className="space-y-3">
            {groupes.map((g) => (
              <li
                key={g.id_groupe}
                className="flex flex-wrap items-center justify-between gap-3 rounded-lg bg-ocean-50 p-4"
              >
                <div>
                  <p className="font-medium">{g.nom_groupe}</p>
                  <p className="text-sm capitalize text-ocean-800">{formatDate(g.date_atelier)}</p>
                  <p className="mt-1 text-sm">
                    {g.places_disponibles > 0
                      ? `${g.places_disponibles} place(s) sur ${g.capacite}`
                      : "Complet : liste d'attente disponible"}
                  </p>
                </div>
                <div className="flex items-center gap-3">
                  <Badge status={g.status} />
                  {g.status !== "FERMEE" && (
                    <button
                      onClick={() => inscrire(g)}
                      disabled={registeredGroupIds.has(g.id_groupe)
                        || submittingGroupIds.has(g.id_groupe)}
                      className="rounded-lg bg-ocean-500 px-4 py-2 font-medium text-white
                                 hover:bg-ocean-600 disabled:cursor-not-allowed disabled:bg-slate-300"
                    >
                      {registeredGroupIds.has(g.id_groupe)
                        ? "Déjà inscrit"
                        : submittingGroupIds.has(g.id_groupe)
                          ? "Inscription..."
                            : g.places_disponibles > 0 ? "S'inscrire" : "Rejoindre la liste d'attente"}
                    </button>
                  )}
                </div>
              </li>
            ))}
          </ul>
        </div>
      )}
    </article>
  );
}
