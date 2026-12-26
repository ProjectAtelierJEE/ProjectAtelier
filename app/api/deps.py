"""Dependency injection: the database and one service per use-case group."""
from typing import Annotated

from fastapi import Depends, Request

from app.core.database import Database
from app.services.atelier_service import AtelierService
from app.services.etudiant_service import EtudiantService
from app.services.groupe_service import GroupeService
from app.services.inscription_service import InscriptionService
from app.services.stats_service import StatsService


def get_main_db(request: Request) -> Database:
    try:
        return request.app.state.main_db
    except AttributeError:
        raise RuntimeError("Main database not initialized")


def get_etudiant_db(request: Request) -> Database:
    try:
        return request.app.state.etudiant_db
    except AttributeError:
        raise RuntimeError("Etudiant database not initialized")


def get_responsable_db(request: Request) -> Database:
    try:
        return request.app.state.responsable_db
    except AttributeError:
        raise RuntimeError("Responsable database not initialized")


def get_db(request: Request) -> Database:
    """Backward-compatible alias for the main application database."""
    return get_main_db(request)


DbDep = Annotated[Database, Depends(get_db)]
MainDbDep = Annotated[Database, Depends(get_main_db)]
EtudiantDbDep = Annotated[Database, Depends(get_etudiant_db)]
ResponsableDbDep = Annotated[Database, Depends(get_responsable_db)]


def get_etudiant_service(db: EtudiantDbDep) -> EtudiantService:
    return EtudiantService(db)


def get_atelier_service(db: MainDbDep) -> AtelierService:
    return AtelierService(db)


def get_groupe_service(db: MainDbDep) -> GroupeService:
    return GroupeService(db)


def get_inscription_service(db: MainDbDep) -> InscriptionService:
    return InscriptionService(db)


def get_stats_service(db: MainDbDep) -> StatsService:
    return StatsService(db)


EtudiantServiceDep = Annotated[EtudiantService, Depends(get_etudiant_service)]
AtelierServiceDep = Annotated[AtelierService, Depends(get_atelier_service)]
GroupeServiceDep = Annotated[GroupeService, Depends(get_groupe_service)]
InscriptionServiceDep = Annotated[InscriptionService, Depends(get_inscription_service)]
StatsServiceDep = Annotated[StatsService, Depends(get_stats_service)]


def get_responsable_atelier_service(db: ResponsableDbDep) -> AtelierService:
    return AtelierService(db)


def get_responsable_groupe_service(db: ResponsableDbDep) -> GroupeService:
    return GroupeService(db)


def get_responsable_etudiant_service(db: ResponsableDbDep) -> EtudiantService:
    return EtudiantService(db)


def get_responsable_stats_service(db: ResponsableDbDep) -> StatsService:
    return StatsService(db)


ResponsableAtelierServiceDep = Annotated[AtelierService, Depends(get_responsable_atelier_service)]
ResponsableGroupeServiceDep = Annotated[GroupeService, Depends(get_responsable_groupe_service)]
ResponsableEtudiantServiceDep = Annotated[EtudiantService, Depends(get_responsable_etudiant_service)]
ResponsableStatsServiceDep = Annotated[StatsService, Depends(get_responsable_stats_service)]
