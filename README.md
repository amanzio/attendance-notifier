# attandance-notifer

Exercice à quatre développeurs pour coordonner les séances et les déclarations de participation.

## 1. Prérequis

- Git, Make, Python **3.12** et [uv](https://docs.astral.sh/uv/getting-started/installation/).
- Node.js **24.15+ dans la branche 24** recommandé, avec npm fourni. Angular 22 accepte aussi Node **22.22.3+** dans la branche 22 ou **26.x**. [Matrice Angular](https://angular.dev/reference/versions)
- PostgreSQL **18** pour la base locale.

## 2. Cloner le dépôt

```bash
git clone https://github.com/amanzio/attendance-notifier.git
cd attendance-notifier
git switch --track origin/codex/lot-0-foundation
```

Utiliser la branche du LOT 0 pendant la revue. Après son intégration, partir de la branche commune indiquée par l’équipe.

## 3. Installer les dépendances

```bash
cd backend
uv python install 3.12
cd ..
make install
```

`make install` utilise `backend/uv.lock` et `frontend/package-lock.json`. Exécuter toutes les commandes `make` depuis la racine.

## 4. Installer et démarrer PostgreSQL

Sur Debian ou Ubuntu, avec PostgreSQL 18 disponible dans les dépôts de la distribution ou [du projet PostgreSQL](https://www.postgresql.org/download/linux/) :

```bash
sudo apt install postgresql-18
sudo systemctl start postgresql
pg_isready -h 127.0.0.1 -p 5432
```

Sur macOS avec [Homebrew](https://formulae.brew.sh/formula/postgresql%4018) :

```bash
brew install postgresql@18
brew services start postgresql@18
"$(brew --prefix postgresql@18)/bin/pg_isready" -h 127.0.0.1 -p 5432
```

## 5. Créer la base et le rôle

Ouvrir une session d’administration locale avec `sudo -u postgres psql -d postgres` sous Linux ou `"$(brew --prefix postgresql@18)/bin/psql" -d postgres` sur macOS. Dans `psql`, exécuter :

```sql
CREATE ROLE attendance_app LOGIN;
\password attendance_app
CREATE DATABASE attendance_notifier_dev OWNER attendance_app;
\q
```

`\password` demande le mot de passe sans l’afficher. Cette création se fait une fois par installation locale.

## 6. Configurer l’environnement

```bash
test -e backend/.env || cp backend/.env.example backend/.env
```

Dans `backend/.env`, utiliser le format ci-dessous et remplacer le mot de passe fictif par celui saisi dans `psql`. Encoder les caractères réservés du mot de passe pour une URL.

```dotenv
DATABASE_URL=postgresql+psycopg://attendance_app:EXEMPLE_A_REMPLACER@127.0.0.1:5432/attendance_notifier_dev
```

Le backend et Alembic chargent ce fichier automatiquement. Une variable `DATABASE_URL` déjà définie dans le processus est prioritaire. Git ignore `backend/.env`.

## 7. Appliquer les migrations

```bash
make migrate
```

Le socle configure Alembic. La révision 0001_foundation crée les sept tables partagées.

## 8. Démarrer l’application

```bash
make dev-back   # Terminal 1
make dev-front  # Terminal 2
```

- [Application Angular](http://127.0.0.1:4200)
- [Swagger](http://127.0.0.1:8000/docs)
- [Santé de l’API](http://127.0.0.1:8000/api/health)

Angular transmet les requêtes `/api/**` au backend en local.

## 9. Exécuter les tests

```bash
make test-back
make test-front
```

Les tests backend utilisent des données fictives. Pour un futur test de persistance, créer une base isolée. Le test frontend du thème est exécuté par `make test-front`, `make test` et `make check`. Son échec est non bloquant pour la revue de cet exercice et reste visible.

## 10. Commandes Make

| Commande | Effet |
| --- | --- |
| `make help` | Afficher les commandes |
| `make install`, `make install-back`, `make install-front` | Installer depuis les verrous |
| `make lock` | Mettre à jour volontairement les verrous |
| `make migrate` | Appliquer les migrations présentes |
| `make dev-back`, `make dev-front` | Démarrer les serveurs locaux |
| `make test`, `make test-back`, `make test-front` | Exécuter les suites |
| `make lint`, `make format` | Vérifier le Python avec Ruff ou formater les sources |
| `make build`, `make check` | Compiler Angular ou lancer les contrôles complets |
| `make reminders` | Consulter la mission des rappels, prévue au LOT 4 |

## 11. Travailler par lots

Créer une branche par lot et utiliser des commits Conventional Commits en anglais. Faire relire la pull request avant intégration. Consulter les [consignes agents](AGENTS.md), les [lots](docs/DEVELOPMENT-LOTS.md) et les [contrats validés du LOT 0](docs/CONTRACTS-LOT-00.md). Coordonner les changements de schéma et de contrat avant le développement parallèle.

## 12. Problèmes courants

- **PostgreSQL inaccessible** — vérifier le service et le port avec `pg_isready -h 127.0.0.1 -p 5432`.
- **Connexion refusée pour le rôle** — vérifier le propriétaire de la base, le mot de passe et son encodage dans l’URL. Si un ancien `DATABASE_URL` masque le fichier local, le retirer du shell avec `unset DATABASE_URL`.
- **Installation verrouillée en échec** — vérifier les versions de Python et de Node, la présence des deux verrous et leur correspondance avec les manifestes. Garder la résolution des dépendances dans une mise à jour dédiée.
- **Port 4200 ou 8000 occupé** — libérer le port avant de relancer `make dev-front` ou `make dev-back`. Le proxy Angular cible le port 8000.
