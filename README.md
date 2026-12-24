# Samedis du FABLAB: Python backend

FastAPI + `python-oracledb` (thin mode, no Oracle client needed). Python 3.10+.
The business rules (capacity, waiting list, promotion, locking) stay in your
PL/SQL procedures; this API calls them and exposes the listings.

## Architecture

```
HTTP request
   │
   ▼
api/routers/      HTTP only: URLs, status codes, request/response models
   │  (injected through api/deps.py)
   ▼
services/         One use case = one transaction. Business rules that are not
   │              in PL/SQL (delete refused if registrations exist, capacity
   │              not below confirmed seats, 404 checks).
   ▼
repositories/     All SQL lives here. They receive an open connection and
   │              never commit.
   ▼
core/database.py  Connection pool + transaction(): commit on success,
                  rollback on error.
```

```
app/
├── main.py                  app factory (create_app), lifespan, router wiring
├── core/
│   ├── config.py            settings from environment variables
│   ├── database.py          Database: pool + transaction()
│   └── errors.py            DomainError / NotFound / Conflict + ORA-xxxxx → HTTP
├── schemas/                 Pydantic request/response models (by domain)
├── repositories/            SQL: etudiant, atelier, groupe, inscription, stats
├── services/                use cases: etudiant, atelier, groupe, inscription, stats
└── api/
    ├── deps.py              dependency injection (db, services)
    └── routers/             etudiants, ateliers, groupes, inscriptions, stats
tests/test_api.py            HTTP wiring + error mapping, no database needed
```

Rules of the layers: a router never contains SQL, a repository never commits,
and only services decide where a transaction starts and ends.

**Adding an endpoint:** write the SQL in a repository → wrap it in a service
method (open `db.transaction()`) → expose it in a router → add the Pydantic
model in `schemas/`.

## Run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# optional, these are the defaults
export DB_USER=ProjectAtelierDB
export DB_PASSWORD=atelier123
export DB_DSN=localhost:1521/FREEPDB1

uvicorn app.main:app --reload
```

Open http://localhost:8000/docs to try every endpoint.

Tests (no Oracle needed):

```bash
pip install -r requirements-dev.txt
pytest
```

Before using student sign-in/sign-up, apply
`migrations/001_add_etudiant_password_hash.sql` to the Oracle schema. Student
passwords are stored as hashes. Existing student rows have no password hash and
must be assigned a password through a trusted account-recovery process before
they can use email/password sign-in.

## Endpoints

| Who | Method + path | Does |
|---|---|---|
| Student | `GET /ateliers` | list workshops |
| Student | `GET /ateliers/{id}/groupes` | groups + available seats |
| Student | `POST /inscriptions` | register → `CONFIRMEE` / `EN_ATTENTE` |
| Student | `POST /inscriptions/annuler` | cancel + automatic promotion |
| Student | `GET /etudiants/{id}/inscriptions` | status, workshop date, waiting position |
| Manager | `POST /ateliers`, `PUT/DELETE /ateliers/{id}` | manage workshops |
| Manager | `POST /groupes` | create a group |
| Manager | `PUT /groupes/{id}/capacite` | set capacity |
| Manager | `POST /groupes/{id}/cloturer` | close registrations |
| Manager | `GET /groupes/{id}/confirmes` · `/attente` · `/desistes` | listings |
| Manager | `GET /stats/remplissage` | seats + fill rate per group |
| Manager | `GET /stats/ateliers-demandes?top=3` | most requested workshops |
| Both | `GET/POST /etudiants` | list / create students |

Student sign-up uses `POST /etudiants` with profile fields and a password of at
least 8 characters. Sign-in uses `POST /etudiants/login` with email and password.

Register and cancel bodies: `{"id_etudiant": 1, "id_groupe": 1}`.

Errors raised by your procedures are mapped in `core/errors.py`:
`-20001` / `-20010` → 404, `-20002` / `-20003` → 409. Unknown Oracle errors
return a generic 500 and are logged, so no SQL details leak to the client.

## Testing the "last seat" scenario

Send two `POST /inscriptions` for the same group (one seat left) at the same
time. The group row lock makes one return `CONFIRMEE` and the other
`EN_ATTENTE`. Then call `POST /inscriptions/annuler` for the confirmed student
and check `GET /groupes/{id}/confirmes`: the first waiting student is promoted.

## Notes

- Column names follow your scripts (`STATUS`, `DATE_DEMANDE`...). If your tables
  use `STATUT`, change it in the SQL of `app/repositories/`.
- The manager endpoints have no authentication yet. Add it before exposing the API.
- Raising a group's capacity does not promote waiting students; only a
  cancellation does, as the PDF describes.

## Docker

The image only contains the API. Your Oracle container keeps running as it
does now (`docker start oracle`), and the API reaches it through the port it
publishes on the host.

```bash
cp .env.example .env        # optional, the defaults match your setup
docker compose up --build   # API on http://localhost:8000/docs
```

- Inside a container, `localhost` is the container itself, so the default DSN
  is `host.docker.internal:1521/FREEPDB1` (`extra_hosts` makes it work on Linux).
- To connect through a shared Docker network instead, see the comment at the
  bottom of `docker-compose.yml` and use `DB_DSN=oracle:1521/FREEPDB1`.
- The image runs as a non-root user and has a health check on `/docs`.
- Tests stay out of the image (`.dockerignore`); run them locally with `pytest`.
- If you use Podman: `podman compose up --build` works the same way.
