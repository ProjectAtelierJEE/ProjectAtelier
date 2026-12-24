from app.api.responsable import manager_only
from fastapi import APIRouter

from app.api.deps import GroupeServiceDep
from app.schemas.groupe import CapaciteIn, GroupeCreate
from app.schemas.inscription import InscritOut, MessageOut

router = APIRouter(dependencies=manager_only, prefix="/groupes", tags=["Groupes (responsable)"])


@router.post("", status_code=201)
def creer_groupe(body: GroupeCreate, service: GroupeServiceDep):
    return {"id_groupe": service.create(body)}


@router.put("/{id_groupe}/capacite", response_model=MessageOut)
def definir_capacite(id_groupe: int, body: CapaciteIn, service: GroupeServiceDep):
    service.set_capacite(id_groupe, body.capacite)
    return {"message": "Capacite modifiee"}


@router.post("/{id_groupe}/cloturer", response_model=MessageOut)
def cloturer(id_groupe: int, service: GroupeServiceDep):
    """Clôturer les inscriptions: the group becomes FERME."""
    service.cloturer(id_groupe)
    return {"message": "Inscriptions cloturees"}


@router.get("/{id_groupe}/confirmes", response_model=list[InscritOut])
def inscrits_confirmes(id_groupe: int, service: GroupeServiceDep):
    return service.confirmes(id_groupe)


@router.get("/{id_groupe}/attente", response_model=list[InscritOut])
def liste_attente(id_groupe: int, service: GroupeServiceDep):
    return service.attente(id_groupe)


@router.get("/{id_groupe}/desistes", response_model=list[InscritOut])
def desistes(id_groupe: int, service: GroupeServiceDep):
    return service.desistes(id_groupe)


@router.put("/{id_groupe}", status_code=204)
def modifier(id_groupe: int, body: GroupeCreate, service: GroupeServiceDep):
    service.update(id_groupe, body)


@router.delete("/{id_groupe}", status_code=204)
def supprimer(id_groupe: int, service: GroupeServiceDep):
    service.delete(id_groupe)
