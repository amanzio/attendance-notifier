# attandance-notifer

Application pédagogique de gestion des cours et des déclarations de participation (présentiel, distanciel, absence), réalisée à quatre avec des agents de développement.

> **Nommage :** « attandance-notifer » est le nom d'application fourni par l'équipe. Le dépôt GitHub existant est `amanzio/attendance-notifier`. La maquette approuvée portait initialement le nom « CoursSync » : seule son identité visuelle est conservée.

## Stack
Python / FastAPI / Pydantic / SQLAlchemy 2 / Alembic / PostgreSQL / uv / Ruff / Pytest ; Angular CLI / TypeScript / Signals / SCSS. **Pas de Docker ni GitHub Actions.**

## Documentation
- `AGENTS.md` : consignes communes et protection des secrets.
- `docs/PROJECT.md`, `docs/USER-STORIES.md`, `docs/BUSINESS-RULES.md` : métier.
- `docs/ARCHITECTURE.md`, `docs/DEVELOPMENT-LOTS.md`, `docs/DEFINITION-OF-DONE.md` : technique et organisation.
- `docs/design/DESIGN.md`, `docs/design/mockup.png` : identité visuelle validée.
- `docs/SKILLS.md` : skills sélectionnés.
- `docs/missions/` : missions par lot.

## Démarrer le socle

Prérequis : Python **3.12** via uv, PostgreSQL **18**, Node.js compatible Angular 22 (versions **22.22.3+** de la branche 22, **24.15+** de la branche 24 ou **26.x**), npm et Make. PostgreSQL et les deux serveurs tournent en local.

```bash
make lock       # Génération initiale des verrous, puis lors de mises à jour intentionnelles
make install   # Installation depuis les deux verrous
make dev-back  # Terminal 1, http://127.0.0.1:8000
make dev-front # Terminal 2, http://127.0.0.1:4200
```

L’API de santé est `GET /api/health`. L’interface d’aperçu utilise des données fictives. Angular transmet localement `/api/**` au backend.

## Configurer PostgreSQL

Avec votre compte PostgreSQL d’administration local, créez un rôle applicatif de connexion et une base dédiée possédée par ce rôle, par exemple `attendance_notifier_dev`. Définissez son mot de passe depuis `psql` avec `\password attendance_app`. Provisionnez manuellement la variable de processus `DATABASE_URL` selon [backend/.env.example](backend/.env.example). Encodez les caractères réservés dans le nom ou le mot de passe selon la syntaxe des URL. Le serveur lit la variable via le processus et l’API de santé démarre aussi sans base.

```bash
make migrate  # Applique les révisions d’Alembic présentes
make test     # Pytest et Angular CLI/Vitest
make lint     # Ruff
make format   # Ruff et Prettier
make build    # Build de production et compilation des templates Angular
make check    # Lint, tests, build et vérification du format
```

Les smoke tests utilisent des entrées fictives. Pour les futurs tests de migrations et de données, provisionnez une base de test distincte et configurez seulement la commande de test pour cette base. Les migrations métier attendent l’approbation du modèle.

## Collaboration

Une branche par lot et une revue avant intégration. Le [projet](docs/PROJECT.md), les [règles métier](docs/BUSINESS-RULES.md) et les [lots](docs/DEVELOPMENT-LOTS.md) définissent le périmètre. La [proposition de contrats du LOT 0](docs/CONTRACTS-LOT-00.md) est le support du premier contrôle humain. La [référence visuelle](docs/design/DESIGN.md) guide le second.
