"""Domain errors and the translation of Oracle errors into HTTP responses."""
import logging

import oracledb
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

log = logging.getLogger(__name__)


class DomainError(Exception):
    status_code = 400

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class NotFoundError(DomainError):
    status_code = 404


class UnauthorizedError(DomainError):
    status_code = 401


class ConflictError(DomainError):
    status_code = 409


# ORA code -> HTTP status. -20xxx are raised by your PL/SQL procedures.
ORA_TO_HTTP = {
    20001: 404,  # groupe introuvable
    20010: 404,  # inscription introuvable
    20002: 409,  # double inscription
    20003: 409,  # groupe ferme
    1: 409,      # unique constraint
    2292: 409,   # child records exist
    2291: 400,   # parent key not found
    2290: 400,   # check constraint
    1400: 400,   # NOT NULL
}


def oracle_to_response(exc: Exception) -> tuple[int, str]:
    """Return (http_status, message) for an oracledb.DatabaseError."""
    err = exc.args[0] if exc.args else None
    code = getattr(err, "code", 0)
    raw = getattr(err, "message", str(exc))
    first = raw.split("\n")[0]
    detail = first.split(": ", 1)[-1] if first.startswith("ORA-") else first
    status = ORA_TO_HTTP.get(code)
    if status is None:
        return 500, "Erreur base de donnees"
    return status, detail


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(DomainError)
    async def _domain(request: Request, exc: DomainError):
        return JSONResponse(status_code=exc.status_code, content={"detail": exc.message})

    @app.exception_handler(oracledb.DatabaseError)
    async def _oracle(request: Request, exc: oracledb.DatabaseError):
        status, detail = oracle_to_response(exc)
        if status == 500:
            log.error("Unexpected Oracle error", exc_info=exc)
        return JSONResponse(status_code=status, content={"detail": detail})
