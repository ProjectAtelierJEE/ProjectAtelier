from datetime import datetime

from typing import Literal

from pydantic import BaseModel, Field


class GroupeCreate(BaseModel):
    id_atelier: int
    nom_groupe: str = Field(pattern=r"\S")
    date_atelier: datetime
    capacite: int = Field(gt=0)


class CapaciteIn(BaseModel):
    capacite: int = Field(gt=0)


class GroupeStatusIn(BaseModel):
    status: Literal["OUVERT", "FERMEE"]


class GroupeOut(BaseModel):
    id_groupe: int
    nom_groupe: str
    date_atelier: datetime | None = None
    capacite: int
    status: str
    places_disponibles: int | None = None


class GroupeRemplissage(BaseModel):
    id_groupe: int
    nom_groupe: str
    atelier: str
    capacite: int
    confirmees: int
    places_disponibles: int
    taux_remplissage: float
