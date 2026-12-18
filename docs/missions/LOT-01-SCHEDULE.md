# LOT 1 — Planning et séances

**Responsable : Dev 1** ; US01 **Must**, US10/US12/US14 **Should**.

## Objectif
Consulter l'agenda et gérer les séances attribuées au formateur : date/heure, modalité, échéance de déclaration, annulation et présentiel imposé.

## Travail
- Backend : routes/DTO/services de consultation et gestion des séances (propriété du formateur vérifiée).
- Frontend : agenda étudiant/formateur, détail, actions formateur accessibles et adaptatives, thème clair/sombre.
- Tests : droits d'accès, dates cohérentes, annulation, échéance, présentiel imposé.

## Contrats à partager
Séances et statuts avec LOT 2/3 ; annulation → notification en LOT 4. Ne pas implémenter un second moteur de notifications.

## Terminé quand
US01 fonctionne de bout en bout ; les *Should* sont livrées seulement après les *Must* et une revue d'intégration.
