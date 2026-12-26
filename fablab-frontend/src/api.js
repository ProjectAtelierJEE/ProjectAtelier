// All backend calls live here. Components never use fetch directly.
const BASE = "http://localhost:8000";

async function request(path, options = {}) {
  const res = await fetch(BASE + path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    if (res.status === 422)
      throw new Error("Vérifiez les champs et les valeurs saisis.");
    // FastAPI sends { detail: "message" } for our own errors
    throw new Error(
      typeof data.detail === "string" ? data.detail : "Une erreur est survenue",
    );
  }
  return data;
}

const post = (path, body) =>
  request(path, { method: "POST", body: JSON.stringify(body) });

export const api = {
  etudiants: () => request("/etudiants"),
  etudiant: (body) => post("/etudiants/login", body),
  creerEtudiant: (body) => post("/etudiants", body),
  ateliers: () => request("/ateliers"),
  groupes: (idAtelier) => request(`/ateliers/${idAtelier}/groupes`),
  mesInscriptions: (idEtudiant) =>
    request(`/etudiants/${idEtudiant}/inscriptions`),
  inscrire: (id_etudiant, id_groupe) =>
    post("/inscriptions", { id_etudiant, id_groupe }),
  annuler: (id_inscription) =>
    post("/inscriptions/annuler", { id_inscription }),
};

export function management(key) {
  const headers = {
    Authorization: "Bearer " + key,
    "Content-Type": "application/json",
  };
  return {
    async load() {
      const etudiants = await request("/etudiants", { headers });
      const ateliers = await api.ateliers();
      const groups = await Promise.all(
        ateliers.map(async (a) =>
          (await api.groupes(a.id_atelier)).map((g) => ({
            ...g,
            id_atelier: a.id_atelier,
          })),
        ),
      );
      return { etudiants, ateliers, groupes: groups.flat() };
    },
    save(resource, id, body) {
      return request("/" + resource + (id ? "/" + id : ""), {
        headers,
        method: !body ? "DELETE" : id ? "PUT" : "POST",
        body: JSON.stringify(body),
      });
    },
    setGroupStatus(id, status) {
      return request(`/groupes/${id}/status`, {
        headers,
        method: "PUT",
        body: JSON.stringify({ status }),
      });
    },
  };
}
