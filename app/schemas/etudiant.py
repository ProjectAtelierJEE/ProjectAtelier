from pydantic import BaseModel
from pydantic import Field


class EtudiantUpdate(BaseModel):
    nom: str = Field(pattern=r"\S")
    prenom: str = Field(pattern=r"\S")
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+$")
    filiere: str = Field(pattern=r"\S")

class EtudiantCreate(EtudiantUpdate):
    password: str = Field(min_length=8)


class EtudiantLogin(BaseModel):
    email: str
    password: str


class EtudiantOut(BaseModel):
    id_etudiant: int
    nom: str
    prenom: str
    email: str
    filiere: str | None = None
