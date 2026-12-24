from datetime import datetime

from pydantic import BaseModel, Field


class AtelierIn(BaseModel):
    titre: str = Field(pattern=r"\S")


class AtelierOut(BaseModel):
    id_atelier: int
    titre: str
    date_creation: datetime | None = None


class AtelierDemande(BaseModel):
    id_atelier: int
    titre: str
    demandes: int
