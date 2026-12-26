"""Oracle connection pool and transaction boundary."""
from contextlib import contextmanager
from typing import Iterator

import oracledb

from app.core.config import Settings


class Database:
    """Owns the connection pool. Services open one transaction per use case."""

    def __init__(
        self,
        settings: Settings | None = None,
        *,
        user: str | None = None,
        password: str | None = None,
        dsn: str | None = None,
        pool_min: int | None = None,
        pool_max: int | None = None,
    ):
        if settings is not None:
            user = settings.db_user
            password = settings.db_password
            dsn = settings.db_dsn
            pool_min = settings.pool_min
            pool_max = settings.pool_max

        if None in (user, password, dsn, pool_min, pool_max):
            raise ValueError("Database credentials and pool settings are required")

        self._pool = oracledb.create_pool(
            user=user,
            password=password,
            dsn=dsn,
            min=pool_min,
            max=pool_max,
            increment=1,
        )

    @contextmanager
    def transaction(self) -> Iterator[oracledb.Connection]:
        """Commit when the block succeeds, roll back when it raises."""
        conn = self._pool.acquire()

        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            self._pool.release(conn)

    def close(self) -> None:
        self._pool.close()


def init_databases(settings: Settings) -> tuple[Database, Database, Database]:
    main_db = Database(settings)
    etudiant_db = Database(
        user=settings.etudiant_db_user,
        password=settings.etudiant_db_password,
        dsn=settings.db_dsn,
        pool_min=settings.pool_min,
        pool_max=settings.pool_max,
    )
    responsable_db = Database(
        user=settings.responsable_db_user,
        password=settings.responsable_db_password,
        dsn=settings.db_dsn,
        pool_min=settings.pool_min,
        pool_max=settings.pool_max,
    )
    return main_db, etudiant_db, responsable_db