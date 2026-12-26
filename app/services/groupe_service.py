from app.core.database import Database
from app.core.errors import ConflictError, NotFoundError
from app.repositories.atelier_repository import AtelierRepository
from app.repositories.groupe_repository import GroupeRepository
from app.schemas.groupe import GroupeCreate


class GroupeService:
    def __init__(self, db: Database):
        self._db = db

    def list_by_atelier(self, id_atelier: int) -> list[dict]:
        with self._db.transaction() as conn:
            if not AtelierRepository(conn).exists(id_atelier):
                raise NotFoundError("Atelier introuvable")
            return GroupeRepository(conn).list_by_atelier(id_atelier)

    def create(self, data: GroupeCreate) -> int:
        with self._db.transaction() as conn:
            if not AtelierRepository(conn).exists(data.id_atelier):
                raise NotFoundError("Atelier introuvable")
            return GroupeRepository(conn).create(
                data.id_atelier, data.nom_groupe, data.date_atelier, data.capacite)

    def set_capacite(self, id_groupe: int, capacite: int) -> None:
        """RG04: capacity can never go below the confirmed registrations."""
        with self._db.transaction() as conn:
            groupes = GroupeRepository(conn)
            if not groupes.lock(id_groupe):
                raise NotFoundError("Groupe introuvable")
            if capacite < groupes.count_confirmees(id_groupe):
                raise ConflictError("Capacite inferieure au nombre d'inscrits confirmes")
            groupes.update_capacite(id_groupe, capacite)

    def cloturer(self, id_groupe: int) -> None:
        with self._db.transaction() as conn:
            if GroupeRepository(conn).fermer(id_groupe) == 0:
                raise NotFoundError("Groupe introuvable")

    def set_status(self, id_groupe: int, status: str) -> None:
        with self._db.transaction() as conn:
            if GroupeRepository(conn).set_status(id_groupe, status) == 0:
                raise NotFoundError("Groupe introuvable")

    def _listing(self, id_groupe: int, method: str) -> list[dict]:
        with self._db.transaction() as conn:
            groupes = GroupeRepository(conn)
            if not groupes.exists(id_groupe):
                raise NotFoundError("Groupe introuvable")
            return getattr(groupes, method)(id_groupe)

    def confirmes(self, id_groupe: int) -> list[dict]:
        return self._listing(id_groupe, "confirmes")

    def attente(self, id_groupe: int) -> list[dict]:
        return self._listing(id_groupe, "attente")

    def desistes(self, id_groupe: int) -> list[dict]:
        return self._listing(id_groupe, "desistes")

    def update(self, group_id: int, data: GroupeCreate):
        with self._db.transaction() as conn:
            repo = GroupeRepository(conn)
            if not AtelierRepository(conn).lock(data.id_atelier):
                raise NotFoundError("Atelier introuvable")
            if not repo.lock(group_id):
                raise NotFoundError("Groupe introuvable")
            if data.capacite < repo.count_confirmees(group_id):
                raise ConflictError("La capacité est inférieure au nombre de places confirmées.")
            if data.id_atelier != repo.atelier_id(group_id) and repo.has_history(group_id):
                raise ConflictError("Ce groupe a des inscriptions et ne peut pas changer d’atelier.")
            repo.update(group_id, data.model_dump())

    def delete(self, group_id: int):
        with self._db.transaction() as conn:
            repo = GroupeRepository(conn)
            if not repo.lock(group_id):
                raise NotFoundError("Groupe introuvable")
            if repo.has_history(group_id):
                raise ConflictError("Ce groupe possède un historique d’inscriptions.")
            repo.delete(group_id)
