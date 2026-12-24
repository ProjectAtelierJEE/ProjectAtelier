"""Application settings, read from environment variables."""
import os
from dataclasses import dataclass
from functools import lru_cache


@dataclass(frozen=True)
class Settings:
    db_user: str
    db_password: str
    db_dsn: str
    pool_min: int
    pool_max: int
    etudiant_db_user: str
    etudiant_db_password: str

@lru_cache
def get_settings() -> Settings:
    return Settings(
        db_user=os.getenv("DB_USER", "ProjectAtelierDB"),
        db_password=os.getenv("DB_PASSWORD", "ProjectAtelier"),
        db_dsn=os.getenv("DB_DSN", "192.168.43.101:1521/FREEPDB1"),
        etudiant_db_user=os.getenv(
            "ETUDIANT_DB_USER", "etudiant_db"
        ),
        etudiant_db_password=os.getenv(
            "ETUDIANT_DB_PASSWORD", "EtudiantPassword"
        ),
        pool_min=int(os.getenv("DB_POOL_MIN", "1")),
        pool_max=int(os.getenv("DB_POOL_MAX", "5")),
    )
