# Episode 1: Project Foundation — Setting Up QueryMind

**Goal:** Build the production-grade monorepo foundation for **QueryMind** using the latest CLI tooling (`pnpm`, `uv`, `Docker Compose`) and verify both frontend and backend builds.

---

## 1. Hook & Intro (0:00 – 1:00)
- **What we are building:** QueryMind, an Agentic AI Database Analyst where users connect PostgreSQL databases, ask questions in plain English, and get validated read-only SQL, results, and charts.
- **Why this isn't a basic Text-to-SQL wrapper:** We're building a controlled LangGraph agent with schema RAG (`pgvector`), deterministic SQL AST validation (`sqlglot`), read-only execution, and conversational memory.
- **In this episode:** We set up the monorepo, Docker infrastructure (PostgreSQL + `pgvector` + Redis), the Next.js frontend, and the FastAPI backend.

---

## 2. Monorepo Structure (1:00 – 2:30)
**What we did:**
Created a clean monorepo layout:
- `apps/web/` — Next.js App Router frontend
- `apps/api/` — FastAPI + LangGraph backend
- `packages/shared/` — Shared API contracts & schemas
- `infrastructure/docker/` — Database init scripts
- `docs/` — Architecture & YouTube scripts

**Why:**
Keeps frontend, backend, and infrastructure in one repository with clear boundaries—no unnecessary microservices for v1.

---

## 3. Infrastructure with Docker Compose (2:30 – 4:30)
**What we did:**
- Created `infrastructure/docker/postgres/init.sql` to enable `vector` (`pgvector`) and `uuid-ossp`.
- Configured `docker-compose.yml` with:
  - `postgres` (`pgvector/pgvector:pg17`) + healthcheck
  - `redis` (`redis:alpine`) + healthcheck
  - `api` service (under `full` profile)
- Created `.env.example` and `.gitignore`.

**Why:**
- `pgvector` lets us store schema embeddings right inside our application PostgreSQL database without adding a separate vector DB.
- `redis` handles fast caching, rate limiting, and short-lived agent/session state.

---

## 4. Frontend Setup via CLI (`apps/web`) (4:30 – 6:30)
**What we did:**
Installed the latest versions using CLI only:
```bash
pnpm create next-app@latest apps/web --typescript --tailwind --eslint --app --src-dir --turbopack --import-alias "@/*" --use-pnpm --yes
pnpm --dir apps/web add @tanstack/react-query lucide-react recharts
cd apps/web
pnpm dlx shadcn@latest init -d -y
pnpm dlx shadcn@latest add button card badge -y
```

**Why:**
- **Next.js App Router + TypeScript + Tailwind CSS + shadcn/ui:** Fast, modern SaaS UI stack.
- **TanStack Query:** Clean server-state management and caching for API calls.
- **Recharts + Lucide React:** Declarative charts and crisp icons for the analyst workspace.

---

## 5. Backend Setup via `uv` (`apps/api`) (6:30 – 9:30)
**What we did:**
Initialized Python 3.12 and installed the latest packages using `uv`:
```bash
uv init --python 3.12 apps/api
uv --directory apps/api add "fastapi[standard]" uvicorn pydantic-settings sqlalchemy asyncpg alembic redis pgvector openai langgraph langchain-openai sqlglot cryptography greenlet
uv --directory apps/api add --dev pytest pytest-asyncio httpx ruff
uv --directory apps/api run alembic init -t async alembic
```
Created the core FastAPI foundation:
- `app/core/config.py` — Typed `pydantic-settings` configuration from `.env`.
- `app/db/session.py` — Async SQLAlchemy engine/session + async Redis client.
- `app/api/v1/health.py` — `GET /api/v1/health` verifying PostgreSQL (`SELECT 1`), `pgvector` extension, and Redis (`PING`).
- `app/main.py` — FastAPI app with CORS middleware and `/api/v1` router.
- `tests/test_health.py` — Unit tests covering `200 ok` and `503 degraded` states.

**Why:**
- `uv` resolves and locks the latest compatible Python dependencies in seconds.
- Separating `config.py`, `session.py`, and `api/v1/` sets up clean dependency injection from day one.
- A real `/health` endpoint that checks Postgres, `pgvector`, and Redis catches environment issues immediately.

---

## 6. Verification & Git Commit (9:30 – 11:00)
**What we verified:**
- `uv --directory apps/api run pytest` → 2/2 tests passed.
- `uv --directory apps/api run ruff check .` → All lint checks passed.
- `cd apps/web && pnpm exec tsc --noEmit && pnpm exec next build --webpack` → TypeScript and production build passed.

**Commit for this episode:**
```bash
git init
git add .
git commit -m "chore: phase 1 project foundation (nextjs, fastapi, docker-compose)"
```

---

## 7. Outro & Next Episode
- **Next up (Episode 2):** Authentication (JWT + HTTP-only cookies), workspace isolation, encrypted customer database connections, and live PostgreSQL schema introspection.
