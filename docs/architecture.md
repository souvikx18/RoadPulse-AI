# Architecture Overview

This document outlines the planned system architecture for **RoadPulse — AI-Powered Road Inspection, Complaint Generation & Predictive Maintenance System**.

> **Status:** Phase 1 code ready (Supabase database layer, ORM models, schemas, repositories, and initial Alembic migration implemented). Apply migrations after adding your Supabase credentials to `.env`.

## High-Level System Architecture

```text
+-------------------------------------------------------------------+
|                     Frontend (React + TypeScript)                 |
|             Vite + Tailwind CSS  |  Port 5173 (local)             |
|   Inspection Upload  |  Map View  |  Complaints  |  Dashboards    |
+---------------------------------+---------------------------------+
                                  |
                         HTTPS / REST (JSON)
                                  |
                                  v
+-------------------------------------------------------------------+
|                      Backend API (FastAPI)                        |
|                        Port 8000 (local)                          |
|                                                                   |
|   api/          -> HTTP routing, request validation               |
|   schemas/      -> Pydantic input/output contracts                |
|   services/     -> Business logic, complaint & scoring workflows  |
|   repositories/ -> Data access abstraction (SQLAlchemy)           |
|   models/       -> ORM models (Supabase PostgreSQL + PostGIS)     |
|   core/         -> Settings, Supabase DB engine, security (future)|
|   workers/      -> Celery task definitions (future)               |
+--------------+----------------------------------+-----------------+
               |                                  |
               v                                  v
+------------------------------+    +-------------------------------+
|    Supabase (Cloud)          |    |    Redis + Celery (Future)    |
|  Managed PostgreSQL+PostGIS, |    |  Async video/image processing |
|  optional Auth & Storage     |    |  and report generation jobs   |
+------------------------------+    +---------------+---------------+
                                                    |
                                                    v
                                    +-------------------------------+
                                    |     AI Engine (Future)        |
                                    |  YOLO / PyTorch / OpenCV /    |
                                    |  ONNX Runtime inference       |
                                    +-------------------------------+
```

## Layer Responsibilities

### Frontend (`frontend/`)
- Built with React, TypeScript, Vite, and Tailwind CSS.
- Communicates with the FastAPI backend over HTTP/REST (configured via `VITE_API_BASE_URL`).
- Only safe public Supabase variables (`VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`) may be exposed to the browser. Never expose `SUPABASE_SERVICE_ROLE_KEY`.

### Backend (`backend/app/`)
Follows a layered modular structure so features can be added without tightly coupling HTTP handling, business logic, and database queries:

- **`api/`**: FastAPI route definitions and router registration (`root_router` for `/health` and `/health/db`, `api_v1_router` reserved for future `/api/v1/...` routes).
- **`core/`**: Environment-based configuration (`pydantic-settings`), Supabase SQLAlchemy 2.0 engine/session factory (`database.py`), and future shared helpers (logging, auth, error handling).
- **`schemas/`**: Pydantic models defining API request and response contracts.
- **`services/`**: Domain workflows (defect evaluation, complaint drafting, severity/maintenance scoring).
- **`repositories/`**: Database query encapsulation built on SQLAlchemy sessions.
- **`models/`**: SQLAlchemy ORM entities mapped to Supabase tables with GeoAlchemy2/PostGIS geometry columns.
- **`workers/`**: Asynchronous background jobs powered by Celery and Redis for heavy media processing and AI inference.

### AI Engine (`ai_engine/` — Future)
- Offline model training and evaluation with PyTorch and YOLO.
- Video/image preprocessing and frame extraction with OpenCV.
- Optimized inference runtime exported to ONNX Runtime for deployment.

### Infrastructure (`docker/` — Future)
- Database is hosted on **Supabase** (no local PostgreSQL container required).
- `docker/docker-compose.yml` retains optional **Redis** for future Celery background workers.

## CORS & Local Development Flow
- Frontend runs at `http://localhost:5173` (or `http://127.0.0.1:5173`).
- Backend runs at `http://127.0.0.1:8000` with `CORSMiddleware` reading allowed origins from `CORS_ORIGINS` in `.env`.
- Frontend calls `GET /health` to confirm API availability during development.
