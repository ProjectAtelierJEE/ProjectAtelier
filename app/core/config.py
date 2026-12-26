"""Application settings, read from environment variables."""
import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path


def _load_env_file() -> None:
    env_path = Path(__file__).resolve().parents[2] / ".env"
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


_load_env_file()


@dataclass(frozen=True)
class Settings:
    db_user: str
    db_password: str
    db_dsn: str
    pool_min: int
    pool_max: int
    etudiant_db_user: str
    etudiant_db_password: str
    responsable_db_user: str
    responsable_db_password: str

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
        responsable_db_user=os.getenv(
            "RESPONSABLE_DB_USER", "responsable_db"
        ),
        responsable_db_password=os.getenv(
            "RESPONSABLE_DB_PASSWORD", "ResponsablPassword"
        ),
        pool_min=int(os.getenv("DB_POOL_MIN", "1")),
        pool_max=int(os.getenv("DB_POOL_MAX", "5")),
    )
