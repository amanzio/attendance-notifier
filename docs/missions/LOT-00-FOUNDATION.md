# LOT 0 — Socle commun

**Responsables : quatre développeurs.** Ne pas commencer les US avant de valider les éléments communs.

## Dev 1 — Repo, frontend et design
- Poser l'arborescence et le Makefile racine avec l'équipe.
- Initialiser Angular CLI (standalone, routing, SCSS), shell commun, thème clair/sombre et navigation responsive.
- Préserver l'identité **agenda éditorial** de `docs/design/mockup.png`, avec nom affiché « attandance-notifer ».
- Produire captures desktop et mobile dans chaque thème, obtenir validation humaine.

## Dev 2 — Backend et base de données
- Initialiser `uv`, FastAPI, Pydantic, SQLAlchemy 2.x, PostgreSQL local, Alembic, Ruff.
- Installer des variables de configuration et un `.env.example` **sans secret réel** ; les agents ne doivent jamais lire `.env` ni des valeurs de secrets.
- Smoke test API et migration reproductible.

## Dev 3 — Modèle et contrats
- Établir relations User / CourseSession / Participation / Notification et éventuels autres objets justifiés.
- Préciser endpoints, DTO, autorisations et décisions sur le calcul du seuil.
- Faire **valider explicitement** la distinction des deux taux décrite dans `BUSINESS-RULES.md`.

## Dev 4 — Tests et intégration
- Configurer Pytest / tests Angular ; fixtures synthétiques isolées ; scénarios métier critiques.
- Vérifier que Makefile exécute les commandes communes localement, sans afficher de secrets.

## Validation collective
- Décider de l'authentification simple (email + mot de passe hash Argon2id).
- Approuver le modèle, les contrats et la règle de taux.
- Vérifier que le Makefile, le backend et le frontend démarrent.
- Valider la maquette dans les deux thèmes.

**Interdits :** Docker, GitHub Actions, lecture de `.env`, livraison anticipée de fonctionnalités hors du socle.
