from datetime import datetime

from app.repositories.base import BaseRepository


class GroupeRepository(BaseRepository):
    def exists(self, id_groupe: int) -> bool:
        return self._one("SELECT 1 AS x FROM projectatelierdb.groupes WHERE id_groupe = :id",
                         {"id": id_groupe}) is not None

    def lock(self, id_groupe: int) -> bool:
        return self._one("SELECT id_groupe FROM projectatelierdb.groupes WHERE id_groupe = :id FOR UPDATE",
                         {"id": id_groupe}) is not None

    def list_by_atelier(self, id_atelier: int) -> list[dict]:
        return self._all(
            """SELECT g.id_groupe, g.nom_groupe, g.date_atelier, g.capacite,
                      CASE WHEN g.status = 'OUVERT' AND place_disponible(g.id_groupe) = 0
                           THEN 'OCCUPER' ELSE g.status END AS status,
                      place_disponible(g.id_groupe) AS places_disponibles
               FROM   projectatelierdb.groupes g
               WHERE  g.id_atelier = :id
               ORDER  BY g.id_groupe""", {"id": id_atelier})

    def create(self, id_atelier: int, nom_groupe: str, date_atelier: datetime, capacite: int) -> int:
        return self._insert_returning(
            """INSERT INTO projectatelierdb.groupes (id_atelier, nom_groupe, date_atelier, capacite, status)
               VALUES (:id_atelier, :nom_groupe, :date_atelier, :capacite, 'OUVERT')""",
            {"id_atelier": id_atelier, "nom_groupe": nom_groupe,
             "date_atelier": date_atelier, "capacite": capacite},
            "id_groupe")

    def count_confirmees(self, id_groupe: int) -> int:
        return self._scalar("SELECT COUNT(*) FROM projectatelierdb.inscriptions "
                            "WHERE id_groupe = :id AND status = 'CONFIRMEE'", {"id": id_groupe})

    def update_capacite(self, id_groupe: int, capacite: int) -> int:
        return self._execute("UPDATE projectatelierdb.groupes SET capacite = :c WHERE id_groupe = :id",
                             {"c": capacite, "id": id_groupe})

    def fermer(self, id_groupe: int) -> int:
        return self._execute("UPDATE projectatelierdb.groupes SET status = 'FERMEE' WHERE id_groupe = :id",
                             {"id": id_groupe}) 

    def set_status(self, id_groupe: int, status: str) -> int:
        return self._execute("UPDATE projectatelierdb.groupes SET status = :status WHERE id_groupe = :id",
                             {"status": status, "id": id_groupe})

    def delete_by_atelier(self, id_atelier: int) -> int:
        return self._execute("DELETE FROM projectatelierdb.groupes WHERE id_atelier = :id", {"id": id_atelier})

    # ---- manager listings -------------------------------------------------
    def confirmes(self, id_groupe: int) -> list[dict]:
        return self._all(
            """SELECT i.id_inscription, e.id_etudiant, e.nom, e.prenom, e.email, i.date_demande
               FROM   projectatelierdb.inscriptions i JOIN projectatelierdb.etudiants e ON e.id_etudiant = i.id_etudiant
               WHERE  i.id_groupe = :id AND i.status = 'CONFIRMEE'
               ORDER  BY i.date_demande, i.id_inscription""", {"id": id_groupe})

    def attente(self, id_groupe: int) -> list[dict]:
        return self._all(
            """SELECT ROW_NUMBER() OVER (ORDER BY i.date_demande, i.id_inscription) AS position,
                      i.id_inscription, e.id_etudiant, e.nom, e.prenom, i.date_demande
               FROM   projectatelierdb.inscriptions i JOIN projectatelierdb.etudiants e ON e.id_etudiant = i.id_etudiant
               WHERE  i.id_groupe = :id AND i.status = 'ATTENTE'
               ORDER  BY position""", {"id": id_groupe})

    def desistes(self, id_groupe: int) -> list[dict]:
        return self._all(
            """SELECT i.id_inscription, e.id_etudiant, e.nom, e.prenom, i.date_demande
               FROM   projectatelierdb.inscriptions i JOIN projectatelierdb.etudiants e ON e.id_etudiant = i.id_etudiant
               WHERE  i.id_groupe = :id AND i.status = 'ANNULEE'
               ORDER  BY i.date_demande""", {"id": id_groupe})

    def update(self, group_id, values):
        self._execute("""UPDATE projectatelierdb.groupes SET nom_groupe=:nom_groupe,
            id_atelier=:id_atelier, date_atelier=:date_atelier, capacite=:capacite
            WHERE id_groupe=:gid""", dict(values, gid=group_id))

    def has_history(self, group_id):
        return self._scalar("SELECT COUNT(*) FROM projectatelierdb.inscriptions WHERE id_groupe=:gid",
                            {"gid": group_id})

    def atelier_id(self, group_id):
        return self._scalar("SELECT id_atelier FROM projectatelierdb.groupes WHERE id_groupe=:gid",
                            {"gid": group_id})

    def delete(self, group_id):
        self._execute("DELETE FROM projectatelierdb.groupes WHERE id_groupe=:gid", {"gid": group_id})
