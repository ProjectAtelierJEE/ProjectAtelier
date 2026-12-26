from datetime import datetime

from pydantic import BaseModel, Field


class InscriptionRequest(BaseModel):
    id_etudiant: int = Field(gt=0)
    id_groupe: int = Field(gt=0)


class AnnulationRequest(BaseModel):
    id_inscription: int = Field(gt=0)


class InscriptionResult(BaseModel):
    statut: str  # CONFIRMEE or EN_ATTENTE


class MessageOut(BaseModel):
    message: str


class MonInscription(BaseModel):
    id_inscription: int
    id_groupe: int
    nom_groupe: str
    atelier: str
    date_atelier: datetime | None = None
    status: str
    date_demande: datetime | None = None
    position_attente: int | None = None


class InscritOut(BaseModel):
    """A student line in a manager listing (confirmed / waiting / cancelled)."""
    id_inscription: int
    id_etudiant: int
    nom: str
    prenom: str
    email: str | None = None
    date_demande: datetime | None = None
    position: int | None = None
