# Development Plan

This phased roadmap guides **RoadPulse AI** from the initial foundation to a full production-ready platform.

## Phase 0 — Project Foundation *(Complete)*
- [x] Inspect existing workspace layout.
- [x] Initialize React + TypeScript + Vite + Tailwind CSS frontend inside `frontend/`.
- [x] Initialize FastAPI backend inside `backend/` with scalable modular folders (`api`, `core`, `models`, `schemas`, `services`, `repositories`, `workers`).
- [x] Add `GET /health` endpoint and configure CORS for local frontend development.
- [x] Add `.env.example`, `.gitignore`, `README.md`, and initial documentation.
- [x] User review and approval before moving to Phase 1.

## Phase 1 — Supabase Database & Core Backend Setup *(In Progress — Code Ready)*
- [x] Configure Supabase environment settings (`SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`, `SUPABASE_DB_URL`) with automatic URL normalization and pooler compatibility.
- [x] Update `docker/docker-compose.yml` to remove local PostgreSQL (retaining optional Redis for Phase 3 workers).
- [x] Add SQLAlchemy, `psycopg[binary]`, GeoAlchemy2, and Alembic to `backend/requirements.txt` and install in `.venv`.
- [x] Configure SQLAlchemy 2.0 engine/session layer (`backend/app/core/database.py`) and `GET /health/db` readiness endpoint.
- [x] Define core ORM models (`users`, `road_segments`, `inspections`, `detections`, `complaints`, `maintenance_predictions`) and matching Pydantic v2 schemas.
- [x] Implement repository layer (`backend/app/repositories/`) and initial Alembic migration (`0001_initial_schema`).
- [ ] Add real Supabase project credentials to `.env`, enable `postgis` in Supabase, and run `alembic upgrade head`.

## Phase 2 — Authentication & Role-Based Access
- Decide between custom JWT auth or Supabase Auth (recommended for faster delivery).
- Add role-based permissions (`inspector`, `engineer`, `admin`).
- Build frontend login/session flow and protected routes.

## Phase 3 — Inspection Upload & Media Pipeline
- Implement image/video upload endpoints with validation (Supabase Storage or local `storage/`).
- Set up Celery + Redis worker pipeline for asynchronous job processing.
- Track job status updates and expose inspection history in the frontend.

## Phase 4 — AI Detection Pipeline
- Select/prepare road damage dataset (outside repo, ignored by Git).
- Train and evaluate YOLO defect detection model (potholes, cracks, rutting, surface wear).
- Export trained model to ONNX Runtime for fast CPU/GPU inference.
- Integrate OpenCV preprocessing, frame sampling, bounding-box annotation, and metadata extraction.

## Phase 5 — Geospatial Mapping & Complaint Generation
- Store defect GPS points in Supabase (PostGIS) and cluster duplicate detections.
- Build interactive map dashboard displaying road defects by severity.
- Generate structured municipal complaint drafts and exportable reports.

## Phase 6 — Predictive Maintenance & Analytics
- Aggregate historical defect frequency, severity trends, and road segment condition.
- Build risk scoring and maintenance prioritization models.
- Deliver analytics dashboards for planning repair schedules and budgets.

## Phase 7 — Testing, Packaging & Deployment
- Add automated unit and integration tests under `tests/`.
- Containerize frontend, backend, and Celery workers with Docker.
- Add CI checks (linting, type checking, tests) and deployment guides.
