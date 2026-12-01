# QueryMind — Agentic AI Database Analyst

QueryMind is an Agentic AI Database Analyst that lets users connect PostgreSQL databases, ask questions in plain English, and receive answers backed by validated, read-only SQL queries, explanations, and charts.

## Tech Stack

- **Frontend (`apps/web`):** Next.js (App Router), TypeScript, Tailwind CSS, shadcn/ui, TanStack Query, Recharts, Lucide React
- **Backend (`apps/api`):** Python, FastAPI, Pydantic, SQLAlchemy (async), Alembic, LangGraph, OpenAI, sqlglot
- **Storage & Infra:** PostgreSQL (`pgvector`), Redis, Docker & Docker Compose

## Quick Start (Local Development)

### 1. Environment Setup
```bash
cp .env.example .env
```

### 2. Start PostgreSQL (`pgvector`) and Redis
```bash
docker compose up -d postgres redis
```

### 3. Run the Backend (`apps/api`)
```bash
cd apps/api
uv sync
uv run fastapi dev app/main.py
```
Health check: `http://localhost:8000/api/v1/health`

### 4. Run the Frontend (`apps/web`)
```bash
cd apps/web
pnpm install
pnpm dev
```
App URL: `http://localhost:3000`
