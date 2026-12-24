from app.api.deps import MainDbDep
from app.services.etudiant_service import EtudiantService
from app.api.responsable import manager_only
from fastapi import APIRouter

from app.api.deps import EtudiantServiceDep, InscriptionServiceDep
from app.schemas.etudiant import EtudiantUpdate, EtudiantCreate, EtudiantLogin, EtudiantOut
from app.schemas.inscription import MonInscription

router = APIRouter(prefix="/etudiants", tags=["Etudiants"])


@router.get("", response_model=list[EtudiantOut], dependencies=manager_only)
def lister_etudiants(service: EtudiantServiceDep):
    return service.list_all()


@router.post("", status_code=201)
def creer_etudiant(body: EtudiantCreate, service: EtudiantServiceDep):
    return {"id_etudiant": service.create(body)}


@router.get("/{id_etudiant}/inscriptions", response_model=list[MonInscription])
def mes_inscriptions(id_etudiant: int, service: InscriptionServiceDep):
    """Fonctionnalité 4: group, workshop date, status and waiting position."""
    return service.mes_inscriptions(id_etudiant)


@router.post("/login", status_code=200)
def login_etudiant(body: EtudiantLogin, service: EtudiantServiceDep):
    return {"id_etudiant": service.login(body)}


@router.put("/{id_etudiant}", dependencies=manager_only, status_code=204)
def modifier(id_etudiant: int, body: EtudiantUpdate, db: MainDbDep):
    EtudiantService(db).update(id_etudiant, body)


@router.delete("/{id_etudiant}", dependencies=manager_only, status_code=204)
def supprimer(id_etudiant: int, db: MainDbDep):
    EtudiantService(db).delete(id_etudiant)
