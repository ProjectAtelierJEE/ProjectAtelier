import { useEffect, useState } from "react";
import { api } from "../api.js";
import { formatDate } from "../format.js";
import Badge from "../components/Badge.jsx";
import Message from "../components/Message.jsx";

export default function MesInscriptionsPage({ idEtudiant }) {
  const [inscriptions, setInscriptions] = useState([]);
  const [message, setMessage] = useState(null);

  function load() {
    api.mesInscriptions(idEtudiant)
      .then(setInscriptions)
      .catch((e) => setMessage({ type: "error", text: e.message }));
  }

  useEffect(load, [idEtudiant]);

  async function annuler(inscription) {
    if (!window.confirm(`Se désister de ${inscription.nom_groupe} ?`)) return;
    try {
      await api.annuler(inscription.id_inscription);
      setMessage({ type: "success", text: "Votre inscription est annulée." });
      load();
    } catch (e) {
      setMessage({ type: "error", text: e.message });
    }
  }

  return (
    <section>
      <h1 className="mb-1 text-2xl font-semibold text-ocean-800">Mes inscriptions</h1>
      <p className="mb-6">Suivez votre statut et votre place dans la liste d'attente.</p>

      <Message message={message} />

      {inscriptions.length === 0 && (
        <p>Vous n'avez pas encore d'inscription. Rendez-vous dans « Ateliers ».</p>
      )}

      <div className="space-y-4">
        {inscriptions.map((i) => (
          <article
            key={i.id_inscription}
            className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-ocean-200 bg-white p-5"
          >
            <div>
              <h2 className="font-semibold text-ocean-800">{i.atelier}</h2>
              <p>{i.nom_groupe}</p>
              <p className="text-sm capitalize">{formatDate(i.date_atelier)}</p>
              {i.status === "ATTENTE" && (
                <p className="mt-1 text-sm font-medium text-amber-800">
                  Position dans la liste d'attente : {i.position_attente}
                </p>
              )}
            </div>
            <div className="flex items-center gap-3">
              <Badge status={i.status} />
              {i.status !== "ANNULEE" && (
                <button
                  onClick={() => annuler(i)}
                  className="rounded-lg border border-ocean-400 px-4 py-2 text-ocean-800 hover:bg-ocean-100"
                >
                  Se désister
                </button>
              )}
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}
