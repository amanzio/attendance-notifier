# LOT 3 — Décisions formateur

**Responsable : Dev 3** ; US03/US04/US05/US08 : **4 Must**.

## Objectif
Afficher les étudiants et leurs choix, identifier les distanciels, calculer les indicateurs, décider du maintien ou passage en distanciel **explicitement**.

## Travail
- Backend : statistiques de participation et décision sur séance attribuée, transaction atomique avec notifications LOT 4.
- Frontend : vue formateur, liste, indicateurs, actions explicites, message d'avertissement.
- Tests : seuil par défaut 50 %, seuil configurable, autorisation formateur, validation du calcul convenu, zéro division, étudiants sans déclaration.

## Important
L'US04 parle du « taux de présentiel », mais la formule fournie par l'équipe correspond à un ratio de distanciel. **Ne pas résoudre ce conflit seul** : valider la distinction documentée dans `BUSINESS-RULES.md` au LOT 0.
