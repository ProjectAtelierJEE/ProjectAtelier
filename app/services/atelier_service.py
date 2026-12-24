from app.core.database import Database
from app.core.errors import ConflictError, NotFoundError
from app.repositories.atelier_repository import AtelierRepository
from app.repositories.groupe_repository import GroupeRepository


class AtelierService:
    def __init__(self, db: Database):
        self._db = db

    def list_all(self) -> list[dict]:
        with self._db.transaction() as conn:
            return AtelierRepository(conn).list_all()

    def create(self, titre: str) -> int:
        with self._db.transaction() as conn:
            return AtelierRepository(conn).create(titre)

    def rename(self, id_atelier: int, titre: str) -> None:
        with self._db.transaction() as conn:
            if AtelierRepository(conn).update_titre(id_atelier, titre) == 0:
                raise NotFoundError("Atelier introuvable")

    def delete(self, id_atelier: int) -> None:
        """Refused when registrations exist (RG10: history is never lost)."""
        with self._db.transaction() as conn:
            ateliers = AtelierRepository(conn)
            if not ateliers.lock(id_atelier):
                raise NotFoundError("Atelier introuvable")
            if ateliers.count_inscriptions(id_atelier) > 0:
                raise ConflictError("Suppression impossible: des inscriptions existent")
            GroupeRepository(conn).delete_by_atelier(id_atelier)
            ateliers.delete(id_atelier)
