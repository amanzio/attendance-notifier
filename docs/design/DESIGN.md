# Design — attandance-notifer

## Référence visuelle approuvée
`docs/design/mockup.png` : **dernière planche validée**, créée initialement sous le nom visuel **CoursSync**. Conserver la **direction graphique**, pas l'ancien libellé de marque. L'affichage « attandance-notifer » fait foi pour le nom produit.

## Intention créative
Interface **agenda éditorial**, chaleureuse, épurée, reconnaissable — **pas** un dashboard administratif générique et **pas** une imitation de Teams. L'agenda et la prochaine séance sont le point d'entrée ; les actions de participation sont accessibles sans détour.

## Thèmes
Deux thèmes **clair et sombre**, structure identique, tokens CSS plutôt que duplication des styles ; interrupteur de thème, préférence utilisateur locale et prise en compte du thème système au premier accès.

## Typographie / couleurs de départ
- Titres : Merriweather (avec fallback sans dépendance obligatoire) ; UI : Inter / system.
- Accent violet `#6A4DFF` (référence, à adapter si meilleure fidélité à la planche).
- Présentiel vert `#22C55E`, distanciel bleu `#3B82F6`, absence rouge `#EF4444`, attention ambre `#D97706`.
- Contrastes suffisants ; jamais une information transmise par la couleur seule.

## Disposition
Desktop : navigation latérale discrète + agenda central + informations contextuelles. Mobile : vue verticale, en-tête compact, navigation condensée. Pas de scrolling horizontal ni d'effets décoratifs coûteux.

## Composants probables (seulement si réutilisés)
AppShell, CourseCard, AgendaTimeline, ParticipationSelector, StatusBadge, ThemeToggle, NotificationItem, Dialog, boutons/formulaires communs. Ne pas bâtir un Design System complet.

## Portée de la maquette
La maquette montre des exemples visuels, **pas** des exigences métier. Les 16 US et les règles validées priment. Les textes incohérents générés dans l'image ne doivent pas être recopiés. Validation du socle : capture desktop + mobile dans les deux thèmes.
