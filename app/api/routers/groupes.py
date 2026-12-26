from app.api.responsable import manager_only
from fastapi import APIRouter

from app.api.deps import ResponsableGroupeServiceDep
from app.schemas.groupe import CapaciteIn, GroupeCreate, GroupeStatusIn
from app.schemas.inscription import InscritOut, MessageOut

router = APIRouter(dependencies=manager_only, prefix="/groupes", tags=["Groupes (responsable)"])


@router.post("", status_code=201)
def creer_groupe(body: GroupeCreate, service: ResponsableGroupeServiceDep):
    return {"id_groupe": service.create(body)}


@router.put("/{id_groupe}/capacite", response_model=MessageOut)
def definir_capacite(id_groupe: int, body: CapaciteIn, service: ResponsableGroupeServiceDep):
    service.set_capacite(id_groupe, body.capacite)
    return {"message": "Capacite modifiee"}


@router.post("/{id_groupe}/cloturer", response_model=MessageOut)
def cloturer(id_groupe: int, service: ResponsableGroupeServiceDep):
    """Clôturer les inscriptions: the group becomes FERMEE."""
    service.cloturer(id_groupe)
    return {"message": "Inscriptions cloturees"}


@router.put("/{id_groupe}/status", response_model=MessageOut)
def definir_status(id_groupe: int, body: GroupeStatusIn, service: ResponsableGroupeServiceDep):
    service.set_status(id_groupe, body.status)
    return {"message": "Statut du groupe modifie"}


@router.get("/{id_groupe}/confirmes", response_model=list[InscritOut])
def inscrits_confirmes(id_groupe: int, service: ResponsableGroupeServiceDep):
    return service.confirmes(id_groupe)


@router.get("/{id_groupe}/attente", response_model=list[InscritOut])
def liste_attente(id_groupe: int, service: ResponsableGroupeServiceDep):
    return service.attente(id_groupe)


@router.get("/{id_groupe}/desistes", response_model=list[InscritOut])
def desistes(id_groupe: int, service: ResponsableGroupeServiceDep):
    return service.desistes(id_groupe)


@router.put("/{id_groupe}", status_code=204)
def modifier(id_groupe: int, body: GroupeCreate, service: ResponsableGroupeServiceDep):
    service.update(id_groupe, body)


@router.delete("/{id_groupe}", status_code=204)
def supprimer(id_groupe: int, service: ResponsableGroupeServiceDep):
    service.delete(id_groupe)
