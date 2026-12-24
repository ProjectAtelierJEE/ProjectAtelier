import os
import secrets

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer


def require_manager(auth: HTTPAuthorizationCredentials | None = Depends(HTTPBearer(auto_error=False))):
    key = os.getenv("RESPONSABLE_KEY")
    if not key:
        raise HTTPException(503, "Accès responsable non configuré.")
    if not auth or not secrets.compare_digest(auth.credentials.encode(), key.encode()):
        raise HTTPException(401, "Clé responsable incorrecte.")


manager_only = [Depends(require_manager)]
