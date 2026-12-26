"""Checks the HTTP wiring and the error mapping without a database."""
from types import SimpleNamespace

import oracledb
import pytest
from fastapi.testclient import TestClient

from app.api import deps
from app.core.errors import ConflictError, NotFoundError, oracle_to_response
from app.main import create_app


class StubInscriptions:
    def __init__(self):
        self.cancelled_ids = []

    def inscrire(self, id_etudiant, id_groupe):
        return "EN_ATTENTE"

    def annuler(self, id_inscription):
        self.cancelled_ids.append(id_inscription)
        raise NotFoundError("inscription introuvable")

    def mes_inscriptions(self, id_etudiant):
        return [{"id_inscription": 1, "id_groupe": 2, "nom_groupe": "G1", "atelier": "Atelier 5",
                 "date_atelier": None, "status": "ATTENTE", "date_demande": None,
                 "position_attente": 2}]


class StubAteliers:
    def list_all(self):
        return [{"id_atelier": 1, "titre": "Initiation a l'impression 3D", "date_creation": None}]

    def delete(self, id_atelier):
        raise ConflictError("Suppression impossible: des inscriptions existent")


class StubGroupes:
    def __init__(self):
        self.status_updates = []

    def set_capacite(self, id_groupe, capacite):
        return None

    def set_status(self, id_groupe, status):
        self.status_updates.append((id_groupe, status))


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("RESPONSABLE_KEY", "test")
    app = create_app()  # lifespan (and so the Oracle pool) is not started here
    app.dependency_overrides[deps.get_inscription_service] = lambda: StubInscriptions()
    app.dependency_overrides[deps.get_atelier_service] = lambda: StubAteliers()
    app.dependency_overrides[deps.get_groupe_service] = lambda: StubGroupes()
    app.dependency_overrides[deps.get_responsable_atelier_service] = lambda: StubAteliers()
    app.dependency_overrides[deps.get_responsable_groupe_service] = lambda: StubGroupes()
    return TestClient(app, headers={"Authorization": "Bearer test"})


def test_list_ateliers(client):
    r = client.get("/ateliers")
    assert r.status_code == 200
    assert r.json()[0]["titre"].startswith("Initiation")


def test_inscrire_returns_status(client):
    r = client.post("/inscriptions", json={"id_etudiant": 1, "id_groupe": 1})
    assert r.status_code == 201
    assert r.json() == {"statut": "EN_ATTENTE"}


def test_annuler_passes_inscription_id_and_returns_404(client):
    service = client.app.dependency_overrides[deps.get_inscription_service]()
    client.app.dependency_overrides[deps.get_inscription_service] = lambda: service
    r = client.post("/inscriptions/annuler", json={"id_inscription": 12})
    assert r.status_code == 404
    assert r.json()["detail"] == "inscription introuvable"
    assert service.cancelled_ids == [12]


def test_annuler_requires_inscription_id(client):
    response = client.post("/inscriptions/annuler", json={"id_etudiant": 1, "id_groupe": 1})
    assert response.status_code == 422


def test_delete_atelier_conflict_is_409(client):
    assert client.delete("/ateliers/1").status_code == 409


def test_waiting_position_exposed(client):
    r = client.get("/etudiants/1/inscriptions")
    assert r.json()[0]["position_attente"] == 2


def test_validation_rejects_bad_capacity(client):
    r = client.put("/groupes/1/capacite", json={"capacite": 0})
    assert r.status_code == 422


@pytest.mark.parametrize("status", ["OUVERT", "FERMEE"])
def test_manager_can_change_group_status(client, status):
    service = client.app.dependency_overrides[deps.get_responsable_groupe_service]()
    client.app.dependency_overrides[deps.get_responsable_groupe_service] = lambda: service
    response = client.put("/groupes/1/status", json={"status": status})
    assert response.status_code == 200
    assert service.status_updates == [(1, status)]


def test_group_status_rejects_unknown_value(client):
    response = client.put("/groupes/1/status", json={"status": "PAUSE"})
    assert response.status_code == 422


@pytest.mark.parametrize("code,status", [(20001, 404), (20002, 409), (20003, 409), (2291, 400), (942, 500)])
def test_oracle_error_mapping(code, status):
    err = SimpleNamespace(code=code, message=f"ORA-{code:05d}: un message\nORA-06512: at line 9")
    got_status, detail = oracle_to_response(oracledb.DatabaseError(err))
    assert got_status == status
    if status != 500:
        assert detail == "un message"


@pytest.mark.parametrize("path", ["/groupes/1", "/ateliers/1", "/etudiants/1"])
def test_manager_required(client, path):
    assert client.delete(path, headers={"Authorization": "Bearer wrong"}).status_code == 401
