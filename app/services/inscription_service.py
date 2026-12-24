from app.core.database import Database
from app.core.errors import NotFoundError
from app.repositories.etudiant_repository import EtudiantRepository
from app.repositories.inscription_repository import InscriptionRepository


class InscriptionService:
    def __init__(self, db: Database):
        self._db = db

    def _require_etudiant(self, conn, id_etudiant: int) -> None:
        if not EtudiantRepository(conn).exists(id_etudiant):
            raise NotFoundError("Etudiant introuvable")

    def inscrire(self, id_etudiant: int, id_groupe: int) -> str:
        """Locking, capacity check and waiting list are done by inscrire_etudiant."""
        with self._db.transaction() as conn:
            self._require_etudiant(conn, id_etudiant)
            return InscriptionRepository(conn).inscrire(id_etudiant, id_groupe)
    def annuler(self, id_inscription: int) -> None:
        """annuler_inscription cancels and promotes the first waiting student."""
        with self._db.transaction() as conn:
            InscriptionRepository(conn).annuler(id_inscription)

    def mes_inscriptions(self, id_etudiant: int) -> list[dict]:
        with self._db.transaction() as conn:
            self._require_etudiant(conn, id_etudiant)
            return InscriptionRepository(conn).list_by_etudiant(id_etudiant)
