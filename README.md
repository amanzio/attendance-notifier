# attandance-notifer

Installer Git, uv, Node.js 24.15+ (branche 24) avec npm et PostgreSQL 18. Démarrer le service PostgreSQL local. Sous Windows, utiliser PowerShell.

## Cloner et installer

```bash
git clone --branch feature/lot-01-schedule https://github.com/amanzio/attendance-notifier.git
cd attendance-notifier
uv python install 3.12
```

Sous Linux ou macOS avec Make, lancer `make install`. Sous Windows ou sans Make, depuis la racine :

```powershell
uv sync --project backend --locked
npm ci --prefix frontend
```

## Créer la base une seule fois

Utiliser un compte PostgreSQL existant autorisé à créer une base. Le mot de passe demandé est celui de ce compte PostgreSQL. Le mot de passe maître de pgAdmin sert uniquement à ouvrir pgAdmin.

**Windows** — dans pgAdmin, ouvrir le serveur local puis clic droit sur Databases → Create → Database. Saisir `attendance_notifier_dev`, choisir le compte connecté comme propriétaire (souvent `postgres`) et enregistrer.

**Linux** — avec le compte PostgreSQL existant `postgres` :

```bash
sudo -u postgres psql -d postgres -c 'CREATE DATABASE attendance_notifier_dev;'
```

**macOS** — avec le rôle local portant le nom de votre utilisateur :

```bash
psql -d postgres -c 'CREATE DATABASE attendance_notifier_dev;'
```

Pour un autre rôle, ajouter `-U nom_du_role` à psql. Si la connexion TCP exige un mot de passe inconnu, demander à l’administrateur du serveur local.

## Configurer le backend

Linux et macOS :

```bash
test -e backend/.env || cp backend/.env.example backend/.env
```

Windows :

```powershell
if (!(Test-Path backend/.env)) { Copy-Item backend/.env.example backend/.env }
```

Dans `backend/.env`, remplacer le nom et le mot de passe fictifs par ceux du propriétaire de la base. Encoder les caractères réservés du mot de passe dans l’URL. Une variable DATABASE_URL déjà définie dans le terminal est prioritaire.

```dotenv
DATABASE_URL=postgresql+psycopg://postgres:EXEMPLE_A_REMPLACER@127.0.0.1:5432/attendance_notifier_dev
```

## Migrer et démarrer

Depuis la racine, exécuter la migration puis démarrer les deux serveurs dans deux terminaux distincts.

| Étape | Linux/macOS avec Make | Windows ou sans Make |
| --- | --- | --- |
| Migration | `make migrate` | `uv run --directory backend --locked alembic upgrade head` |
| Terminal 1 | `make dev-back` | `uv run --directory backend --locked uvicorn app.main:app --reload` |
| Terminal 2 | `make dev-front` | `npm start --prefix frontend` |

[Agenda](http://127.0.0.1:4200) · [Swagger](http://127.0.0.1:8000/docs) · [Santé](http://127.0.0.1:8000/api/health)

### Démonstration locale

Après la migration, depuis la racine, sur la base de développement uniquement :

```bash
uv run --directory backend --locked python -m app.demo
```

La commande crée cinq séances du lundi au vendredi de la semaine du premier lancement et inscrit l’étudiant aux cinq. Une relance conserve les séances et les comptes existants de la démonstration.

| Profil | E-mail | Mot de passe fictif |
| --- | --- | --- |
| Formateur | formateur@example.com | Formateur123 |
| Étudiant | etudiant@example.com | Etudiant123 |

## Exécuter les tests

```bash
make test-back
make test-front
```

Les tests backend utilisent des données fictives. Pour un futur test de persistance, créer une base isolée. Le test frontend du thème est exécuté par `make test-front`, `make test` et `make check`. Son échec est non bloquant pour la revue de cet exercice et reste visible.

## Commandes Make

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

## Travailler par lots

Créer une branche par lot et utiliser des commits Conventional Commits en anglais. Faire relire la pull request avant intégration. Consulter les [consignes agents](AGENTS.md), les [lots](docs/DEVELOPMENT-LOTS.md) et les [contrats validés du LOT 0](docs/CONTRACTS-LOT-00.md). Coordonner les changements de schéma et de contrat avant le développement parallèle.
