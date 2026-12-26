from app.api.responsable import manager_only
from fastapi import APIRouter

from app.api.deps import AtelierServiceDep, GroupeServiceDep, ResponsableAtelierServiceDep
from app.schemas.atelier import AtelierIn, AtelierOut
from app.schemas.groupe import GroupeOut
from app.schemas.inscription import MessageOut

router = APIRouter(prefix="/ateliers", tags=["Ateliers"])


@router.get("", response_model=list[AtelierOut])
def lister_ateliers(service: AtelierServiceDep):
    """Fonctionnalité 1: consulter les ateliers."""
    return service.list_all()


@router.get("/{id_atelier}/groupes", response_model=list[GroupeOut])
def lister_groupes(id_atelier: int, service: GroupeServiceDep):
    """Fonctionnalité 2: groups of a workshop with available seats."""
    return service.list_by_atelier(id_atelier)


@router.post("", status_code=201, dependencies=manager_only)
def ajouter_atelier(body: AtelierIn, service: ResponsableAtelierServiceDep):
    return {"id_atelier": service.create(body.titre)}


@router.put("/{id_atelier}", response_model=MessageOut, dependencies=manager_only)
def modifier_atelier(id_atelier: int, body: AtelierIn, service: ResponsableAtelierServiceDep):
    service.rename(id_atelier, body.titre)
    return {"message": "Atelier modifie"}


@router.delete("/{id_atelier}", response_model=MessageOut, dependencies=manager_only)
def supprimer_atelier(id_atelier: int, service: ResponsableAtelierServiceDep):
    service.delete(id_atelier)
    return {"message": "Atelier supprime"}
