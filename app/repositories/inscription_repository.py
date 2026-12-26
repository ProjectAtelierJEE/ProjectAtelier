from app.repositories.base import BaseRepository


class InscriptionRepository(BaseRepository):
    """Calls the PL/SQL procedures: the business rules stay in Oracle."""

    def inscrire(self, id_etudiant: int, id_groupe: int) -> str:
        with self.conn.cursor() as cur:
            out = cur.var(str)
            cur.callproc("inscrire_etudiant", [id_etudiant, id_groupe, out])
            return out.getvalue()  # 'CONFIRMEE' or 'EN_ATTENTE'

    def annuler(self, id_inscription: int) -> None:
        with self.conn.cursor() as cur:
            cur.callproc("annuler_inscription", [id_inscription])

    def list_by_etudiant(self, id_etudiant: int) -> list[dict]:
        return self._all(
            """SELECT i.id_inscription, i.id_groupe, g.nom_groupe, a.titre AS atelier,
                      g.date_atelier, i.status, i.date_demande,
                      CASE WHEN i.status = 'ATTENTE' THEN
                        (SELECT COUNT(*) FROM projectatelierdb.inscriptions w
                         WHERE  w.id_groupe = i.id_groupe
                         AND    w.status = 'ATTENTE'
                         AND   (w.date_demande < i.date_demande
                                OR (w.date_demande = i.date_demande
                                    AND w.id_inscription <= i.id_inscription)))
                      END AS position_attente
               FROM   projectatelierdb.inscriptions i
               JOIN   projectatelierdb.groupes  g ON g.id_groupe  = i.id_groupe
               JOIN   projectatelierdb.ateliers a ON a.id_atelier = g.id_atelier
               WHERE  i.id_etudiant = :id
               ORDER  BY i.date_demande DESC""", {"id": id_etudiant})
