# Testing agent instructions

Read `../AGENTS.md`; never open `.env`, credential files or DB dumps.

- Prefer Pytest + FastAPI client for backend, native Angular test tools for frontend.
- Verify observable behavior and approved business rules, not implementation details.
- Prioritize *Must* flows: schedules, declaration, absence motive, trainer view/decisions, notifications.
- Include valid, invalid, forbidden and relevant boundary scenarios; especially session ownership, student's private absence reason, deadline, remote lock, 50% threshold and duplicate declaration.
- Test authentication and object-level authorization; never hardcode real passwords.
- Use isolated fixtures and synthetic accounts. Avoid calls to external systems or production databases.
- Report commands, passed/failed/skipped counts; no mandatory arbitrary coverage percentage.
- Integration tests in root `tests/`; backend unit tests may live under `backend/tests/` and Angular tests alongside features. Apply these instructions to all test locations.
