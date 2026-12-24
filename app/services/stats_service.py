from app.core.database import Database
from app.repositories.stats_repository import StatsRepository


class StatsService:
    def __init__(self, db: Database):
        self._db = db

    def remplissage(self) -> list[dict]:
        with self._db.transaction() as conn:
            return StatsRepository(conn).remplissage()

    def ateliers_demandes(self, top: int) -> list[dict]:
        with self._db.transaction() as conn:
            return StatsRepository(conn).ateliers_demandes(top)
