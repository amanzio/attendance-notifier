# LOT 4 — Notifications et assiduité

**Responsable : Dev 4** ; US06 **Must**, US15 **Should**, US11/US16 **Could**.

## Objectif
Avertir les étudiants des changements de modalité et annulations, gérer les notifications lues/non lues ; associer un lien externe de visio ; rappel 24 h et présences réelles si temps.

## Travail
- Backend : création et liste des notifications internes, statut de lecture, propriété destinataire ; intégration transactionnelle avec LOT 1/3.
- Frontend : liste et indicateur de notifications, accès au lien visio, écran de présences réelles (Could).
- Tests : destinataires corrects, non-duplication, lecture privée, annulation/changement, rappel 24 h si livré.

## KISS
Pas de WebSocket, SMTP, Redis, Celery, service cloud. Rappel Could réalisable par commande locale idempotente déclenchée explicitement (`make reminders`) ; éviter d'annoncer un rappel automatique permanent si aucun ordonnanceur n'est installé.
