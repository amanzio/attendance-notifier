# Lots de développement — 4 développeurs

## Attribution
| Lot | Responsable | US | Priorités |
|---|---|---|---|
| LOT 0 | Toute l'équipe | Socle technique, graphique, sécurité, contrats | Prérequis |
| LOT 1 | Dev 1 | US01, US10, US12, US14 | 1 Must, 3 Should |
| LOT 2 | Dev 2 | US02, US07, US09, US13 | 2 Must, 1 Should, 1 Could |
| LOT 3 | Dev 3 | US03, US04, US05, US08 | 4 Must |
| LOT 4 | Dev 4 | US06, US11, US15, US16 | 1 Must, 1 Should, 2 Could |

Chaque responsable livre **API + UI + tests** de son lot, après contrat partagé. Les dépendances sont explicitées dans chaque mission (`docs/missions/`).

## LOT 0 — responsabilités
| Travail | Responsable | Validation |
|---|---|---|
| Monorepo, Git, Angular CLI, SCSS | Dev 1 | Frontend démarre |
| Socle UI « agenda éditorial », thème clair/sombre, responsive | Dev 1 | Captures desktop/mobile dans les 2 thèmes |
| uv, FastAPI, SQLAlchemy, PostgreSQL, Alembic, Ruff | Dev 2 | Backend et migration démarrent |
| Modèles, API et règles de calcul | Dev 3 | Accord collectif sur entités / endpoints / seuil |
| Fixtures, tests locaux, parcours critiques | Dev 4 | Smoke tests reproductibles |
| AGENTS.md / confidentialité / Makefile / règles métier | Équipe | Revue collective |

## Vagues
1. *Must* : US01, US02, US03, US04, US05, US06, US07, US08.
2. *Should* : US09, US10, US12, US14, US15.
3. *Could* : US11, US13, US16.

## Interfaces de coordination
- LOT 1 définit les séances, horaires, annulations, échéances et présentiel imposé.
- LOT 2 définit les déclarations, motifs facultatifs et historique.
- LOT 3 lit les déclarations pour ses indicateurs et modifie la modalité d'une séance.
- LOT 4 crée les notifications de changement/annulation, les liens de réunion et l'assiduité.

Se mettre d'accord sur les identifiants, DTO, erreurs et événements métier *avant* les développements parallèles. Les changements de schéma/contrat passent par revue collective.

## Contrôles humains
1. Modèle de données + contrats API + calcul du seuil.
2. Socle graphique (desktop/mobile × clair/sombre).
3. LOT 0 exécutable avec Makefile.
4. Intégration des Must.
5. Validation finale des Should/Could réalisés.

Git : branche par lot + PR ; revues humaines, pas de CI automatisée.
