import Responsable from "./pages/Responsable";
import { management } from "./api";
import { useState } from "react";
import AteliersPage from "./pages/AteliersPage.jsx";
import MesInscriptionsPage from "./pages/MesInscriptionsPage.jsx";
import LoginPage from "./pages/LoginPage.jsx";

const PAGES = [
  { id: "ateliers", label: "Ateliers" },
  { id: "inscriptions", label: "Mes inscriptions" },
];

export default function App() {
  const [manager, setManager] = useState(null);
  const [page, setPage] = useState("ateliers");
  const [idEtudiant, setIdEtudiant] = useState(
    localStorage.getItem("idEtudiant") ?? "",
  );

  function login(id) {
    setIdEtudiant(String(id));
    localStorage.setItem("idEtudiant", String(id));
  }

  function logout() {
    localStorage.removeItem("idEtudiant");
    setIdEtudiant("");
  }

  if (manager)
    return <Responsable {...manager} logout={() => setManager(null)} />;
  if (!idEtudiant)
    return (
      <LoginPage
        onLogin={login}
        onManager={async (key) => {
          const client = management(key);
          setManager({ client, initial: await client.load() });
        }}
      />
    );

  return (
    <div className="min-h-screen">
      <header className="border-b border-ocean-200 bg-white">
        <div className="mx-auto flex max-w-3xl flex-wrap items-center justify-between gap-4 px-4 py-4">
          <span className="text-xl font-bold text-ocean-800">
            Samedis du FABLAB
          </span>

          <div className="flex flex-wrap items-center gap-2">
            <nav className="flex flex-wrap gap-2">
              {PAGES.map((p) => (
                <button
                  key={p.id}
                  onClick={() => setPage(p.id)}
                  className={`rounded-lg px-4 py-2 font-medium ${
                    page === p.id
                      ? "bg-ocean-500 text-white"
                      : "text-ocean-800 hover:bg-ocean-100"
                  }`}
                >
                  {p.label}
                </button>
              ))}
            </nav>
            <button
              type="button"
              onClick={logout}
              className="rounded-lg border border-ocean-200 px-3 py-2 font-medium text-ocean-800 hover:bg-ocean-100"
            >
              Déconnexion
            </button>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-3xl px-4 py-8">
        {page === "ateliers" ? (
          <AteliersPage idEtudiant={Number(idEtudiant)} />
        ) : (
          <MesInscriptionsPage idEtudiant={Number(idEtudiant)} />
        )}
      </main>
    </div>
  );
}
