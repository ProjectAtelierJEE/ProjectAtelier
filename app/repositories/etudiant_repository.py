from app.repositories.base import BaseRepository


class EtudiantRepository(BaseRepository):
    def exists(self, id_etudiant: int) -> bool:
        return self._one("SELECT 1 AS x FROM projectatelierdb.etudiants WHERE id_etudiant = :id",
                         {"id": id_etudiant}) is not None

    def list_all(self) -> list[dict]:
        return self._all("SELECT id_etudiant, nom, prenom, email, filiere "
                         "FROM projectatelierdb.etudiants ORDER BY id_etudiant")

    def create(self, nom: str, prenom: str, email: str, filiere: str | None,
               password_hash: str) -> int:
        return self._insert_returning(
            "INSERT INTO projectatelierdb.etudiants (nom, prenom, email, filiere, password_hash) "
            "VALUES (:nom, :prenom, :email, :filiere, :password_hash)",
            {"nom": nom, "prenom": prenom, "email": email, "filiere": filiere,
             "password_hash": password_hash},
            "id_etudiant",
        )

    def find_credentials_by_email(self, email: str) -> dict | None:
        row = self._one(
            "SELECT id_etudiant, password_hash FROM projectatelierdb.etudiants "
            "WHERE LOWER(email) = LOWER(:email)",
            {"email": email},
        )
        return row

    def update(self, student_id, values):
        return self._execute("""UPDATE projectatelierdb.etudiants
            SET nom=:nom, prenom=:prenom, email=:email, filiere=:filiere
            WHERE id_etudiant=:eid""", dict(values, eid=student_id))

    def has_history(self, student_id):
        return self._scalar("SELECT COUNT(*) FROM inscriptions WHERE id_etudiant=:eid",
                            {"eid": student_id})

    def delete(self, student_id):
        return self._execute("DELETE FROM projectatelierdb.etudiants WHERE id_etudiant=:eid",
                             {"eid": student_id})
