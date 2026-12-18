# Backend agent instructions

Read `../AGENTS.md` first; its secret restrictions are mandatory.

## Tools / skills
Python, FastAPI, Pydantic v2, SQLAlchemy 2.x ORM, Alembic, PostgreSQL, uv, Ruff, Pytest. Consult the corresponding installed skills listed in `../docs/SKILLS.md`.

## Horizontal architecture
`app/routers/` for HTTP, `app/schemas/` for Pydantic DTOs, `app/services/` for business rules, `app/repositories/` for persistence queries, `app/models/` for ORM models, `app/db/` for sessions, and `app/core/` for shared setup.

Route → service → repository → SQLAlchemy. Prefer one clear function over boilerplate classes when appropriate. Keep SQL out of routes and ORM instances out of public responses.

## Conventions
- Type hints; snake_case; SQLAlchemy 2 `Mapped`/`mapped_column`, `select`.
- One transaction owner per business use case; make writes atomic (e.g. course modality update **and** notification creation).
- Use Alembic for database changes; never edit shared schema without agreement.
- Input validation and **object-level authorization** are mandatory, especially for absence reasons.
- Student cannot change participation after deadline; trainer-only edits follow validated rules.
- Passwords: use an established Argon2id implementation, never plaintext or homemade hashing; do not log authentication payloads.
- Read configuration through environment variables at runtime; **agents never inspect secret values or .env files**.
- Tests use non-production test data and isolated DB. Run Ruff, Pytest, migrations as appropriate.
