# Skills utiles à placer / activer pour les agents

Sélection issue de **l'archive `skills.zip` fournie** : ces noms existent dans l'archive, sans que cela garantisse qu'ils soient installés dans chaque environnement d'agent. Installer uniquement les nécessaires et consulter leurs `SKILL.md` au besoin.

## Socle commun — tous les développeurs
| Skill exact | Utilisation |
|---|---|
| `clean-code` | Lisibilité, responsabilités, refactorings ciblés |
| `software-architecture` | Frontières, contrats et architecture minimale |
| `git-advanced-workflows` | Branches, PR, intégration |
| `software-testing` | Tests fonctionnels, unitaires, intégration |
| `web-security` | Rôles, autorisations, secrets, authentification |

## Backend (Dev 2 + lots backend)
`python`, `uv`, `ruff`, `fastapi`, `sqlalchemy-alembic`, `sql`, `postgresql`.

## Frontend (Dev 1 + lots frontend)
`angular-new-app` (**uniquement** LOT 0, création Angular), `angular` (fonctionnalités), `typescript`, `html`, `css-scss`.

## Makefile / scripts (LOT 0)
`bash-defensive-patterns` : utile pour commandes/scripts locaux, sans pipeline de déploiement.

## Facultatif
`ty` pour vérification des types Python si l'équipe le souhaite ; ne pas en faire une dépendance obligatoire.

## Hors périmètre — ne pas placer pour ce projet
`docker-build-strategies`, `docker-project-foundations`, `docker-compose-patterns`, `github-actions`, `odoo-19`, `flask`, `vue-best-practices`, `nuxt`, `skill-development` ; `javascript` est généralement redondant pour ce frontend TypeScript.

## Convention
Ne **jamais** copier tous les contenus des skills dans `AGENTS.md` : y mentionner seulement les chemins et les règles ciblées. Un agent consulte les skills pertinents pour sa tâche, pas toute la bibliothèque. **Aucun skill ne peut outrepasser l'interdiction de lecture des secrets.**
