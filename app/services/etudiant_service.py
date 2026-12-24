from app.core.database import Database
from app.core.errors import UnauthorizedError, ConflictError, NotFoundError
from app.core.security import hash_password, verify_password
from app.repositories.etudiant_repository import EtudiantRepository
from app.schemas.etudiant import EtudiantUpdate, EtudiantCreate, EtudiantLogin


class EtudiantService:
    def __init__(self, db: Database):
        self._db = db

    def list_all(self) -> list[dict]:
        with self._db.transaction() as conn:
            return EtudiantRepository(conn).list_all()

    def create(self, data: EtudiantCreate) -> int:
        with self._db.transaction() as conn:
            return EtudiantRepository(conn).create(
                data.nom, data.prenom, data.email, data.filiere,
                hash_password(data.password),
            )

    def login(self, data: EtudiantLogin) -> int:
        with self._db.transaction() as conn:
            repository = EtudiantRepository(conn)
            student = repository.find_credentials_by_email(data.email)
            if not student or not verify_password(data.password, student["password_hash"]):
                raise UnauthorizedError("E-mail ou mot de passe incorrect")
            return int(student["id_etudiant"])

    def update(self, student_id: int, data: EtudiantUpdate):
        with self._db.transaction() as conn:
            if not EtudiantRepository(conn).update(student_id, data.model_dump()):
                raise NotFoundError("Étudiant introuvable")

    def delete(self, student_id: int):
        with self._db.transaction() as conn:
            repo = EtudiantRepository(conn)
            if repo.has_history(student_id):
                raise ConflictError("Cet étudiant possède un historique d’inscriptions.")
            if not repo.delete(student_id):
                raise NotFoundError("Étudiant introuvable")
