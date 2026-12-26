from fastapi import APIRouter

from app.api.deps import InscriptionServiceDep
from app.schemas.inscription import AnnulationRequest, InscriptionRequest, InscriptionResult, MessageOut

router = APIRouter(prefix="/inscriptions", tags=["Inscriptions"])


@router.post("", status_code=201, response_model=InscriptionResult)
def inscrire(body: InscriptionRequest, service: InscriptionServiceDep):
    """Fonctionnalité 3: register. Returns CONFIRMEE or EN_ATTENTE."""
    return {"statut": service.inscrire(body.id_etudiant, body.id_groupe)}


@router.post("/annuler", response_model=MessageOut)
def annuler(body: AnnulationRequest, service: InscriptionServiceDep):
    """Fonctionnalité 5: cancel. The first waiting student is promoted in the same transaction."""
    service.annuler(body.id_inscription)
    return {"message": "Inscription annulee"}
