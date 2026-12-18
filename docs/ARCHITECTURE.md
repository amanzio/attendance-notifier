# Architecture — attandance-notifer

## Vue d'ensemble
Monorepo, backend FastAPI monolithique à **couches horizontales**, frontend Angular **par fonctionnalités**, PostgreSQL local. Flux : Angular → HTTP JSON → router → service → repository → SQLAlchemy → PostgreSQL.

## Backend
```text
backend/
├── AGENTS.md
├── pyproject.toml
├── uv.lock
├── alembic.ini
├── migrations/
├── app/
│   ├── main.py
│   ├── core/          # configuration et auth
│   ├── db/            # session et moteur
│   ├── models/        # ORM
│   ├── schemas/       # Pydantic
│   ├── repositories/  # requêtes
│   ├── services/      # règles métier
│   └── routers/       # HTTP
└── tests/
```

## Frontend
```text
frontend/src/app/
├── core/
├── shared/
├── features/
│   ├── schedule/
│   ├── attendance/
│   ├── trainer/
│   └── notifications/
├── app.config.ts
└── app.routes.ts
```

## Entités candidates à stabiliser au LOT 0
`User` (email unique, nom, prénom, rôle, hash), `CourseSession` (début, fin, formateur, mode, seuil, limite, lien), `Enrollment` ou relation étudiant–séance, `Participation` (étudiant × séance unique, choix, motif optionnel), `Notification` (destinataire, contenu, lu), `EffectiveAttendance` (Could). Ce sont **des propositions techniques**, pas des exigences additionnelles.

## Contrats API
À convenir avec les quatre développeurs avant développement parallèle. Privilégier des routes REST simples, schémas Pydantic d'entrée/sortie, DTO TypeScript alignés. Swagger généré par FastAPI. La liste définitive des routes est un livrable du LOT 0.

## Authentification
Comptes précréés avec email + nom + prénom + rôle. Hash Argon2id via bibliothèque reconnue. Authentification par session sécurisée ou jeton suivant la décision commune du LOT 0 ; contrôle d'accès côté serveur. Aucun mot de passe dans le dépôt, y compris les exemples. Tests avec identifiants fictifs synthétiques.

## Secrets et configuration
**Les agents ne doivent jamais lire `.env`, `.env.*` contenant des valeurs, fichiers de secrets, dumps ou variables d'environnement sensibles.** Ils peuvent créer et lire uniquement un `.env.example` composé de noms et de placeholders synthétiques. Le code à l'exécution peut lire sa configuration par variables d'environnement, sans les afficher. En local, l'humain provisionne les valeurs par un mécanisme adapté. Ne jamais afficher une `DATABASE_URL` complète dans un log.

## Outils
`uv` et `uv.lock`, `npm` et `package-lock.json`, Ruff, Pytest, Angular native tests, Makefile. PostgreSQL est local, sans Docker. Aucune GitHub Actions, aucun CI/CD, aucun hébergement cloud demandé.

## Rappels (Could)
Rappel 24 h avant : solution simple basée sur une tâche locale explicitement lancée (par exemple `make reminders`), avec idempotence des notifications. **Pas** de service Redis/Celery ni de planification distribuée.

## Priorités
MVP = US Must ; Should et Could ensuite. Les calculs de seuil restent bloqués sur l'arbitrage dans `BUSINESS-RULES.md`.
