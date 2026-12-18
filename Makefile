.DEFAULT_GOAL := help
.PHONY: help lock install install-back install-front dev-back dev-front migrate test test-back test-front lint format build check reminders

help:
	@printf '%s\n' 'make lock                         Résoudre les dépendances' \
		'make install / install-back / install-front  Installer depuis les verrous' \
		'make dev-back / make dev-front    Démarrer les serveurs locaux' \
		'make migrate                      Appliquer les migrations PostgreSQL' \
		'make test / test-back / test-front  Exécuter les tests' \
		'make lint / format                  Vérifier et formater les sources' \
		'make build / check                Compiler ou tout vérifier'

lock:
	cd backend && uv lock
	cd frontend && npm install --package-lock-only --ignore-scripts

install: install-back install-front

install-back:
	cd backend && uv sync --locked

install-front:
	cd frontend && npm ci

dev-back:
	cd backend && uv run --locked uvicorn app.main:app --host 127.0.0.1 --reload

dev-front:
	cd frontend && npm start

migrate:
	cd backend && uv run --locked alembic upgrade head

test: test-back test-front

test-back:
	cd backend && uv run --locked pytest

test-front:
	cd frontend && npm test -- --watch=false

lint:
	cd backend && uv run --locked ruff check . ../tests

format:
	cd backend && uv run --locked ruff format . ../tests
	cd frontend && npm run format

build:
	cd frontend && npm run build

check: lint test build
	cd backend && uv run --locked ruff format --check . ../tests
	cd frontend && npm run format:check

# Réservé à US11, après implémentation explicite.
reminders:
	@printf '%s\n' 'Voir docs/missions/LOT-04-NOTIFICATIONS.md'
