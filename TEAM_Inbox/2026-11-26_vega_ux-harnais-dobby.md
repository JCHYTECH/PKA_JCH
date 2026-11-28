# UX & Architecture d'information — le harnais Dobby

**Auteure** : Vega 🦚 (Creative Director — Web & Brand, PKA_JCH)
**Date** : 2026-11-26
**Statut** : Proposition d'IA/UX — à ratifier par JC, à confronter à `TEAM_Inbox/2026-11-26_forge_architecture-harnais-dobby.md`
**Nature du harnais traitée** : **ergonomique** (`docs/system/harnais-pka.md:24`). Je cadre *où* et *comment* le fonctionnel, l'organisationnel et le structurel deviennent visibles — je ne spécifie ni les routes, ni le modèle de jobs, ni les permissions (c'est Forge).
**Cible** : JC, opérateur. Pas développeur. Il pilote une équipe d'agents et un portefeuille de 9 projets. Il ne lit pas de diff, il ne tape pas de commande : il **décide, trie, lance, vérifie**.

**Alignements pris en compte** (livrés le même jour) :
- Forge 🦦 — architecture serveur, `actions-catalogue.json`, 4 natures → 4 zones d'IHM (`2026-11-26_forge_architecture-harnais-dobby.md`).
- Iris 🦅 — patterns d'interfaces d'opérateur : « page d'accueil = travaux en cours », « bandeau narré », « carte d'approbation », « panneau livrables » (`2026-11-26_iris_veille-harnais-dashboard.md:283-297`).
- Dobby 🦉 — catalogue des ~65 opérations (`docs/system/catalogue-operations.md`).

---

## 0. Résumé exécutif — les 6 décisions de design

| # | Décision | Pourquoi (une ligne) |
|---|----------|----------------------|
| **D1** | **`harnais.html` = une page d'accueil, pas un menu.** Le Hub actuel est une page de liens (`hub.html:437-462` : 10 entrées de nav, 10 cartes projet codées en dur). On la remplace par un **cockpit à 8 zones** qui répond à « qu'est-ce qui m'attend, là, maintenant ? ». | Un opérateur ouvre son écran 10-20 fois par jour pour *savoir*, pas pour *naviguer*. |
| **D2** | **Le radar ne montre que ce qui attend JC ou ce qui est cassé.** Zéro métrique de vanité. Chaque item porte **une** action à un clic. | Le radar actuel est un sac de compteurs (`hub.html:186-204`) sans hiérarchie d'action : il informe sans faire agir. |
| **D3** | **Trois choses, jamais trente.** Un bandeau « Priorité du jour » plafonné à **3 cartes** en haut du cockpit. Si rien ne bloque → « Rien ne bloque. ». | La charge mentale d'un solo-operator est la ressource rare, pas l'écran. |
| **D4** | **Un clic sur l'intention, pas sur la mécanique.** Aucune modale. Le `dry_run` par défaut s'affiche **en aperçu inline** ; la confirmation se fait **dans le bouton** (5 s) ; l'exécution devient une **ligne d'activité** visible. | `confirm: true` côté serveur (Forge §4.2) ne doit pas se traduire par une boîte de dialogue sur 5 boutons. |
| **D5** | **Aucune action invisible.** Toute action asynchrone crée une **opération** dans le rail droit : libellé, âge, état, résultat, lien vers le livrable. | `POST /api/v1/actions/{id}` répond `202 + job_id` : sans UI de jobs, JC clique dans le vide. |
| **D6** | **5 pages + 1 tiroir, pas 9 pages.** Je propose de **fusionner** `routage.html`, `memoire.html`, `equipe.html` en onglets de `systeme.html`, et de garder les anciennes URLs en redirection. | Forge propose 9 fichiers HTML (§3, l. 386-391) : c'est une carte de développeur, pas une carte d'opérateur. |

**Les 3 chiffres qui justifient le chantier** (mesurés dans le workspace) :
- **53** tâches TTD consolidées, dont **28** lignes dont le propriétaire contient « JC » (`grep -c "(JC" JCH_Inbox/03_PROJECTS/TTD.md`).
- **3 listes de projets divergentes** : 7 sections dans `TTD.md` (l. 5, 21, 39, 48, 54, 62, 74), 10 cartes codées en dur dans `hub.html:643-687`, 9 projets dans `RESUME-PROJETS.md:13-21`.
- **3.31:1** de contraste pour `--texte-mute` sur `--carte-bg` (échec WCAG AA 4.5:1), utilisé pour les libellés de section à **9 px** (`hub.html:71-75`).

---

## 1. Diagnostic de l'existant — ce que le code dit de l'expérience

Lecture de `JCH_Inbox/01_DASHBOARDS/hub.html` (949 lignes, dont 419 de CSS inline) et de `assets/pka-theme.css` (204 lignes).

| # | Fait observé | Preuve | Conséquence UX |
|---|--------------|--------|----------------|
| 1 | **Deux sources de tokens.** Le bloc `:root` complet est dupliqué dans la page alors qu'il existe dans la feuille partagée. | `hub.html:12-31` vs `pka-theme.css:1-37` | Toute évolution de palette se fait en deux endroits → dérive garantie. Le design system doit tenir dans **un seul fichier de tokens**. |
| 2 | **Une seule colonne de contenu, pas de rail persistant.** Le « Radar d'Attention » est un panneau dans la grille : il défile avec la page. | `hub.html:97` (`.main` max 1100 px), `hub.html:100-105` (`.command-panel` 2 col.) | L'état du système disparaît dès qu'on scrolle vers les projets ou la recherche. Or c'est l'information la plus consultée. |
| 3 | **Le radar est un sac de compteurs** sans définition de sévérité ni d'action associée. | `hub.html:186-204`, alimenté par `hub.html:704-735` (`inboxPending`, `blocked`, `cost_30d`) | JC ne distingue pas « 12 éléments en inbox » de « 3 éléments qui bloquent la P0 du 15/12 ». Le radar doit être **trié par conséquence**, pas par volume. |
| 4 | **Trois listes de projets divergentes.** | `hub.html:643-687` (10 cartes, dont `10_FUTURE_INVEST` archivé) · `INDEX.md` (8 projets) · `RESUME-PROJETS.md:13-21` (9 projets, « `10_FUTURE_INVEST` archivé ») · `TTD.md` (7 sections) | Le portefeuille affiché n'est pas le portefeuille réel. **Toute vue projet doit lire une source unique** (`/api/v1/projects` + `TTD.md`), jamais du HTML. |
| 5 | **La colonne « Terminé » du kanban sera structurellement vide** : `TTD.md` n'est régénéré que depuis les blocs `TTD — Pending`. | `TTD.md:2` vs `pka_kanban_source.py:34-37,52-60` (gère `[x]` → `Termine`) | Afficher 4 colonnes dont une vide en permanence = bruit. « Terminé » doit devenir un **compteur repliable**. |
| 6 | **« En validation » est un statut propriétaire de JC**, noyé parmi les autres. | `pka_kanban_source.py:34-37` + label `en-attente-jch` (`:63-70`) ; 28 lignes `(JC…)` sur 53 | Ce n'est pas une colonne, c'est **la file de travail de JC**. Elle mérite une vue sauvée par défaut : « Ma file ». |
| 7 | **Aucune surface pour les agents / tâches durables / sous-agents.** Le Hub ne sait dire que `teamActive` (un entier). | `dashboard_server.py:624-628` (`active_team_count`) ; aucun appel `task_list` dans `hub.html:699-946` | La question n°1 d'un opérateur d'agents (« qui travaille sur quoi ? ») n'a **pas d'écran**. C'est la zone la plus neuve à concevoir. |
| 8 | **Aucune trace d'action.** `launchModel()` affiche « ✓ Terminal ouvert » 3 s, puis revient à l'état initial. | `hub.html:896-925` | Après un clic, l'information disparaît. Aucun historique, aucun lien vers ce que l'action a produit. |
| 9 | **Contrastes en échec sur trois usages courants** (calcul WCAG). | `--texte-mute #6b7280` sur `--carte-bg #24211e` = **3.31:1** ; `--rouge-alert #d9534f` sur carte = **4.04:1** ; blanc sur `--ocre #b8824a` = **3.32:1** (`hub.html:395-411`, `.launch-btn`) | Textes < 4.5:1 sur fond sombre : lisibilité dégradée sur iPad en extérieur, et bouton primaire qui « bave ». Correction chiffrée en §6.4. |
| 10 | **Aucun état de focus clavier.** Les deux seuls `:focus` suppriment l'outline. | `hub.html:262`, `hub.html:269` (`outline: none`) | Navigation clavier impossible à suivre. Un harnais d'opérateur se pilote aussi au clavier. |
| 11 | **Les polices ne sont pas chargées par le design system.** Chaque page réimporte Google Fonts ; la page générée ne l'importe pas. | `hub.html:8-9`, `kanban.html:7`, `dobby-live.html:8-9` ; `JCH_Inbox/todo-jch.html:6-7` = CSS seul alors que `todo-jch.html:16` utilise `'Space Grotesk'` | La page « Things To Do » de JC s'affiche en police système, pas dans la police de la marque. |
| 12 | **Le vocabulaire est mélangé** : « Hub », « Poste de pilotage », « Lanceurs LLM », « Superviseur Système », « Dobby Live », « Modèles », « Découvertes ». | `hub.html:439-455` | Trois métaphores concurrentes (hub / cockpit / superviseur). Un opérateur apprend un lexique, pas trois. |

---

## 2. Principes UX — 7 règles opposables

Chaque principe est écrit pour être **testable** : il se vérifie sur une capture d'écran, sans discussion.

### P1 — Une page d'accueil, pas un menu
La première page répond à *« qu'est-ce qui m'attend ? »* en moins de 5 secondes, sans scroller. Aucune page d'accueil ne contient de liste de liens comme contenu principal.
*Anti-pattern évité* : le hub-link actuel (`hub.html:437-462`).

### P2 — Le radar ne montre que ce qui attend JC ou ce qui est cassé
Trois sévérités seulement : `critique` (bloque une échéance), `attention` (attend une décision ou une validation JC), `calme`. Un compteur qui ne déclenche aucune action **n'entre pas** dans le radar : il va dans la zone « État ».
*Conséquence* : chaque ligne du radar est un lien vers **l'objet qui la justifie** — jamais vers une page de rubrique.

### P3 — Trois choses, jamais trente
Le bandeau de priorité est plafonné à **3 cartes**. S'il y a 12 urgences, on en montre 3 et la dernière ligne dit « +9 autres dans Ma file ». Un opérateur qui voit 30 urgences n'en traite aucune.
*Preuve terrain* : 28 tâches attendent JC aujourd'hui ; les afficher toutes est un aveu d'échec de tri, pas une fonctionnalité.

### P4 — Un clic sur l'intention, pas sur la mécanique
- Le bouton dit le **résultat** (« Router l'inbox »), jamais la commande (`bin/pka-route`).
- Le `dry_run` par défaut est un **aperçu inline** (« 4 fichiers seraient déplacés : 3 → ARTEON, 1 → IOT »), pas une case à cocher abstraite.
- La confirmation est **dans le bouton** : il devient « Confirmer ? » pendant 5 s, puis revient. **Aucune modale, aucun dialogue natif.**
- Après exécution, le bouton devient un **état** (« ✓ 4 déplacés · voir »), pas un retour au repos.

### P5 — Aucune action invisible
Chaque action produit une **opération** dans le rail « Activité » (persistant, sur toutes les pages) : libellé, âge (`il y a 3 s`), état (`en cours` / `✓` / `⚠`), durée, résultat cliquable. C'est le « bandeau narré » demandé par Iris (§1 Cowork, §2 OpenHands).
*Règle dure* : si une action ne peut pas produire d'opération, elle n'a pas sa place sur la page d'accueil.

### P6 — Le chiffre avant le mot
Toute valeur quantitative est en mono (`IBM Plex Mono`), tabulaire, alignée, l'unité dans le **libellé** et non dans le nombre. Un libellé ne porte jamais un chiffre.
*Anti-pattern évité* : `hub.html:252-253` (`.k-val` / `.k-label`) est déjà juste — c'est le seul endroit du Hub où la hiérarchie chiffre→mot est respectée. On la généralise.

### P7 — Même vocabulaire partout (et en français)
Un seul lexique, 14 termes (Annexe A), appliqué à l'identique dans la nav, les titres, les boutons, les états vides et les erreurs. Interdits : « lanceur », « superviseur », « payload », « job », « token », « dashboard », « cockpit ».
*Traduction* : « job chip » → **opération** ; « run » → **exécution** ; « Inbox » reste « Inbox » (nom du dossier `00_INBOX`, JC l'utilise déjà).

---

## 3. Architecture d'information — hiérarchie des zones et des pages

### 3.1 L'arborescence (2 niveaux, jamais 3)

```
PKA · Harnais Dobby                                  127.0.0.1:8787
│
├── ① harnais.html ....... COCKPIT (accueil) ............. 8 zones
│      └── tiroir : livre.html?path=…  (lecteur markdown — on ne quitte jamais l'écran)
│
├── ② ma-file.html ....... MA FILE (ce qui attend JC) .... vue par défaut du kanban
├── ③ travaux.html ....... TRAVAUX (tout le TTD, par projet)  = kanban.html renommé
├── ④ inbox.html ......... INBOX & LIVRABLES ............. atterrissage + triage
│
├── ⑤ systeme.html ....... SYSTÈME ....................... 4 onglets (ancres)
│      ├── #agents ....... roster, tâches durables, automations, activité
│      ├── #modeles ...... routage, santé M1, soldes providers
│      ├── #couts ........ 24 h / 7 j / 30 j, par modèle, par script
│      └── #memoire ...... States, dernier /save, dérive, Honcho
│
├── ⑥ actions.html ....... ATELIER (les ~65 opérations) .. filtrable par nature
│
└── Outils (bas du rail) . Découvertes · Dobby Live (voix) · Organigramme
```

**Règle de profondeur** : aucune page au-delà de 2 niveaux. Les onglets de `systeme.html` sont des **ancres** (`#agents`, `#modeles`, `#couts`, `#memoire`), pas des fichiers — donc deep-linkables et bookmarkables sans multiplier les URLs.

### 3.2 Les 6 pages : rôle, question de JC, source de vérité

| Page | Rôle (une phrase) | Question de JC | Source de vérité |
|------|-------------------|----------------|------------------|
| **① `harnais.html`** | Cockpit : l'état du système et les 3 choses à faire | « Où j'en suis, qu'est-ce qui m'attend ? » | agrégat `/api/v1/status` + `kanban/summary` + `cost` + `inbox` |
| **② `ma-file.html`** | La file personnelle de JC, tous projets confondus | « Qu'est-ce que JE dois faire ou valider ? » | `/api/v1/kanban/cards?awaiting_jch=1` (label `en-attente-jch`) |
| **③ `travaux.html`** | Le kanban complet, le TTD par projet, l'historique | « Où en est ARTEON ? Qui bloque ? » | `TTD.md` via `pka_kanban_source.py` (source unique, décision JC 26/11) |
| **④ `inbox.html`** | Ce qui est arrivé, ce qui a été produit, le triage | « Qu'est-ce qui est entré ? Qu'est-ce que je route ou j'imprime ? » | `/api/v1/inbox` (`00_INBOX`) + `/api/v1/latest` (`TEAM_Inbox`) |
| **⑤ `systeme.html`** | Agents, modèles, coûts, mémoire : la santé du harnais | « Qui travaille ? Sur quel modèle ? À quel coût ? » | `team.db`, `task_list`, `/api/v1/cost`, `models-routing.json`, `/api/v1/m1` |
| **⑥ `actions.html`** | L'atelier : les ~65 opérations déclarées, hors parcours quotidien | « Est-ce que Dobby sait faire X ? Comment je le lance ? » | `docs/system/actions-catalogue.json` (Forge §4.2) |

### 3.3 Ce que devient chaque fichier actuel (migration sans casser un lien)

| Aujourd'hui | Devient | Traitement |
|---|---|---|
| `hub.html` (949 l.) | `harnais.html` | Réécriture ; `hub.html` = redirection 302 (liens `dashboardctl.sh`, bookmarks) |
| `kanban.html` (162 l.) | `travaux.html` | Renommé ; `kanban.html` conservé en redirection |
| `modeles.html` (750 l.) | `systeme.html#modeles` | Fusionné en onglet ; `modeles.html` → ancre |
| `organigramme.html` (525 l.) | `systeme.html#agents` | Roster dynamique (`/api/v1/team`) ; la page statique reste liée depuis « Outils » |
| `dobby-live.html` | inchangé | Reste une page outil (voix temps réel), liée depuis le rail |
| `decouvertes.html`, `place.html` | inchangés | Hors périmètre (TRAVELS) |
| `todo-jch.html` | **absorbé** par `ma-file.html` | Même objet (les tâches de JC) avec deux moteurs (`todo-jch.json` vs `TTD.md`) — à trancher, cf. §8.4 |
| `routage.html`, `memoire.html`, `equipe.html`, `actions.html` (proposés par Forge) | `systeme.html#*` + `actions.html` | 6 fichiers deviennent 2 pages |

**Pourquoi ce regroupement** : la nav de Forge (9 entrées) demande à JC de choisir entre « routage », « modèles » et « coûts » avant même de savoir ce qu'il cherche. Un opérateur ne cherche pas *une rubrique*, il cherche *une réponse*. Les 4 onglets de `systeme.html` répondent aux 4 seules questions de santé : qui, avec quoi, combien, et qu'est-ce qui est mémorisé.

---

### 3.4 Les 4 natures du harnais, vues depuis l'écran

`docs/system/harnais-pka.md:20-27` définit 4 natures. Voici **où chacune devient visible** — et la règle qui compte : *aucune nature ne doit être un concept, toutes doivent être une zone ou un objet d'écran*.

| Nature | Ce qu'elle apporte | Où elle devient visible (ergonomique) | Ce que JC perçoit |
|---|---|---|---|
| **Ergonomique** | l'interface elle-même | Le cockpit entier, le tiroir, la palette ⌘K, les 4 états du bouton | « Je sais où j'en suis et j'agis en 2 clics » |
| **Fonctionnel** (outils, rôles, routage) | 31 spécialistes, MCP, skills, modèles | **Zone C** (les 5 commandes), **`actions.html`** (les ~65 opérations), **`systeme.html#modeles`** (routage + M1), et le sélecteur de modèle dans le formulaire d'action | « Ce que Dobby sait faire est listé, pas deviné » |
| **Organisationnel** (mémoire, agents, workflows) | `MEMORY.md`, `team.db`, sous-agents, tâches durables, automations | **Zone F** (agents + coûts), **zone H** (activité), **`systeme.html#agents`** et `#memoire`, **`ma-file.html`** | « Qui travaille, sur quoi, depuis quand — et qu'est-ce qui est mémorisé » |
| **Structurel** (structure avant requête) | bootstrap, `AGENTS.md`, decision-gate, checklist, périmètre | Le **périmètre affiché dans la palette** (« Projet : ARTEON »), la **carte d'approbation** (F4), les **badges** `P1`/`bloqué`/`en-attente-jch`, et le rappel « lecture seule » | « Le système me dit ce qu'il exige avant que je demande » |

**Conséquence de conception** : le structurel est la nature la plus **invisible** — c'est aussi celle qui protège le plus. Deux objets d'écran la rendent tangible sans jargon : (1) le **périmètre en clair** dans la barre de saisie (« Projet : ARTEON · dossier monté : `03_PROJECTS/02_ARTEON` », pattern Cowork relevé par Iris §1), (2) la **carte d'approbation** quand le `decision-gate` déclenche.

---

## 4. Flux d'usage type de JC — 7 scénarios

Chaque scénario est écrit comme un **test de recette** : nombre d'écrans, nombre de clics, temps cible. Ce sont les gestes qui font 95 % de l'usage réel.

### F1 — « Le tour du matin » (2 min) ⭐ scénario de référence

| # | Action de JC | Écran | Clics |
|---|--------------|-------|-------|
| 1 | Ouvre `harnais.html` | Cockpit | 0 |
| 2 | Lit le bandeau **Priorité du jour** (max 3 cartes) | zone A | 0 |
| 3 | Lit le **radar** : 1 critique (IOT P0, 15/12), 2 attentions | zone B | 0 |
| 4 | Clique la carte critique → tiroir : ligne TTD + extrait du thread projet | tiroir `livre.html` | 1 |
| 5 | Ferme (Échap) → clique « Séance atelier » **ou** « Reporter » | tiroir | 1 |
| 6 | Vérifie l'état système : M1 en ligne, 0 opération en échec | zone H | 0 |
| **Total** | **savoir où j'en suis et agir une fois** | **1 écran, 1 tiroir** | **2 clics** |

*Critère* : l'étape 4 doit montrer le contenu utile **sans quitter le cockpit** (tiroir, pas navigation).

### F2 — « Trier l'inbox » (5 min, 2×/semaine)
1. `inbox.html` → entrants de `00_INBOX` triés par âge, avec **aperçu du premier paragraphe** — l'API actuelle ne renvoie que le nom du fichier (`directory_items`, `dashboard_server.py:630`), donc l'aperçu est une **exigence de contrat**, pas un détail.
2. Bouton principal **« Router »** → aperçu inline : « 4 fichiers · 3 → ARTEON, 1 → IOT ».
3. Second clic = confirmation dans le bouton → opération lancée → ligne d'activité.
4. Les 4 fichiers sortent de la liste **avec animation de sortie** (sinon JC doute que ça a marché).
5. Fichier sans projet reconnu → reste, badge `À classer`, menu « rattacher à… » (liste des 7 projets de `TTD.md`, pas de champ libre).

### F3 — « Piloter un projet » (10 min, quand une question se pose)
1. `ma-file.html` (vue par défaut) → filtrer par projet via une **seule rangée de pastilles** (7 projets dans `TTD.md`).
2. Carte → détail : description complète, propriétaire, échéance, **dernier livrable lié** (`TEAM_Inbox/…`), lien vers le thread projet.
3. Actions sur la carte : « Marquer fait », « Inclure au prochain /save », « Confier à un agent ».
4. Le filtre est **mémorisé** (localStorage) : on ne re-filtre pas à chaque visite.

### F4 — « Prendre une décision » — le geste à plus forte valeur, aujourd'hui sans écran
Les décisions en attente vivent dans `04_PILOTAGE_STRATEGIQUE/decisions-actives.md` : un tableau *Date / Sujet / Contexte / Options A-B-C-D / Décision ⏳*. **Aucune route, aucune page ne les expose.** C'est l'angle mort le plus coûteux.
1. Cockpit · zone C « Décisions en attente » → une ligne par décision : sujet, projet, options en un mot, recommandation de Dobby.
2. Clic → **carte d'approbation** (pattern Iris §5) : contexte 3 lignes max, options, `Recommandé par Dobby`, boutons `A / B / C / D` + `Reporter`.
3. Le clic écrit la décision (`✅ Résolu + date`) dans `decisions-actives.md`, crée l'opération, la carte sort du radar.
4. Si JC ne tranche pas, la carte **vieillit** visiblement (`depuis 9 j`) et remonte. Aucune expiration silencieuse.

### F5 — « Lancer et vérifier » (le geste fonctionnel)
1. Depuis n'importe où : `⌘K` → palette.
2. Tape `transcript` → 3 résultats **typés** : Action (`Transcrire une vidéo`), Fichier (`2026-11-24_transcript-…`), Projet.
3. Choisit l'action → formulaire **inline de 2 champs** (URL, modèle) dans la palette — jamais une page.
4. Entrée → opération créée, palette fermée, ligne d'activité « Transcrire · en cours · 0:12 ».
5. JC peut fermer l'onglet : l'opération **survit** (serveur). À son retour, le cockpit affiche le résultat et le lien vers le fichier produit.

### F6 — « La clôture du soir : sauvegarder »
1. Bouton **Sauvegarder** toujours visible (dernière entrée du rail, près de l'état M1).
2. Clic → « Ouvrir le rituel de clôture ? » → confirme → Terminal s'ouvre (`session.save` = mode `terminal`, Forge §4.1 : `pka_save.py --interactive` attend des réponses).
3. Le Hub **ne prétend pas** avoir sauvegardé : « Rituel ouvert dans Terminal — le Hub ne sait pas s'il a été mené à terme ». Au `/save` suivant, `#memoire` affiche `dernier /save : date + auteur`.

### F7 — « Ça a échoué » (le flux d'erreur, trop souvent oublié)
1. L'opération passe en `⚠` dans le rail, avec le **code** et non « une erreur est survenue ».
2. La ligne propose : `Voir la sortie` (log brut, dans le tiroir), `Relancer`, `Copier pour Dobby` (formate le contexte prêt à coller dans une session).
3. Aucune action destructive n'est jamais relancée automatiquement.

---

## 5. Grille de mise en page

### 5.1 Le squelette : 3 rails, 8 zones

Le cockpit repose sur **trois rails** et non deux : le rail gauche (navigation, 220 px, hérité de `hub.html:53`), le **centre fluide** (contenu, min 640 px) et un **rail droit persistant de 340 px** (radar + activité + état). Le rail droit est la correction structurelle n°1 : aujourd'hui le radar défile (`hub.html:97`).

```
┌──────────────┬──────────────────────────────────────────┬─────────────────────┐
│ RAIL GAUCHE  │ ZONE A · PRIORITÉ DU JOUR (max 3)        │  RADAR D'ATTENTE    │
│ 220 px       │ ┌──────────┐┌──────────┐┌──────────┐      │  ── critique ──     │
│              │ │ ① P0 IOT ││ ② Décision││ ③ Bloqué │      │ ● IOT · 19 j · 15/12│
│ PKA·  DOBBY  │ │ 15/12    ││ VETALYX  ││ ARTEON   │      │ ● Décision · 9 j    │
│ ─────────    │ └──────────┘└──────────┘└──────────┘      │  ── attention ──    │
│ ▸ Cockpit    │                                            │ ● 4 fichiers à router│
│ ▸ Ma file 28 │ ZONE B · SNAPSHOT (5 tuiles, 1 ligne)      │ ○ M1 · hors ligne    │
│ ▸ Travaux    │ ┌─────┬─────┬─────┬─────┬─────┐            │                     │
│ ▸ Inbox   12 │ │ 28  │  9  │  3  │ $4.12│ 7   │            │  ── calme ──        │
│ ▸ Système    │ │ JC  │proj.│bloqu│30 j │Tâches│           │  (rien)             │
│ ▸ Actions    │ └─────┴─────┴─────┴─────┴─────┘            │                     │
│ ─────────    │                                            │  ── ACTIVITÉ ──     │
│ Découvertes  │ ZONE C · COCKPIT COMMANDES (5 boutons)     │ ✓ Router · 2 s · 4  │
│ Dobby Live   │ [ Router l'inbox ][ Transcrire ][ Imprimer ]│ ◔ Transcrire · 1:12 │
│ Organigramme │ [ Rechercher ⌘K ][ Sauvegarder la session ] │ ⚠ Imprimer · code 3 │
│ ─────────    │                                            │                     │
│ ● M1 en ligne│ ZONE D · TRAVAUX (kanban 3 colonnes)       │  ── ÉTAT ──         │
│ Sauvegarder  │ ┌─JC─┐ ┌─En cours─┐ ┌─Bloqué─┐  Terminé 41│ ✓ Modèles 7 · 2 ok │
└──────────────┴──────────────────────────────────────────┴─────────────────────┘
                 ZONE E · INBOX 5 derniers   |  ZONE F · AGENTS + COÛTS (2 col.)
```

### 5.2 Les 8 zones — contenu, source, comportement

| Zone | Nom | Contenu exact | Source (route réelle ou à créer) | Comportement |
|------|-----|---------------|----------------------------------|--------------|
| **A** | **Priorité du jour** | 3 cartes max : `échéance P0`, `décision en attente la plus ancienne`, `tâche bloquée la plus ancienne`. 4ᵉ ligne = « +N autres dans Ma file » | `priorites-actives.md` + `decisions-actives.md` + `/api/v1/kanban/cards` (⚠ **2 parsers à écrire**, cf. §8) | Hauteur fixe. Si vide : « Rien ne bloque. » (une seule ligne, pas d'illustration) |
| **B** | **Snapshot** | 5 tuiles : tâches en attente de JC · projets actifs · tâches bloquées · coût 30 j · tâches en cours. Chiffre en mono 24 px, libellé 10 px uppercase | `/api/v1/status` (agrégat : `health` + `kanban/summary` + `cost`) | 1 seule requête réseau ; revalidation 60 s ; tuile cliquable → page correspondante |
| **C** | **Cockpit commandes** | Les 5 boutons self-service, 2 lignes : 3 primaires + 2 secondaires (dont Recherche) | `POST /api/v1/actions/{id}` + `GET /api/v1/search` (Forge §4.3) | Chaque bouton a 4 états : repos / aperçu (`dry_run`) / confirmation 5 s / résultat |
| **D** | **Travaux** | Kanban **3 colonnes utiles** : `Ma file (JC)` · `En cours` · `Bloqué`. `Terminé` = compteur repliable à droite des colonnes (structurellement vide, cf. §1 fait 5) | `/api/v1/kanban/cards` | 5 cartes max par colonne + « voir tout » ; colonnes vides affichent un texte de calme, pas un cadre vide |
| **E** | **Inbox** | 5 derniers entrants + 3 derniers livrables `TEAM_Inbox`, avec âge | `/api/v1/inbox`, `/api/v1/latest` | Rows de 40 px, clic = tiroir d'aperçu, bouton « Router » global |
| **F** | **Agents + coûts** | 2 colonnes : *Agents* = roster actif avec tâche courante + âge ; *Coûts* = 24 h / 7 j / 30 j + top 3 modèles | `team.db` (roster), `task_list`, `/api/v1/cost` (⚠ `by_model` à ajouter, Forge §3 ligne 13) | Pas de graphe : 3 nombres + 3 barres horizontales suffisent |
| **G** | **Radar d'attention** | 3 groupes : `critique` / `attention` / `calme`. Chaque ligne : sévérité (point coloré) · libellé · âge · lien objet | agrégats A + B + inbox + M1 | Sticky. Max 7 lignes ; au-delà, « +N » vers Ma file |
| **H** | **Activité + État** | Opérations en cours/terminées (10 dernières) + 1 ligne d'état : M1, modèles, dernier `/save` | `/api/v1/activity` (nouveau, adossé à `/api/automation` + jobs) + `/api/v1/m1` | Sticky sous le radar ; les opérations < 24 h seulement, puis purge visuelle |

### 5.3 La grille technique

| Paramètre | Valeur | Justification |
|---|---|---|
| Grille | 12 colonnes, gouttière **24 px**, marge externe 32 px | Le Hub actuel utilise 48 px (`hub.html:97`) : trop pour un écran 1440 en 3 rails. **Réduction à 32 px** pour gagner 32 px de contenu utile |
| Largeurs | rail gauche **220 px** (fixe) · centre `minmax(640px, 1fr)` · rail droit **340 px** (fixe) | Sous 1220 px, le rail droit passe **sous** le centre (voir §5.4) |
| Hauteur de ligne de liste | **40 px** desktop, **44 px** si `pointer: coarse` (iPad) | Le Hub est à ~32 px (`hub.html:227-232`). 40 px = lisibilité + densité ; 44 px = cible tactile |
| Hauteur d'un bouton primaire | **36 px** desktop / 44 px tactile, padding 0 16 px | `hub.html:132-137` est à ~33 px |
| Échelle d'espacement | **4 / 8 / 12 / 16 / 24 / 32 / 48** — pas d'autre valeur | Remplace les valeurs ad hoc 6, 10, 14, 20, 22, 28 du CSS actuel |
| Rayons | **4 px** (chips, pastilles) · **8 px** (cartes, panneaux) · **999 px** (badges de statut) | Déjà en place (`hub.html:290-294`) ; on interdit le 6 px (`hub.html:112`), qui n'appartient à aucune famille |
| Colonnes de texte | 72 caractères max dans les zones A/E, pleine largeur dans les tableaux | Au-delà, la lecture d'un contexte de décision devient pénible |
| Densité | compacte par défaut, **confortable** commutable (⌥D), persisté | JC est seul : un seul réglage, mais il existe |

### 5.4 Trois formats, trois comportements

| Format | Cible | Règle |
|---|---|---|
| **≥ 1220 px** (MacBook / studio) | Le cas de référence | 3 rails, cockpit intégral, 8 zones visibles sans scroll |
| **720–1220 px** (iPad paysage, fenêtre réduite) | Le format de consultation mobile de JC via Tailscale (`docs/system/acces-mobile-dashboard-tailscale.md`) | 2 rails : nav **en icônes 56 px** + centre. Radar et Activité passent **en tête** du centre (empilés, pas cachés) |
| **< 720 px** (iPhone) | Lecture seule (`dashboard_server.py:1710-1712` : POST refusé hors loopback) | 1 colonne. **Aucun bouton d'action affiché** plutôt que des boutons désactivés : on affiche le snapshot + le radar + Ma file, et un bandeau « Actions disponibles sur la machine locale » |

**Règle sur le mode lecture seule** : un bouton qui ne peut pas agir ne s'affiche pas sur mobile. S'il est affiché ailleurs (iPad en `read`), il est **désactivé avec une infobulle** qui dit *pourquoi* (« cette action exige la machine locale ») — jamais un clic mort sans explication.

---

## 6. Design system — réutiliser `pka-theme.css`, ne pas le réinventer

**Principe** : la marque est déjà là. Fond `#1a1816`, cartes `#24211e`, ocre `#b8824a`, Space Grotesk + IBM Plex Mono + Lora (italique). **On ne change pas la palette. On la range.**

### 6.1 Ce qui ne bouge pas (contrat de marque)

| Élément | Valeur | Origine |
|---|---|---|
| Palette sombre | `--fond-global #1a1816`, `--carte-bg #24211e`, `--carte-hover #2d2926`, `--bordure #3a3530` | `pka-theme.css:14-23` |
| Texte | `--texte-clair #e8e4de`, `--texte-gris #9ca3af`, `--texte-mute #6b7280` | `pka-theme.css:25-27` |
| Accent | `--ocre #b8824a`, `--ocre-glow rgba(184,130,74,.15)` | `pka-theme.css:29-30` |
| Sémantique | `--rouge-alert #d9534f`, `--vert-ok #4ade80`, `--bleu-info #60a5fa` (+`-glow`) | `pka-theme.css:32-36` |
| Typo | Space Grotesk (titres/UI) · IBM Plex Mono (chiffres, chemins, kicks) · Lora italique (sous-titre de marque) | `hub.html:8-9` |
| Signature visuelle | carte à **bordure gauche 3 px** qui devient ocre au survol ; kicker mono 10 px uppercase letterspaced | `hub.html:318-330`, `hub.html:118-121` |

### 6.2 Ce qu'on ajoute (7 tokens, pas plus)

| Token | Valeur | Usage |
|---|---|---|
| `--elev-1` | `0 1px 0 rgba(255,255,255,.02) inset` | Séparation douce des cartes sur fond sombre (le noir sur noir manque de relief) |
| `--focus` | `0 0 0 2px var(--fond-global), 0 0 0 4px var(--ocre)` | Anneau de focus **visible** — remplace les `outline: none` de `hub.html:262,269` |
| `--sev-critique` / `--sev-attention` / `--sev-calme` | `var(--rouge-alert)` / `var(--ocre)` / `var(--vert-ok)` | 1 couleur = 1 sévérité, **jamais** décorative |
| `--mono-num` | `font-variant-numeric: tabular-nums` | Aligne les chiffres du snapshot (sinon les colonnes « dansent ») |
| `--dur-rapide` / `--dur-normal` | `120ms` / `220ms` | Micro-transitions ; `prefers-reduced-motion` → `0ms` |
| `--rail-droit` | `340px` | Largeur du rail persistant |
| `--police-ui` | `'Space Grotesk', system-ui, sans-serif` | Tolère l'absence de la webfont (cas `todo-jch.html`, §1 fait 11) |

### 6.3 Typographie — 5 rôles, 5 tailles

| Rôle | Taille / graisse / famille | Usage |
|---|---|---|
| **Kicker** | 10 px · 600 · mono · uppercase · `letter-spacing .14em` · `--texte-gris` | Titre de zone (« TRAVAUX », « RADAR ») |
| **Chiffre** | 24-28 px · 700 · mono · tabulaire | Snapshot, compteurs |
| **Titre de carte** | 15 px · 600 · Space Grotesk | Nom de tâche, nom de décision |
| **Corps** | 13 px · 400 · Space Grotesk · interligne 1.55 | Contexte, description |
| **Méta** | 11 px · 500 · mono · `--texte-mute` **remplacé** (cf. §6.4) | Âge, propriétaire, échéance, chemin |

Interdit : toute taille hors de cette liste. Le Hub actuel en utilise 16 (9, 10, 11, 12, 13, 14, 15, 16, 18, 20, 24, 28… `hub.html` passim).

### 6.4 Corrections de contraste (mesurées, pas estimées)

| Usage actuel | Mesure | Correction proposée | Nouvelle mesure |
|---|---|---|---|
| `.sidebar-section` 9 px en `--texte-mute` (`hub.html:71-75`) | **3.31:1** ❌ | Passer en `--texte-gris` **et** 10 px | **6.31:1** ✅ |
| `.header-date`, méta 10-11 px en `--texte-mute` (`hub.html:46,460`) | **3.66:1** ❌ | Nouvelle teinte `--texte-meta: #8f8a7e` | **4.66:1** sur carte · 5.15:1 sur fond ✅ |
| `.stat-pill.alert` texte en `--rouge-alert` (`hub.html:173`) | **4.04:1** ❌ | Texte `--texte-clair` + bord/fond `--rouge-alert` (l'alerte reste rouge, le **texte** devient lisible) | **12.65:1** ✅ |
| `.launch-btn` blanc sur ocre (`hub.html:395-411`) | **3.32:1** ❌ | Texte `--fond-global` sur ocre | **5.34:1** ✅ |
| Focus clavier (absent) | — | `--focus` (anneau ocre) | visible partout |

**Pourquoi c'est un sujet de design et pas de la cosmétique** : JC consulte l'état du système debout, sur un iPad, parfois en extérieur. Sous 4.5:1, une ligne de méta devient une tache grise — et c'est précisément la ligne qui dit *« depuis 19 jours »*.

### 6.5 Les 9 composants du harnais (et la classe existante à réutiliser)

| Composant | Rôle | Base existante à réutiliser | Ce qu'on change |
|---|---|---|---|
| `kpi-tile` | Chiffre + libellé du snapshot | `.k-card` / `.k-val` / `.k-label` (`hub.html:243-253`) | Bords : 4 px de rayon, alignement tabulaire, tuile cliquable |
| `signal-row` | Une ligne du radar | `.radar-item` + `.radar-label` + `.radar-value` (`hub.html:186-198`) | Ajout du point de sévérité, de l'âge et du chevron ; la bordure gauche devient **sémantique** (3 px) |
| `action-button` | Les 5 commandes | `.quick-action-btn` / `.launch-btn` (`hub.html:132-137,395-411`) | 4 états (repos/aperçu/confirmation/résultat), texte `--fond-global` sur ocre |
| `task-card` | Une carte kanban | `.card` + `.card-tag` (`hub.html:318-330`) | Ajout : pastille projet, propriétaire, échéance, états `bloqué`/`en-attente-jch` |
| `status-badge` | `P1` · `bloqué` · `en-attente-jch` | `.type-badge.api/.local` (`hub.html:377-394`) | Mêmes formes, mêmes couleurs sémantiques (bleu/vert) + ocre pour JC |
| `inbox-row` | Un entrant | `.jch-task-item` (`hub.html:227-239`) | Hauteur 40 px, aperçu 1 ligne, actions au survol |
| `job-chip` | Une opération | **rien** (à créer) | Point de statut · libellé · âge · lien résultat |
| `drawer` | Le tiroir livrable | **rien** (à créer) | 560 px à droite, overlay 40 % noir, fermeture Échap, `aria-modal` |
| `empty-state` | Le calme | **rien** (à créer) | Une phrase, pas d'illustration : « Rien ne bloque. » |

**Règle de composition** : un composant, un fichier CSS, un usage. Neuf composants = un `assets/pka-harnais.css` de ~400 lignes, qui **importe** `pka-theme.css` (pas de copie de tokens).

---

## 7. Actions self-service en un clic

### 7.1 Les 5 actions canoniques (contrat UX ↔ serveur)

| Bouton (UI) | Id catalogue (Forge) | Ce que JC voit après le clic | Mode réel | Durée perçue | Garde-fou UX |
|---|---|---|---|---|---|
| **Router l'inbox** | `inbox.route` | Aperçu inline des déplacements, puis résultat compté | `subprocess` | < 5 s | `dry_run` par défaut, confirmation inline |
| **Transcrire** | `inbox.transcript` | Champ URL + choix du modèle Whisper, puis opération en cours | `subprocess` | 30 s → 10 min | Progression par étapes (`téléchargement` → `whisper` → `écriture`) |
| **Imprimer** | `doc.print` | Choix du fichier (recherche), aperçu PDF, puis « envoyé à l'ET-8550 » | `subprocess` | 10-60 s | Aperçu du chemin **avant** impression — jamais d'impression surprise |
| **Rechercher** | `GET /api/v1/search` | Palette ⌘K : 3 portées typées | `inline` | < 3 s | Rien à confirmer, lecture seule |
| **Sauvegarder** | `session.save` | « Rituel ouvert dans Terminal » (le Hub ne prétend rien de plus) | `terminal` | immédiat | Dire explicitement que le résultat est **hors du Hub** |

**Détail important pour `Sauvegarder`** : c'est le seul bouton dont la conséquence (mémoire, `TTD.md`, snapshot) est **invisible** depuis l'interface. Sa formulation est donc une responsabilité produit : « Ouvrir le rituel de clôture » (et non « Sauvegarder »), avec la mention du Terminal. Un bouton qui laisse croire que la mémoire est écrite est un piège.

### 7.2 Les 4 actions satellites (dans le rail, sur les lignes, dans le tiroir)

| Contexte | Action | Où |
|---|---|---|
| Ligne de tâche | `Marquer fait` · `Reporter` · `Confier à un agent` | `task-card` (survol) |
| Ligne d'inbox | `Aperçu` · `Router ce fichier` · `Imprimer` | `inbox-row` (survol) |
| Tiroir livrable | `Imprimer` · `Ouvrir dans Finder` · `Rattacher au projet` | `drawer` (barre basse) |
| Partout | `Rechercher` (⌘K) · `Sauvegarder` (⌘⇧S) | Rail + raccourci |

### 7.3 Anatomie du bouton d'action (4 états, jamais plus)

```
REPOS            ▶ Router l'inbox                       (fond carte, bordure)
APERÇU           ⚠ 4 fichiers seraient déplacés          (fond ocre-glow, texte clair)
   └── [ Confirmer ]  [ Annuler ]     ← inline, 20 px sous le bouton, pas une modale
CONFIRMATION     ⟳ Router…                              (bouton désactivé, spinner 12 px)
RÉSULTAT         ✓ 4 déplacés · voir                    (vert, cliquable → tiroir)
ÉCHEC            ⚠ Échec (code 3) · voir                (rouge, cliquable → log)
```

**Règle de sûreté** : la confirmation inline expire après **5 s** sans clic et revient à l'aperçu. Pour `inbox.route` et `doc.print` (`danger: medium`, Forge §6.2), le `dry_run` reste la valeur par défaut — un seul clic donne **l'aperçu**, jamais l'écriture. Deux clics pour une action destructive, un seul pour une action réversible : c'est le seul arbitrage acceptable entre « un clic » et la sûreté.

### 7.4 Raccourcis clavier (le harnais au clavier, pas seulement à la souris)

| Raccourci | Action | Portée |
|---|---|---|
| `⌘K` | Palette de recherche universelle | Toutes pages |
| `⌘⇧S` | Ouvrir le rituel de clôture | Toutes pages |
| `⌘⇧R` | Router l'inbox (aperçu) | Toutes pages |
| `G` puis `C` / `F` / `T` / `I` / `S` / `A` | Aller à Cockpit / ma File / Travaux / Inbox / Système / Actions | Toutes pages |
| `Échap` | Fermer tiroir / palette / aperçu | Contexte |
| `⌥D` | Basculer densité compacte/confortable | Persisté |

Chaque raccourci est **affiché** dans la palette (colonne de droite) : on n'apprend pas un lexique caché.

### 7.5 La recherche universelle (⌘K) — 4 portées, une seule entrée

| Portée | Source | Rendu |
|---|---|---|
| **Actions** | `actions-catalogue.json` | `▸ Transcrire une vidéo` + description 1 ligne + accès direct au formulaire |
| **Fichiers** | `file_index` SQLite (`/api/v1/files/search`) | nom + projet + chemin mono + `Ouvrir` / `Imprimer` |
| **Tâches** | `TTD.md` | libellé + projet + propriétaire + statut |
| **Projets** | `projects` | nom + statut + lien thread |

Résultat : **max 5 par portée**, groupés par portée, navigation `↑ ↓ ⏎`. Si zéro résultat : « Rien trouvé. Chercher sur le web ? » (une action, pas un message d'excuse).

---

## 8. Ce que l'UX exige du serveur (contrats manquants, côté design)

Je ne spécifie pas les routes (c'est le §3 de Forge), mais chaque zone ci-dessus dépend d'une donnée qui **n'existe pas encore** dans l'API. Voici la liste, avec la priorité d'affichage.

| # | Donnée manquante | Zone qui en dépend | Aujourd'hui | Contrat minimum attendu |
|---|---|---|---|---|
| 1 | **Décisions en attente** | A, C, G | fichier `04_PILOTAGE_STRATEGIQUE/decisions-actives.md`, tableau markdown, aucune route | `{id, projet, sujet, date, age_jours, options:[{code,label}], recommandation}` |
| 2 | **Priorités actives** | A, G | `priorites-actives.md` (🔴 P0 / 🟠 / 🟡), aucune route | `{projet, niveau, deadline, resume}` |
| 3 | **Agents & tâches durables** | F, H | `team.db.members` (compte actif seulement, `dashboard_server.py:624-628`) + `task_list` du runtime, non exposé en HTTP | `{agent, role, task, statut, age, dernier_evenement}` |
| 4 | **Journal d'activité unifié** | H | `/api/automation` (log launchd) + rien pour les jobs | flux unique `{ts, type, libellé, statut, duree, lien}` |
| 5 | **Aperçu des fichiers inbox** | E, F2 | `directory_items` ne renvoie que `name`/`mtime` (`dashboard_server.py:630`) | + `extrait` (200 car.) + `projet_probable` |
| 6 | **Coûts par modèle** | F | `cost_snapshot()` agrège globalement (`dashboard_server.py:739`) | + `by_model[]`, `by_script[]` (colonnes déjà présentes dans `llm_calls`, Forge §3 l. 13) |
| 7 | **Liste projets canonique** | toutes | 3 listes divergentes (§1 fait 4) | une seule source ; `03_PROJECTS/*/INDEX.md` + `etat-projets.md` |

**Ordre de mise en œuvre côté design** (ce qui débloque le plus d'écran par unité d'effort) : **1 → 3 → 2 → 4**, puis 5, 6, 7. Les deux premiers suffisent à remplir le bandeau du cockpit et la zone agents : c'est **80 % de la valeur perçue** pour deux parsers markdown (le modèle `pka_kanban_source.py` existe déjà et se copie).

### 8.1 Un doublon à trancher : `todo-jch.json` vs `TTD.md`
Il existe **deux** sources de tâches pour JC : `JCH_Inbox/todo-jch.json` (généré en HTML par `scripts/generate_todo.py`, avec `urgency`, `deps`, `role`, `who`, `status`) et `JCH_Inbox/03_PROJECTS/TTD.md` (les 53 lignes consolidées au `/save`). Les deux prétendent dire « ce que JC doit faire ».
- **Recommandation** : `TTD.md` devient la **source unique** (décision JC du 26/11 sur le kanban), et `todo-jch.json` devient un **enrichissement optionnel** (les champs `urgency` et `deps` que TTD n'a pas) fusionné à l'affichage — pas un second écran. Sinon JC aura deux listes qui se contredisent, ce qui est pire que zéro.

---

## 9. Critères d'acceptation UX (test de recette de JC, 12 points)

À passer sur la machine de JC, écran 1440 px, puis sur iPad. Chaque point est binaire.

| # | Test | Critère |
|---|---|---|
| 1 | Ouvrir `harnais.html` à froid | Le bandeau Priorité + le radar sont visibles **sans scroller** |
| 2 | Lire le cockpit | Je peux répondre à « qu'est-ce qui m'attend ? » en **< 5 s**, chrono en main |
| 3 | Compter les clics | Le tour du matin (F1) tient en **≤ 2 clics** |
| 4 | Bandeau | Jamais **plus de 3** cartes ; s'il y en a plus, la 4ᵉ ligne est un compteur |
| 5 | Radar | Chaque ligne mène à **l'objet** qui la justifie (pas à une page de rubrique) |
| 6 | Bouton `Router` | 1 clic = aperçu ; 2 clics = exécution ; **aucune modale** n'est apparue |
| 7 | Action lancée | Elle apparaît dans le rail Activité en **< 1 s**, avec son âge qui avance |
| 8 | Échec | Le message porte un **code** et propose `Voir la sortie` — jamais « une erreur est survenue » |
| 9 | Recherche | `⌘K` + 3 lettres donne un résultat **utile** (action, fichier ou tâche) en < 1 s |
| 10 | Clavier seul | Tout le cockpit est atteignable et **le focus est visible** à chaque étape |
| 11 | iPad (lecture seule) | Aucun clic mort : chaque bouton inactif **dit pourquoi** |
| 12 | Contraste | Aucun texte d'interface sous **4.5:1** (vérifié au contrôleur, pas à l'œil) |

**Test de régression visuelle** : capture des 6 pages en 1440 / 1024 / 390 px à chaque PR touchant `assets/`. Sans cela, les contrastes et les hauteurs de ligne se dégraderont en trois semaines — c'est exactement ce qui s'est passé entre la V1 du Hub et aujourd'hui (§1 faits 1, 9, 10).

---

## 10. Risques et arbitrages que je ne tranche pas seule

| Risque | Pourquoi ça compte | Mitigation proposée |
|---|---|---|
| **Le cockpit devient un mur de tuiles** | La tentation, avec 8 zones, est d'en ajouter une 9ᵉ (« KPI de la semaine », « météo des agents »). Le cockpit mourra d'abord par addition | Règle : **8 zones, chiffre figé**. Toute zone nouvelle remplace une zone existante, elle ne s'ajoute pas |
| **Les 3 cartes de priorité sont mal choisies** | Si l'algorithme de sélection (P0 > décision la plus ancienne > blocage le plus ancien) rate, JC perd confiance **en une semaine** et retourne au terminal | Rendre l'algorithme **lisible** : chaque carte affiche *pourquoi* elle est là (`P0 · échéance 15/12`, `décision · 9 j`). Et permettre de la remplacer manuellement (`Épingler`) |
| **Décisions : écrire dans un fichier markdown depuis le web** | `decisions-actives.md` est un fichier de State lu par Dobby ; une écriture UI mal formée corrompt la source de vérité | Écriture **append-only** via une action serveur dédiée (`decision.resolve`), jamais un `PUT` de fichier ; diff affiché avant validation |
| **Mobile en lecture seule = frustration** | JC consultera sur iPad et voudra router un fichier | Assumer : lecture seule en v1, et l'afficher. Ne pas laisser croire à une parité |
| **Deux moteurs de tâches** (§8.4) | Deux listes qui divergent détruisent la confiance dans le cockpit | Trancher avant la phase 4 (IHM) de Forge, pas après |
| **`dry_run` par défaut = impression de lenteur** | Deux clics pour un seul geste peut irriter sur `inbox.route` | Mesurer : si JC exécute > 90 % des aperçus, proposer un réglage « appliquer directement » (opt-in, jamais par défaut) |
| **Coût de la refonte** | Réécrire `hub.html` (949 l.) + 5 pages neuves = ~5 j pour une seule personne | Réutiliser au maximum les classes existantes (§6.5) et livrer **le cockpit d'abord**, seul ; les 5 autres pages ensuite |

---

## Annexe A — Lexique de l'interface (14 termes, imposés)

| Terme UI | Sens | Interdits |
|---|---|---|
| **Harnais** | l'ensemble du système de pilotage | « dashboard », « cockpit », « plateforme » |
| **Cockpit** | la page d'accueil (nom d'écran, pas de concept) | « home », « accueil » |
| **Ma file** | les tâches qui attendent JC | « my tasks », « backlog perso » |
| **Travaux** | le kanban complet | « board », « pipeline » |
| **Inbox** | les fichiers entrants de `00_INBOX` | « boîte de réception », « intake » |
| **Livrable** | un fichier produit par un agent dans `TEAM_Inbox` | « output », « artifact » |
| **Opération** | une action en cours ou terminée (le « job ») | « job », « run », « task » |
| **Action** | une capacité déclarée du harnais (catalogue) | « commande », « script » |
| **Agent** | un membre de l'équipe PKA (Dobby, Forge, Iris…) | « bot », « worker » |
| **Décision** | un arbitrage qui attend JC | « approval », « validation » |
| **Rituel de clôture** | le `/save` interactif | « sauvegarde », « backup » |
| **Modèle** | un LLM routé (DeepSeek, Claude, Kimi…) | « LLM », « engine » |
| **Périmètre** | le projet/dossier sur lequel une action s'applique | « scope », « mount » |
| **État** | la santé du système (M1, modèles, dernier /save) | « status », « health » |

---

## Annexe B — Ordre de livraison recommandé (design)

| Étape | Livrable | Débloque | Effort |
|---|---|---|---|
| **1** | `assets/pka-harnais.css` (tokens + 9 composants + corrections de contraste §6.4) | Tout le reste ; corrige 4 échecs WCAG et le focus clavier | 0.5 j |
| **2** | `harnais.html` (8 zones) avec données existantes (`health`, `kanban`, `cost`, `inbox`) | Le tour du matin **sans** les 2 parsers manquants (zones A/C dégradées proprement) | 1.5 j |
| **3** | `assets/pka-api.js` (client commun : `ok`/`error`/`stale`, 1 seul point de fetch) | Les 5 pages suivantes sans duplication | 0.5 j |
| **4** | `ma-file.html` + `travaux.html` (kanban 3 colonnes + compteur « Terminé ») | La file de JC, le doublon `todo-jch` absorbé | 1 j |
| **5** | `inbox.html` + tiroir `livre.html` | F2, F5, impression, aperçu | 1 j |
| **6** | `systeme.html` (4 onglets) + `actions.html` | Nature organisationnelle et fonctionnelle visibles | 1.5 j |

**Non négociable** : l'étape 1 avant l'étape 2. Chaque page écrite avant le design system recrée le problème actuel — un CSS inline par page, des contrastes non vérifiés et deux sources de tokens.

---

*Proposition UX/IA — Vega 🦚 · 2026-11-26 · pour le harnais Dobby (couche ergonomique).*
*À confronter à : `TEAM_Inbox/2026-11-26_forge_architecture-harnais-dobby.md` (serveur/actions), `TEAM_Inbox/2026-11-26_iris_veille-harnais-dashboard.md` (patterns), `docs/system/harnais-pka.md` (les 4 natures), `docs/system/catalogue-operations.md` (les ~65 opérations).*








