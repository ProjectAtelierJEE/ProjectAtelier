from app.repositories.base import BaseRepository


class AtelierRepository(BaseRepository):
    def list_all(self) -> list[dict]:
        return self._all("SELECT id_atelier, titre, date_creation FROM ateliers ORDER BY id_atelier")

    def exists(self, id_atelier: int) -> bool:
        return self._one("SELECT 1 AS x FROM projectatelierdb.ateliers WHERE id_atelier = :id",
                         {"id": id_atelier}) is not None

    def lock(self, id_atelier: int) -> bool:
        """SELECT ... FOR UPDATE. False if the atelier does not exist."""
        return self._one("SELECT id_atelier FROM projectatelierdb.ateliers WHERE id_atelier = :id FOR UPDATE",
                         {"id": id_atelier}) is not None

    def create(self, titre: str) -> int:
        return self._insert_returning(
            "INSERT INTO projectatelierdb.ateliers (titre, date_creation) VALUES (:titre, SYSDATE)",
            {"titre": titre}, "id_atelier")

    def update_titre(self, id_atelier: int, titre: str) -> int:
        return self._execute("UPDATE projectatelierdb.ateliers SET titre = :titre WHERE id_atelier = :id",
                             {"titre": titre, "id": id_atelier})

    def count_inscriptions(self, id_atelier: int) -> int:
        return self._scalar(
            """SELECT COUNT(*) FROM projectatelierdb.inscriptions i
               JOIN projectatelierdb.groupes g ON g.id_groupe = i.id_groupe
               WHERE g.id_atelier = :id""", {"id": id_atelier})

    def delete(self, id_atelier: int) -> int:
        return self._execute("DELETE FROM projectatelierdb.ateliers WHERE id_atelier = :id", {"id": id_atelier})
