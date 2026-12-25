# Database Design Plan (Supabase)

> **Status:** ORM models, repositories, and the initial Alembic migration (`0001_initial_schema`) are implemented. Add your Supabase connection string to `.env` and run `alembic upgrade head` to apply them.

## Target Database Stack

- **Supabase** — hosted cloud backend providing managed **PostgreSQL**, built-in **PostGIS** extension support, and optional **Auth** and **Storage**.
- **SQLAlchemy 2.0** — ORM and database access layer.
- **psycopg 3 (`psycopg[binary]`)** — PostgreSQL driver with SSL support for Supabase connections.
- **GeoAlchemy2** — PostGIS spatial column mapping (`LINESTRING` and `POINT` in SRID `4326`).
- **Alembic** — versioned schema migration management.

## Core Entities

| Entity | Purpose | Key Columns |
| --- | --- | --- |
| `users` | Inspectors, engineers, municipal reviewers, admins | `id`, `email`, `full_name`, `hashed_password`, `role`, `is_active`, `created_at`, `updated_at` |
| `road_segments` | Named road stretches and metadata | `id`, `name`, `code`, `geometry` (PostGIS `LineString`, SRID `4326`), `surface_type`, `length_m` |
| `inspections` | Uploaded inspection image/video sessions | `id`, `road_segment_id`, `uploaded_by`, `media_path`, `status`, `notes`, `captured_at` |
| `detections` | Individual AI-detected road defects | `id`, `inspection_id`, `defect_type`, `confidence`, `severity`, `bbox_json` (`JSONB`), `location` (PostGIS `Point`, SRID `4326`), `frame_index` |
| `complaints` | Generated municipal complaints linked to defects | `id`, `inspection_id`, `detection_id`, `title`, `description`, `priority`, `status`, `submitted_at`, `resolved_at` |
| `maintenance_predictions` | Predictive risk scores and repair scheduling | `id`, `road_segment_id`, `risk_score`, `recommended_action`, `predicted_due_date`, `model_version` |

## Supabase Connection Notes

- **SSL is required**: include `?sslmode=require` on `SUPABASE_DB_URL`.
- **Direct vs. Pooler connection**:
  - Direct connection (`db.<project-ref>.supabase.co:5432`) is recommended for Alembic migrations when IPv6 is available.
  - Pooler connection (`pooler.supabase.com:6543` or Session Pooler `5432`) works on IPv4-only networks; `backend/app/core/database.py` and `backend/alembic/env.py` automatically set `prepare_threshold=None` for PgBouncer transaction-pooler compatibility (`:6543/` / `pooler.supabase.com`).
- **URL normalization**: pasting a raw `postgres://...` or `postgresql://...` URI from Supabase works automatically because `Settings.resolved_database_url` converts it to `postgresql+psycopg://...`.

## Geospatial Considerations (PostGIS on Supabase)

- Enable the **`postgis`** extension in Supabase (**Database → Extensions**). The initial migration also runs `CREATE EXTENSION IF NOT EXISTS postgis`.
- Use **SRID 4326 (WGS 84)** for GPS points captured from mobile/dashcam devices.
- GiST spatial indexes (`idx_road_segments_geometry` and `idx_detections_location`) are included in `0001_initial_schema`.

## Security & Media Storage Strategy

- Keep `SUPABASE_SERVICE_ROLE_KEY` and `SUPABASE_DB_URL` strictly on the backend (never in `frontend/`).
- Store raw images, videos, and annotated outputs outside the database (local disk under `storage/` during early dev, or **Supabase Storage** buckets in Phase 3+).
- Persist only file paths/object keys and metadata in the database.

## Migration Workflow (PowerShell)

```powershell
cd "d:\RoadPulse AI\backend"
.\.venv\Scripts\alembic.exe upgrade head
```

Verify connectivity afterwards via `GET http://127.0.0.1:8000/health/db`.
