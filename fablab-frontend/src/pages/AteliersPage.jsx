import { useEffect, useState } from "react";
import { api } from "../api.js";
import AtelierCard from "../components/AtelierCard.jsx";
import Message from "../components/Message.jsx";

export default function AteliersPage({ idEtudiant }) {
  const [ateliers, setAteliers] = useState([]);
  const [message, setMessage] = useState(null);

  useEffect(() => {
    api.ateliers()
      .then(setAteliers)
      .catch((e) => setMessage({ type: "error", text: e.message }));
  }, []);

  return (
    <section>
      <h1 className="mb-1 text-2xl font-semibold text-ocean-800">Ateliers du samedi</h1>
      <p className="mb-6">Choisissez un atelier, puis un groupe.</p>

      <Message message={message} />

      <div className="space-y-4">
        {ateliers.map((a) => (
          <AtelierCard key={a.id_atelier} atelier={a} idEtudiant={idEtudiant} onMessage={setMessage} />
        ))}
      </div>
    </section>
  );
}
