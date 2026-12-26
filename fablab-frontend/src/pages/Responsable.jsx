import { useState } from "react";
import {
  Boxes,
  Layers,
  Users,
  GraduationCap,
  LogOut,
  Plus,
  Search,
  Pencil,
  Trash2,
  RefreshCw,
  Lock,
  LockOpen,
  X,
  Box,
  Cpu,
  CodeXml,
  CircuitBoard,
  Wrench,
} from "lucide-react";
import Message from "../components/Message";
import { formatDate } from "../format";

const sections = {
  ateliers: {
    label: "Ateliers",
    singular: "un atelier",
    icon: Layers,
    fields: [["titre", "Titre"]],
  },
  groupes: {
    label: "Groupes",
    singular: "un groupe",
    icon: Users,
    fields: [
      ["nom_groupe", "Nom du groupe"],
      ["id_atelier", "Atelier", "select"],
      ["date_atelier", "Date et heure", "datetime-local"],
      ["capacite", "Capacité", "number"],
    ],
  },
  etudiants: {
    label: "Étudiants",
    singular: "un étudiant",
    icon: GraduationCap,
    fields: [
      ["prenom", "Prénom"],
      ["nom", "Nom"],
      ["email", "Adresse e-mail", "email"],
      ["filiere", "Filière"],
      ["password", "Mot de passe (8 caractères minimum)", "password"],
    ],
  },
};
const icons = [Box, Cpu, CodeXml, CircuitBoard, Wrench];
const normalize = (s) =>
  s
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
const nameOf = (r) => r.titre || r.nom_groupe || r.prenom + " " + r.nom;

export default function Responsable({ initial, client, logout }) {
  const [data, setData] = useState(initial);
  const [tab, setTab] = useState("ateliers");
  const [query, setQuery] = useState("");
  const [modal, setModal] = useState(null);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState(null);
  const section = sections[tab];
  const idField = "id_" + tab.slice(0, -1);
  const group = tab === "groupes",
    student = tab === "etudiants";
  const title = (r) =>
    data.ateliers.find((a) => a.id_atelier === r.id_atelier)?.titre;
  const rows = data[tab].filter((r) =>
    normalize([nameOf(r), title(r), r.email, r.filiere].join(" ")).includes(
      normalize(query.trim()),
    ),
  );
  const editing = modal?.row[idField];
  function close() {
    setModal(null);
    setMessage(null);
  }
  function open(row = {}, remove = false) {
    setMessage(null);
    setModal({ row, remove });
  }

  async function refresh(success) {
    setBusy(true);
    try {
      setData(await client.load());
      setMessage(success ? { type: "success", text: success } : null);
    } catch (e) {
      setMessage({
        type: "error",
        text: (success ? success + " Actualisez la liste. " : "") + e.message,
      });
    } finally {
      setBusy(false);
    }
  }

  async function submit(e) {
    e.preventDefault();
    const values = Object.fromEntries(new FormData(e.currentTarget));
    for (const field in values)
      if (field !== "password") values[field] = values[field].trim();
    if (values.email) values.email = values.email.toLowerCase();
    if (group && !modal.remove) {
      values.capacite = Number(values.capacite);
      values.id_atelier = Number(values.id_atelier);
    }
    setBusy(true);
    try {
      await client.save(tab, editing, modal.remove ? undefined : values);
      close();
      setQuery("");
      await refresh(
        modal.remove ? "Suppression effectuée." : "Enregistrement effectué.",
      );
    } catch (error) {
      setMessage({ type: "error", text: error.message });
      setBusy(false);
    }
  }

  async function toggleGroupStatus(row) {
    const status = row.status === "OUVERT" ? "FERMEE" : "OUVERT";
    setBusy(true);
    try {
      await client.setGroupStatus(row.id_groupe, status);
      await refresh(status === "FERMEE" ? "Inscriptions closes." : "Groupe ouvert.");
    } catch (error) {
      setMessage({ type: "error", text: error.message });
      setBusy(false);
    }
  }

  return (
    <div className="manager">
      <header>
        <div className="wrap strip">
          <strong>
            <Boxes size={31} /> Samedis du FabLab
          </strong>
          <button disabled={busy} onClick={logout}>
            <LogOut /> Déconnexion
          </button>
        </div>
      </header>
      <main className="wrap">
        <h1>Espace responsable</h1>
        <nav>
          {Object.entries(sections).map(([key, { label, icon: Icon }]) => (
            <button
              key={key}
              disabled={busy}
              aria-pressed={key === tab}
              onClick={() => {
                setTab(key);
                setQuery("");
                setMessage(null);
              }}
            >
              <Icon />
              {label}
              <b>{data[key].length}</b>
            </button>
          ))}
        </nav>
        {!modal && <Message message={message} />}
        <section>
          <div className="strip tools">
            <label>
              <Search />
              <input
                type="search"
                aria-label="Rechercher"
                placeholder={"Rechercher " + section.singular + "…"}
                value={query}
                onChange={(e) => setQuery(e.target.value)}
              />
            </label>
            <button
              title="Actualiser"
              aria-label="Actualiser"
              disabled={busy}
              onClick={() => refresh()}
            >
              <RefreshCw />
            </button>
            <button
              className="primary"
              disabled={busy || (group && !data.ateliers.length)}
              onClick={() => open()}
            >
              <Plus /> Ajouter {section.singular}
            </button>
          </div>
          <div className="line headings">
            <span>{student ? "Étudiant" : group ? "Groupe" : "Atelier"}</span>
            <span>{student ? "Filière" : group ? "Atelier" : "Groupes"}</span>
            <span>{student ? "E-mail" : group ? "Capacité" : "Création"}</span>
            <span>Actions</span>
          </div>
          {rows.map((r) => {
            const id = r[idField],
              Icon = group
                ? Users
                : student
                  ? GraduationCap
                  : icons[(id - 1) % icons.length];
            const count = data.groupes.filter(
              (g) => g.id_atelier === id,
            ).length;
            return (
              <div className="line" key={id}>
                <strong>
                  <i className={"tone" + (id % 5)}>
                    <Icon />
                  </i>
                  <span>
                    {nameOf(r)}
                    {group && (
                      <small>
                        {formatDate(r.date_atelier)} · {r.status}
                      </small>
                    )}
                  </span>
                </strong>
                <span>
                  {student ? (
                    r.filiere
                  ) : group ? (
                    title(r)
                  ) : (
                    <b>
                      {count} groupe{count === 1 ? "" : "s"}
                    </b>
                  )}
                </span>
                <span>
                  {student
                    ? r.email
                    : group
                      ? r.capacite + " places"
                      : r.date_creation
                        ? new Date(r.date_creation).toLocaleDateString(
                            "fr-FR",
                            { day: "numeric", month: "short", year: "numeric" },
                          )
                        : "—"}
                </span>
                <div className="actions">
                  {group && (
                    <button
                      disabled={busy}
                      title={r.status === "OUVERT" ? "Fermer le groupe" : "Ouvrir le groupe"}
                      aria-label={(r.status === "OUVERT" ? "Fermer " : "Ouvrir ") + nameOf(r)}
                      onClick={() => toggleGroupStatus(r)}
                    >
                      {r.status === "OUVERT" ? <Lock /> : <LockOpen />}
                    </button>
                  )}
                  <button
                    disabled={busy}
                    title="Modifier"
                    aria-label={"Modifier " + nameOf(r)}
                    onClick={() => open(r)}
                  >
                    <Pencil />
                  </button>
                  <button
                    disabled={busy}
                    title="Supprimer"
                    aria-label={"Supprimer " + nameOf(r)}
                    className="danger"
                    onClick={() => open(r, true)}
                  >
                    <Trash2 />
                  </button>
                </div>
              </div>
            );
          })}
          {!rows.length && (
            <p className="p-10 text-center">
              {group && !data.ateliers.length
                ? "Créez d’abord un atelier."
                : query
                  ? "Aucun résultat pour cette recherche."
                  : "Aucun enregistrement."}
            </p>
          )}
        </section>
      </main>
      {modal && (
        <dialog
          aria-labelledby="dialog-title"
          ref={(el) => {
            if (el && !el.open) el.showModal();
          }}
          onCancel={(e) => (busy ? e.preventDefault() : close())}
        >
          <form onSubmit={submit}>
            <div className="strip">
              <h2 id="dialog-title">
                {modal.remove ? "Supprimer" : editing ? "Modifier" : "Ajouter"}{" "}
                {section.singular}
              </h2>
              <button
                type="button"
                disabled={busy}
                aria-label="Fermer"
                onClick={close}
              >
                <X />
              </button>
            </div>
            <Message message={message} />
            {modal.remove ? (
              <p>
                Supprimer définitivement « {nameOf(modal.row)} »
                {tab === "ateliers" ? " et tous ses groupes" : ""} ? Les
                inscriptions existantes bloquent la suppression.
              </p>
            ) : (
              section.fields.map(([field, label, type = "text"]) =>
                editing && type === "password" ? null : (
                  <label key={field}>
                    {label}
                    {type === "select" ? (
                      <select
                        required
                        name={field}
                        defaultValue={modal.row[field] ?? ""}
                      >
                        <option value="">Choisir un atelier</option>
                        {data.ateliers.map((a) => (
                          <option key={a.id_atelier} value={a.id_atelier}>
                            {a.titre}
                          </option>
                        ))}
                      </select>
                    ) : (
                      <input
                        required
                        name={field}
                        type={type}
                        defaultValue={modal.row[field] ?? ""}
                        min={type === "number" ? 1 : undefined}
                        step={type === "datetime-local" ? 1 : undefined}
                        minLength={type === "password" ? 8 : undefined}
                        pattern={type === "text" ? ".*\\S.*" : undefined}
                      />
                    )}
                  </label>
                ),
              )
            )}
            <div className="actions">
              <button disabled={busy} type="button" onClick={close}>
                Annuler
              </button>
              <button
                disabled={busy}
                className={modal.remove ? "remove" : "primary"}
              >
                {busy
                  ? "En cours…"
                  : modal.remove
                    ? "Supprimer"
                    : "Enregistrer"}
              </button>
            </div>
          </form>
        </dialog>
      )}
    </div>
  );
}
