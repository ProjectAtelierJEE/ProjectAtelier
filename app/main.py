"""Application factory: wires the pool, the routers and the error handlers."""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routers import ateliers, etudiants, groupes, inscriptions, stats
from app.core.config import get_settings
from app.core.database import init_databases
from app.core.errors import register_exception_handlers

logging.basicConfig(level=logging.INFO)


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    main_db, etudiant_db, responsable_db = init_databases(settings)
    app.state.main_db = main_db
    app.state.etudiant_db = etudiant_db
    app.state.responsable_db = responsable_db
    app.state.db = main_db
    try:
        yield
    finally:
        main_db.close()
        etudiant_db.close()
        responsable_db.close()


def create_app() -> FastAPI:
    app = FastAPI(title="Samedis du FABLAB", version="1.0.0", lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
        allow_methods=["*"],
        allow_credentials=True,
        allow_headers=["*"],
    )
    register_exception_handlers(app)
    for module in (ateliers, groupes, inscriptions, etudiants, stats):
        app.include_router(module.router)
    return app


app = create_app()
