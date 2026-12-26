from fastapi import APIRouter

from app.api.deps import ResponsableStatsServiceDep
from app.api.responsable import manager_only
from app.schemas.atelier import AtelierDemande
from app.schemas.groupe import GroupeRemplissage

router = APIRouter(dependencies=manager_only, prefix="/stats", tags=["Statistiques (responsable)"])


@router.get("/remplissage", response_model=list[GroupeRemplissage])
def taux_remplissage(service: ResponsableStatsServiceDep):
    """Seats and fill rate per group (only CONFIRMEE takes a seat)."""
    return service.remplissage()


@router.get("/ateliers-demandes", response_model=list[AtelierDemande])
def ateliers_plus_demandes(service: ResponsableStatsServiceDep, top: int = 3):
    """Most requested workshops (CONFIRMEE + ATTENTE)."""
    return service.ateliers_demandes(top)
