# Proposition de modèle et de contrats du LOT 0

Document de revue pour le **point de contrôle 1**. Le modèle, les contrats et les décisions ci-dessous restent soumis à l’accord de l’équipe. Les règles de référence sont dans [BUSINESS-RULES.md](BUSINESS-RULES.md) et les priorités dans [USER-STORIES.md](USER-STORIES.md).

## Modèle PostgreSQL proposé

Identifiants UUID opaques. Dates en `timestamptz`, transmises en ISO 8601 avec décalage. Tous les champs ci-dessous sont requis, sauf ceux indiqués facultatifs.

| Entité | Champs et contraintes | Relations |
| --- | --- | --- |
| `User` | `id`, `email` normalisé et unique, `first_name`, `last_name`, `password_hash` Argon2id, `role` (`student`, `trainer`). | Un formateur possède 0 à N séances. Un étudiant est inscrit à 0 à N séances. |
| `CourseSession` | `id`, `title`, `starts_at`, `ends_at` strictement après le début, `trainer_id`, `mode` (`on_site`, `remote`), `status` (`scheduled`, `cancelled`), `on_site_required` (faux par défaut), `on_site_threshold_percent` (entier 0–100, défaut 50), `declaration_deadline`, `meeting_url`, `location` et `mode_confirmed_at` facultatifs. Si présentiel imposé, le mode est `on_site`. | Exactement un formateur. 0 à N inscriptions et notifications. |
| `Enrollment` | Clé composée `(session_id, student_id)`. Les rôles étudiant et formateur sont contrôlés par les services lors du provisionnement. Une relation absente retire l’accès à la séance. | Séance N ↔ N étudiant. Cette ligne constitue le dénominateur de départ et autorise la déclaration. |
| `Participation` | Clé composée et FK vers `Enrollment`. `choice` (`on_site`, `remote`, `absent`), `absence_reason` facultatif, autorisé uniquement avec `absent` et limité à 500 caractères, `updated_at`. | Une inscription a 0 ou 1 déclaration. Une ligne absente représente un non-déclarant. |
| `Notification` | `id`, `session_id`, `recipient_id`, `kind` (`mode_changed`, `on_site_confirmed`, `session_cancelled`, `declaration_reminder`), `created_at`, `read_at` facultatif, `mode` facultatif conservant le mode annoncé lors d’une décision. L’index destinataire/date sert à la boîte de réception. | Exactement un destinataire et une séance. Un rappel au plus par couple séance/destinataire via unicité partielle. |
| `EffectiveAttendance` (Could) | Clé composée et FK vers `Enrollment`. `choice` (`on_site`, `remote`, `absent`), `recorded_at`. | Une inscription a 0 ou 1 présence effective. L’absence de saisie reste distincte d’une présence effective `absent`. |
| `AuthSession` | `token_hash` unique, `user_id`, `expires_at`. | Un compte a 0 à N sessions de connexion révocables. |

L’annulation conserve la séance et ses relations. Le provisionnement des comptes, séances et inscriptions est réalisé localement pour l’exercice. La suppression en cascade n’est pas nécessaire au MVP. Les requêtes d’accès prévoient un index sur `Enrollment(student_id, session_id)` et sur `CourseSession(trainer_id, starts_at)`.

## DTO et conventions HTTP proposés

Préfixe `/api`, JSON en `snake_case`. Champs facultatifs en lecture représentés par `null`. Un `PATCH` conserve les champs omis et efface les champs facultatifs envoyés à `null`. Les listes bornées ont `limit` (1–100, défaut 50), `offset` (défaut 0) et la réponse `{items, next_offset}`, avec tri total et identifiant en départage. Le relevé du formateur contient au plus le groupe de la séance pour l’exercice.

- `Account` contient `id, email, first_name, last_name, role`. `StudentSummary` contient `id, first_name, last_name`.
- `Session` contient `id, title, starts_at, ends_at, trainer, location, status, mode, on_site_required, declaration_deadline, meeting_url, mode_confirmed_at`. `trainer` expose seulement `id, first_name, last_name`. `meeting_url` accepte HTTPS uniquement et reste filtré par accès à la séance.
- `Participation` contient `choice, absence_reason, updated_at`. `ParticipationInput` contient `choice` et éventuellement `absence_reason`. Chaîne vide ou uniquement composée d’espaces traitée comme `null`. Le `PUT` remplace la déclaration et peut être répété, y compris si la réponse précédente s’est perdue. Après échéance, une mutation de l’étudiant reste refusée.
- `Roster` contient `students[{student, participation, needs_review}]` et `statistics{on_site, remote, absent, undeclared, remote_response_rate_percent, overall_on_site_rate_percent, has_mode_responses, on_site_threshold_percent, below_threshold}`. Un étudiant sans déclaration a `participation: null`.
- `Notification` contient `id, session_id, kind, created_at, read_at, mode`. L’interface compose son libellé à partir du type et du mode annoncé. `EffectiveAttendanceInput` contient `choice`. `EffectiveAttendance` ajoute `recorded_at`.

| US | Route relative à `/api` | Requête → réponse | Accès |
| --- | --- | --- | --- |
| Socle auth | `POST /auth/login` | `{email, password}` → 200 `Account` et cookie | Public, réponse d’échec générique |
| Socle auth | `GET /auth/me`, `POST /auth/logout` | 200 `Account` ou 204 (suppression du cookie et révocation) | Soi-même |
| US01 | `GET /sessions?from=&to=`, `GET /sessions/{id}` | 200 liste de `Session` ou `Session`; l’intervalle de l’agenda est `[from,to)` sur le début, tri croissant | Étudiant inscrit ou formateur attribué |
| US10, US14, US15 | `PATCH /sessions/{id}` | Champs éditables `declaration_deadline, on_site_required, on_site_threshold_percent, meeting_url` → 200 `Session` | Formateur attribué |
| US12 | `PUT /sessions/{id}/cancellation` | Sans corps → 200 `Session` avec statut annulé, répétition sans nouveau message | Formateur attribué |
| US02, US07, US09 | `GET/PUT /sessions/{id}/participation/me` | 200 `Participation` ou `null` en lecture; `ParticipationInput` → 200 `Participation` en écriture | Étudiant inscrit, mutation conditionnée par l’échéance |
| US09 | `PUT /sessions/{id}/participations/{student_id}` | `ParticipationInput` → 200 `Participation` | Formateur attribué, étudiant inscrit à cette séance |
| US13 | `GET /me/participations` | 200 liste des séances passées du compte avec `{session, participation, effective_attendance}`; deux derniers champs facultatifs, tri par début décroissant | Étudiant connecté |
| US03, US04, US08 | `GET /sessions/{id}/roster` | 200 `Roster` (ordre par nom, prénom et identifiant) | Formateur attribué |
| US04, US05 | `PUT /sessions/{id}/mode-decision` | `{mode}` → 200 `Session`; un état déjà confirmé identique conserve sa date de confirmation | Formateur attribué |
| US06, US11, US12 | `GET /notifications`, `PUT /notifications/{id}/read` | 200 liste triée de la plus récente, ou 200 `Notification` avec première date de lecture conservée | Destinataire uniquement |
| US16 | `GET /sessions/{id}/effective-attendances`, `PUT /sessions/{id}/effective-attendances/{student_id}` | 200 listes comparatives `[{student, participation, effective_attendance}]`, ou `EffectiveAttendanceInput` → 200 `EffectiveAttendance` | Formateur attribué, étudiant inscrit à cette séance |

Les erreurs métier fournissent `{detail: {code, message}}` avec `code` stable. 401 sans identité, 403 pour une action interdite au rôle, 404 hors du périmètre objet, 422 pour une entrée invalide (détails de validation sans valeur sensible), 409 pour `declaration_closed`, `remote_disallowed`, `session_cancelled` ou `incompatible_mode`. Une déclaration ou une décision concurrente charge la séance dans sa transaction avant de revalider ses contraintes. La mise à jour et les notifications correspondantes valident ensemble, via le service de notification commun. Une répétition d’un état déjà enregistré ne crée pas de doublon.

## Authentification proposée

Comptes précréés, sans inscription, administration ou récupération dans l’application. Connexion email/mot de passe et vérification Argon2id via une bibliothèque reconnue. Session opaque aléatoire et révocable, dont seul le digest est stocké. Cookie `HttpOnly`, `SameSite=Lax`, `Secure` sous HTTPS, chemin `/api`, durée proposée de 8 h. L’UI et l’API partagent une origine. Les mutations authentifiées vérifient le jeton XSRF avec cookie distinct lisible par Angular et en-tête correspondant; la connexion vérifie l’origine et exige JSON. Limiter les tentatives de connexion et retourner la même erreur pour un email absent et un mot de passe incorrect. Aucun endpoint ne restitue les hashes ou les motifs non autorisés.

## Décisions à faire valider

1. **Deux taux.** Distanciel parmi les répondants = `remote / (remote + on_site)`. Présentiel global = `on_site / (on_site + remote + undeclared)`. Les absences déclarées sont exclues par hypothèse. Si le dénominateur global est nul, proposer un taux `null` et aucune alerte. Si le dénominateur répondants est nul, proposer 0 % avec `has_mode_responses: false`. Comparer avant arrondi et déclencher l’alerte pour un taux strictement inférieur au seuil. Exemples au seuil 50 % : 2 présentiels, 1 distanciel, 2 non-déclarants, 1 absent → 33,33 % distanciel et 40 % présentiel, alerte. Un présentiel et un non-déclarant → 50 %, sans alerte. Tous absents → taux global indéterminé. Tous non-déclarants → 0 % global et alerte indicative. Toute décision reste manuelle.
2. **Échéance.** Proposer le début de la séance si aucune échéance explicite n’est saisie, avec `now < deadline` pour l’étudiant, et borner une échéance explicite à l’heure de début. Confirmer que le formateur peut intervenir avant comme après, et que toute écriture est refusée après annulation. Confirmer si une déclaration initiale émise après échéance suit la même règle qu’une modification.
3. **Modalité.** Proposer de conserver les déclarations, avec signalement d’un choix devenu incompatible. Confirmer si une séance passée en distanciel interdit aussi les nouvelles déclarations en présentiel. Proposer qu’activer le présentiel obligatoire pendant une séance à distance renvoie 409 jusqu’à décision de retour sur site.
4. **Notifications.** Proposer tous les inscrits comme destinataires, même sans déclaration. Confirmer si la première confirmation de maintien sur site (US05) crée une notification, et quelles confirmations répétées doivent rester silencieuses. Le rappel vise les non-déclarants des séances non annulées. Confirmer la fenêtre de rattrapage si la commande n’a pas tourné à 24 h et si une échéance déjà dépassée supprime le rappel.
5. **Assiduité et visibilité.** Confirmer si l’historique étudiant affiche aussi la présence effective et si le lien de réunion est visible pour tous les inscrits d’une séance à distance. Confirmer si l’assiduité peut être saisie dès le début, seulement après la fin, ou aussi pour une séance annulée.
6. **Provisionnement et identité.** Confirmer qui fournit les inscriptions de démonstration et si l’on valide le cookie de session, sa durée, et la normalisation des emails. Les règles de suppression et d’édition du planning restent hors du MVP.

## Dépendances entre lots

| Lot | Contrat fourni | Contrat consommé |
| --- | --- | --- |
| 1 Planning | `Session`, droits sur inscription, état, échéance et présentiel imposé | Auth commune et service de notification du lot 4 pour l’annulation |
| 2 Déclarations | `Participation`, écriture unique et motif privé | `Session` et contrôle inscription/échéance du lot 1 |
| 3 Formateur | `Roster`, taux et décision explicite | Inscrits du lot 1, choix du lot 2, service de notification du lot 4 |
| 4 Notifications | Écriture dans la transaction de l’appelant, boîte privée et lecture | Séances/inscriptions du lot 1, déclarations du lot 2 et décisions du lot 3 |

Le contrat du service de notification doit être figé avant la première mutation de séance. L’équipe décide qui porte l’authentification commune, puis convient d’un ordre unique de migrations pour éviter des têtes Alembic concurrentes.
