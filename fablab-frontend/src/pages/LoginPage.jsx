import { useState } from "react";
import { api } from "../api.js";
import Message from "../components/Message.jsx";

export default function LoginPage({ onLogin, onManager }) {
  const [mode, setMode] = useState("login");
  const [form, setForm] = useState({
    prenom: "",
    nom: "",
    email: "",
    filiere: "",
    password: "",
  });
  const [message, setMessage] = useState(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  function updateField(event) {
    setForm({ ...form, [event.target.name]: event.target.value });
  }

  async function submit(event) {
    event.preventDefault();
    setIsSubmitting(true);
    setMessage(null);
    try {
      if (mode === "manager") return await onManager(form.password);
      const credentials = {
        email: form.email.trim().toLowerCase(),
        password: form.password,
      };
      const student =
        mode === "signup"
          ? await api.creerEtudiant({
              ...credentials,
              nom: form.nom.trim(),
              prenom: form.prenom.trim(),
              filiere: form.filiere.trim(),
            })
          : await api.etudiant(credentials);
      onLogin(student.id_etudiant);
    } catch (error) {
      setMessage({ type: "error", text: error.message });
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <main className="mx-auto flex min-h-screen max-w-5xl items-center px-4 py-12">
      <div className="grid w-full overflow-hidden rounded-xl border border-ocean-200 bg-white shadow-sm md:grid-cols-[0.85fr_1.15fr]">
        <aside className="blueprint flex flex-col justify-between bg-ocean-800 p-8 text-white md:p-10">
          <span className="text-sm font-semibold uppercase tracking-widest text-ocean-100">
            Samedis du FABLAB
          </span>
          <div className="my-12">
            <p className="mb-3 text-sm font-medium uppercase tracking-wide text-ocean-100">
              Bienvenue
            </p>
            <h1 className="text-3xl font-semibold leading-tight">
              Les samedis au FabLab.
            </h1>
          </div>
          <p className="text-sm text-ocean-100">
            {mode === "manager"
              ? "Gérez les ateliers, les groupes et les étudiants."
              : mode === "signup"
                ? "Créez votre compte étudiant pour découvrir les ateliers."
                : "Connectez-vous pour découvrir les ateliers et gérer vos inscriptions."}
          </p>
        </aside>

        <section className="p-6 sm:p-10">
          <div className="mb-7 flex rounded-xl bg-ocean-50 p-1">
            {["Étudiant", "Responsable"].map((label, i) => (
              <button
                key={label}
                type="button"
                disabled={isSubmitting}
                className={
                  "flex-1 rounded-lg py-2 text-sm font-semibold " +
                  ((mode === "manager") === Boolean(i)
                    ? "bg-white shadow-sm"
                    : "")
                }
                onClick={() => {
                  setMode(i ? "manager" : "login");
                  setMessage(null);
                  setForm({ ...form, password: "" });
                }}
              >
                {label}
              </button>
            ))}
          </div>
          <h2 className="mb-2 text-2xl font-semibold text-ocean-800">
            {mode === "manager"
              ? "Espace responsable"
              : mode === "signup"
                ? "Créer un compte"
                : "Se connecter"}
          </h2>
          <p className="mb-7 text-sm text-ocean-900/75">
            {mode === "manager"
              ? "Utilisez la clé fournie par votre établissement."
              : mode === "signup"
                ? "Première visite ? Inscrivez-vous avec votre adresse e-mail."
                : "Saisissez l’e-mail et le mot de passe de votre compte étudiant."}
          </p>

          <Message message={message} />

          <form onSubmit={submit} className="space-y-5">
            {mode === "signup" && (
              <div className="grid gap-5 sm:grid-cols-2">
                <label className="block text-sm font-medium">
                  Prénom
                  <input
                    name="prenom"
                    value={form.prenom}
                    onChange={updateField}
                    autoComplete="given-name"
                    required
                    className="mt-2 block w-full rounded-md border border-ocean-200 bg-white px-3 py-2.5 font-normal outline-none focus:border-ocean-500 focus:ring-2 focus:ring-ocean-100"
                  />
                </label>
                <label className="block text-sm font-medium">
                  Nom
                  <input
                    name="nom"
                    value={form.nom}
                    onChange={updateField}
                    autoComplete="family-name"
                    required
                    className="mt-2 block w-full rounded-md border border-ocean-200 bg-white px-3 py-2.5 font-normal outline-none focus:border-ocean-500 focus:ring-2 focus:ring-ocean-100"
                  />
                </label>
              </div>
            )}

            {mode !== "manager" && (
              <label className="block text-sm font-medium">
                Adresse e-mail
                <input
                  name="email"
                  type="email"
                  value={form.email}
                  onChange={updateField}
                  autoComplete="email"
                  required
                  className="mt-2 block w-full rounded-md border border-ocean-200 bg-white px-3 py-2.5 font-normal outline-none focus:border-ocean-500 focus:ring-2 focus:ring-ocean-100"
                />
              </label>
            )}

            {mode === "signup" && (
              <label className="block text-sm font-medium">
                Filière
                <input
                  name="filiere"
                  value={form.filiere}
                  onChange={updateField}
                  required
                  className="mt-2 block w-full rounded-md border border-ocean-200 bg-white px-3 py-2.5 font-normal outline-none focus:border-ocean-500 focus:ring-2 focus:ring-ocean-100"
                />
              </label>
            )}

            <label className="block text-sm font-medium">
              {mode === "manager" ? "Clé d’accès" : "Mot de passe"}
              <input
                name="password"
                type="password"
                value={form.password}
                onChange={updateField}
                autoComplete={
                  mode === "signup" ? "new-password" : "current-password"
                }
                minLength={mode === "signup" ? 8 : undefined}
                required
                className="mt-2 block w-full rounded-md border border-ocean-200 bg-white px-3 py-2.5 font-normal outline-none focus:border-ocean-500 focus:ring-2 focus:ring-ocean-100"
              />
              {mode === "signup" && (
                <span className="mt-1 block text-xs font-normal text-ocean-900/65">
                  8 caractères minimum
                </span>
              )}
            </label>

            <button
              type="submit"
              disabled={isSubmitting}
              className="w-full rounded-md bg-ocean-500 px-4 py-3 font-semibold text-white transition-colors hover:bg-ocean-600 disabled:cursor-wait disabled:opacity-60"
            >
              {isSubmitting
                ? "Veuillez patienter..."
                : mode === "signup"
                  ? "Créer mon compte"
                  : "Se connecter"}
            </button>
          </form>
          {mode !== "manager" && (
            <p className="mt-6 text-center text-sm text-ocean-900/75">
              {mode === "signup"
                ? "Vous avez déjà un compte ?"
                : "Première visite ?"}{" "}
              <button
                type="button"
                onClick={() => {
                  setMode(mode === "signup" ? "login" : "signup");
                  setMessage(null);
                }}
                className="font-semibold text-ocean-600 underline underline-offset-2 hover:text-ocean-800"
              >
                {mode === "signup" ? "Se connecter" : "Créer un compte"}
              </button>
            </p>
          )}
        </section>
      </div>
    </main>
  );
}
