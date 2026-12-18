# Règles métier — attandance-notifer

## Règles validées

| ID | Règle | Source |
|---|---|---|
| RM01 | Un étudiant et un formateur consultent leur horaire et les modalités des séances. | US01 |
| RM02 | Un étudiant déclare **au plus une** participation par séance : présentiel, distanciel ou absence. Une modification met à jour la déclaration existante. | US02, P01 |
| RM03 | Un formateur voit quels étudiants participent à distance. | US03 |
| RM04 | Le seuil de présentiel est **50 % par défaut**, configurable par séance. Le formateur conserve sa liberté d'appréciation et décide explicitement d'un basculement. | US04, P08 |
| RM05 | Le formateur peut confirmer le présentiel. | US05 |
| RM06 | Un changement de modalité doit notifier les étudiants concernés. | US06 |
| RM07 | Le motif d'absence est **facultatif** ; l'étudiant peut le renseigner. | US07 |
| RM08 | Le formateur peut voir la liste des étudiants concernés et leurs déclarations. | US08 |
| RM09 | L'étudiant modifie sa participation **avant** l'échéance ; **après**, seul le formateur est autorisé à la modifier. | US09, US10 |
| RM10 | Le formateur peut définir une date et heure limites pour chaque séance. | US10 |
| RM11 | Le rappel pour déclaration manquante est prévu **24 h avant** le début de la séance (US Could), selon une réalisation simple sans infrastructure externe. | US11 |
| RM12 | Une annulation de séance déclenche la notification des étudiants concernés. | US12 |
| RM13 | L'étudiant voit son historique de participation. | US13 |
| RM14 | Le formateur peut imposer le présentiel ; dans ce cas l'option « distanciel » est **désactivée** pour les déclarations nouvelles ou modifiées. | US14 |
| RM15 | Le formateur peut enregistrer un lien de visioconférence externe pour une séance. | US15 |
| RM16 | Le formateur peut enregistrer et comparer présences effectives et participations déclarées. | US16 |
| RM17 | Chaque séance possède une date/heure de début et une date/heure de fin. | P04 |
| RM18 | L'étudiant ne voit que ses propres motifs d'absence ; le formateur autorisé pour la séance peut consulter ceux des étudiants concernés. | P05, P06 |
| RM19 | Le formateur ne peut gérer que les séances qui lui sont attribuées. | P06 |
| RM20 | Une notification a un état **lue / non lue**. | P07 |
| RM21 | Seul le formateur prend la décision de basculer une séance, même si les indicateurs dépassent un seuil. | P08 |
| RM22 | Comptes précréés : **adresse e-mail, prénom, nom, rôle, mot de passe stocké sous forme de hash sécurisé** ; pas d'inscription libre requise. | Décision utilisateur |

## Calculs — attention à deux indicateurs différents

Les consignes exprimées contiennent une tension qu'il faut rendre visible : **US04** parle de « taux de présentiel inférieur à 50 % », tandis que la formule demandée `distanciel / (distanciel + présentiel)` calcule un **taux de distanciel parmi les répondants**, pas le taux de présentiel. De plus, la consigne « inclure les non-déclarants » exige un dénominateur distinct.

Proposition d'affichage **à valider lors du LOT 0** (aucune substitution silencieuse) :
- `taux_distanciel_repondants = distanciel / (distanciel + presentiel)` : **formule explicitement demandée** ; 0 % si aucun répondant, accompagné d'un état « aucune déclaration ».
- `taux_presentiel_global = presentiel / (presentiel + distanciel + sans_declaration)` : **inclut les non-déclarants** pour le seuil de présentiel US04. Les absences déclarées sont exclues de ce dénominateur, hypothèse minimale à confirmer.
- Indicateur d'alerte si `taux_presentiel_global < seuil_presentiel` (50 % par défaut). Le formateur décide toujours ; aucun basculement automatique.

**Ne pas implémenter définitivement la règle de calcul du seuil avant validation collective de cette distinction.**

## Décisions simples proposées sur changement de modalité (autorisation de proposer donnée par l'utilisateur)

1. Passer en **distanciel** change la modalité du cours, pas rétroactivement les déclarations enregistrées ; afficher un avertissement aux étudiants dont la déclaration ne correspond plus au mode de cours, et permettre une mise à jour si l'échéance le permet.
2. Passer en **présentiel imposé** bloque les nouvelles déclarations « distanciel » ; préserver les anciennes déclarations en base pour traçabilité, les marquer « à régulariser » côté formateur sans les effacer ni les changer silencieusement.
3. Lors de chaque changement ou annulation : enregistrer la décision et créer les notifications internes **dans la même transaction** afin d'éviter une séance modifiée sans notifications.
4. Notification interne consultable dans l'application, sans e-mail ni WebSocket à ce stade.

Ces quatre détails sont **des choix de conception proposés**, à approuver avec les contrats partagés.

## Simplifications volontaires
- Pas de statut métier additionnel requis pour « non déclaré » : l'absence de déclaration suffit pour le calcul et l'UI.
- Pas de règle métier supplémentaire sur le droit de déclarer après annulation : l'interface désactive l'action par cohérence, sans concevoir de mécanisme complexe.
- Pas de pièce jointe pour absence, sauf demande ultérieure.
- Hachage des mots de passe : **Argon2id** avec sel géré par la bibliothèque, vérification sécurisée ; jamais de hash maison.

## Sécurité fonctionnelle
Vérifier identité, rôle **et propriété de la ressource** côté backend pour chaque lecture et écriture. Ne pas exposer les motifs d'absence hors des personnes autorisées. Les agents n'ont jamais le droit de lire des fichiers `.env` ou des secrets.
