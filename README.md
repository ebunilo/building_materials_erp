# Iron & Building Materials ERP

Modular monolith ERP for importing, stocking, selling, and distributing iron rods and building materials.

## Stack

- **Frontend:** Next.js, TypeScript, TanStack Query, React Hook Form, Zod, Tailwind CSS
- **Backend:** FastAPI, Python 3.12+, SQLAlchemy 2.x, Alembic, Celery
- **Data:** PostgreSQL 16, Redis
- **Infra:** Docker Compose, Nginx, Prometheus, Grafana

## Specs

- [`AGENTS.md`](AGENTS.md) — engineering and delivery rules
- [`docs/PRD.md`](docs/PRD.md) — product requirements
- [`docs/PROMPT.md`](docs/PROMPT.md) — implementation contract
- [`docs/adr/`](docs/adr/) — architecture decision records

Phase 1 delivery order follows **PROMPT §28** (see [ADR-011](docs/adr/ADR-011-phase-1-delivery-order.md)).

## Local development

### Prerequisites

- Docker / Docker Compose
- Python **3.12+** (3.13 recommended) for backend outside Compose
- Node 20+ for frontend outside Compose

### Backend virtualenv

```bash
cd backend
/usr/local/bin/python3.13 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Full stack (Compose)

```bash
cp .env.example .env
docker compose up --build
```

- App (Nginx): http://localhost/
- Frontend: http://localhost:3000
- API: http://localhost:8000/api/v1
- Health: http://localhost:8000/health/live · http://localhost:8000/health/ready
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3001 (admin/admin locally)

### Quality checks

```bash
# Backend (with backend/.venv active)
cd backend
ruff check app tests && black --check app tests && mypy app && pytest -q

# Frontend
cd frontend
npm run lint && npm run typecheck && npm test && npm run build
```

## Branching

Never implement features on `main`. Use `feature/`, `fix/`, or `tech/<jira-id>-...` branches and open a PR for human review.
