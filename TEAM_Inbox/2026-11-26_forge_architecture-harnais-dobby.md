# SPEC TECHNIQUE — Architecture cible du « harnais Dobby »

**Auteur** : Forge 🦦 (Full-Stack Developer & Systems Integrator)
**Date** : 2026-11-26
**Statut** : Proposition d'architecture — à ratifier par JC
**Portée** : évolution du Hub JCH (`scripts/dashboard_server.py` + `JCH_Inbox/01_DASHBOARDS/*.html`) vers la surface de contrôle/orchestration du harnais Dobby.
**Décisions déjà actées** : (a) le kanban lit `TTD.md`, plus Plane (décision JC 2026-11-26) ; (b) `docs/system/models-routing.json` est la **source unique** du routage modèles ; (c) le Hub reste **local-first** sur `127.0.0.1:8787`.

---

## 0. Résumé exécutif

Le Hub JCH est aujourd'hui **un tableau de bord de lecture** (29 routes GET, dont 26 en lecture seule) avec **5 routes d'action** seulement, toutes codées en dur dans une chaîne de `if path == ...` de 226 lignes. Le harnais Dobby, lui, expose déjà **~65 opérations** (`docs/system/catalogue-operations.md`) dont **~10 seulement** sont branchées sur le Hub. L'écart entre le harnais (ce que Dobby sait faire) et le Hub (ce que JC peut déclencher) est le vrai sujet de cette spec.

La cible n'est pas « un plus gros dashboard ». C'est **une seule surface déclarative** où :

1. chaque capacité du harnais est **déclarée** (catalogue d'actions, source unique) avant d'être exposée ;
2. chaque action passe par **un seul endpoint** (`POST /api/v1/actions/{id}`) et un **modèle de jobs** asynchrones ;
3. chaque modèle est atteint via **un seul résolveur de routage** (3 niveaux : session / tâche / exécution) alimenté par `models-routing.json` ;
4. les 4 natures du harnais (ergonomique, fonctionnel, organisationnel, structurel) deviennent **4 zones de l'IHM** — et non 4 concepts dans un document.

Le principe directeur de la migration : **additif d'abord, destructif jamais sans alias**. Les 33 routes actuelles restent servies jusqu'à ce que leurs consommateurs soient migrés, et un **harnais de non-régression par capture de réponses** (phase 0) garantit qu'aucun refactor ne casse un contrat existant.

**Effort estimé** : 6 phases, ~3 semaines à temps partiel. Phase 0 (socle, zéro changement fonctionnel) = 1 journée et débloque tout le reste.

---

## 1. État des lieux — ce que le code dit réellement

### 1.1 Le serveur

| Fait observé | Preuve | Conséquence |
|---|---|---|
| Serveur `http.server` stdlib, `ThreadingHTTPServer`, mono-fichier 1974 lignes | `scripts/dashboard_server.py:1961-1974` | Zéro dépendance web (pas de Flask) → à conserver. Le threading rend le modèle de jobs nécessaire (pas de workers). |
| Routage = chaîne linéaire de `if path == ...` dans `do_GET` | `scripts/dashboard_server.py:1463-1688` (226 lignes) | Ajouter 50 actions dans cette chaîne est ingérable → **table de routes déclarative** obligatoire. |
| `do_POST` = 4 routes + 2 formes d'URL par accident | `scripts/dashboard_server.py:1689-1773` | `if len(parts) in (2,3) and parts[-2] == "launch"` (`1736`) accepte `/launch/x` **et** `/api/launch/x`. Idem `save` (`1758`). Double bind non documenté : `hub.html:902` utilise `/api/launch/`, `modeles.html:648` utilise `/launch/`. |
| Aucun worker, aucun job : toute action est synchrone | `launch_terminal` `603-610`, `launch_save_prompt` `613-621` | `pka-transcript` (minutes) et `pka-print` (secondes) ne peuvent pas passer en synchrone → **modèle de jobs**. |
| Les outils « self-service » existent déjà côté serveur, en dur | `run_live_tool` `1437-1454`, `realtime_tools` `1220-1291` : 6 tools | `pka_status`, `read_inbox`, `search_wiki`, `create_daily_note`, `save_team_inbox`, `prepare_model_brief`. **La logique des 5 boutons est déjà écrite** — il manque l'exposition HTTP générique. |

### 1.2 Le kanban (décision 26/11 déjà appliquée)

`scripts/pka_kanban_source.py` est **déjà branché** : `dashboard_server.py:35` l'importe, `_all_kanban_cards()` (`661-670`) l'appelle, avec un cache TTL de 60 s (`72-73`). Le parseur lit `JCH_Inbox/03_PROJECTS/TTD.md` (`pka_kanban_source.py:21`) et dérive statut + labels du texte (`_status` `54-63`, `_labels` `66-72`).

**Trois résidus Plane à nettoyer** (phase 5) :
- `ensure_plane_api_token()` `scripts/dashboard_server.py:918-929` — **jamais appelée** (vérifié : aucun appelant dans le fichier) ;
- `scripts/pka_plane_adapter.py`, `scripts/seed_wildnexus_plane.py`, `scripts/mcp_plane_server.py`, `bin/install_plane_autostart_launchd.sh` — toujours sur disque ;
- `docs/system/outils-index.md:234-241` documente encore la section « Kanban & Plane » comme active.

**Cohérence schéma** : les 4 statuts de `pka_kanban_source.py:29-32` (`Termine`, `En validation`, `En attente`, `En cours`) sont bien membres de `CANONICAL_STATUSES` (`pka_kanban_schema.py:7-15`). Pas de bug — mais `pka_kanban_source` n'utilise que 4 des 7 statuts canoniques : `A qualifier`, `Pret` et `Archive` sont **inatteignables** depuis TTD.md. À combler en phase 4 (marqueurs de case : `[~]` = en cours, `[-]` = archive).

### 1.3 Le routage modèles — trois sources divergentes

| Source | Contenu | Problème |
|---|---|---|
| `MODELS` `dashboard_server.py:75-132` | 8 clés de **lanceurs** : `deepseek, openai, anthropic, kimi, codex, kimi-code, gemini, local` → `./bin/dobby.sh --model X` + palette terminal | Ce sont des *runtimes*, pas des modèles. Les labels sont des noms commerciaux (`GPT-6.1 Sol`, `Claude Opus 5.5`). |
| `docs/system/models-routing.json` (v2.0, 2026-11-24) | 10 providers, **18 modèles**, **15 règles** `keywords → primary + fallback`, + `routing_default` + 9 `automations` | Déclaré « SOURCE UNIQUE » dans son propre champ `note`. C'est le bon objet. |
| `scripts/pka_model_router.py:66-84` | Résolveur par **comptage de mots-clés**, premier meilleur score gagne | Pas d'égalité gérée, pas de mots-clés négatifs, pas de prise en compte de la santé provider ni du coût. |

**Dette de cohérence mesurée** : sur les 8 lanceurs, **3 n'ont aucun modèle de routage associé** (`kimi` → pas d'entrée Moonshot dans `models[]` ; `codex` et `kimi-code` → OpenRouter non modélisé explicitement) et **2 providers de routage n'ont aucun lanceur** (`nvidia`, `openrouter` hors `codex`). Sur les 18 modèles routables, **13 ne sont atteignables que par le lanceur `local`** (tous les `ollama-m1`/`ollama-m5`).

→ **Recommandation** : `models-routing.json` reste la source unique ; `MODELS` devient une **projection** renommée `RUNTIMES`, enrichie d'un champ `serves: [model_id...]` qui fait le pont. `/api/models` renvoie la jointure.

### 1.4 L'IHM — 8 pages, 8 copies de la même sidebar

| Page | Lignes | Routes API consommées |
|---|---|---|
| `hub.html` | 948 | `/api/health`, `/api/kanban/summary`, `/api/cost`, `/api/file-index/filters`, `/api/file-index/search`, `/api/kanban/cards?awaiting_jch=1`, `/api/m1-status`, `/api/launch/{model}` |
| `modeles.html` | 750 | `/launch/{model}`, `/api/provider-balances` |
| `dobby-live.html` | 547 | `/api/live/config`, `/api/live/tool`, `/api/realtime/call` |
| `decouvertes.html` | 538 | `/api/decouvertes`, `/api/sleep`, `/api/spots`, `/api/circuit`, `/api/circuit.gpx`, `/api/circuit.kml` |
| `kanban.html` | 162 | `/api/kanban/cards` |
| `place.html` | 150 | `/api/place` |
| `organigramme.html` | 525 | aucune (statique) |
| `todo-jch.html` | 636 | aucune (statique) — **doublon** de `legacy/todo-jch.html`, et son CSS pointe `/01_DASHBOARDS/assets/` alors qu'il est servi depuis `01_DASHBOARDS/` → **lien cassé** |
| `1.html` | 15 | stub de redirection vers `hub.html` (remplacé) |

Constats :
- La sidebar est **recopiée à l'identique** dans chaque page (`hub.html:437-462`) → toute nouvelle page = 1 copie de plus.
- `hub.html` fait **8 fetch séquentiels** au chargement (`700-740`, `895-945`) sans cache ni parallélisme → chaque rechargement = 8 aller-retours.
- `hub.html:718` contient un **aveu dans le code** : `// Dans le futur, il faudra un endpoint spécifique /api/tasks pour ces chiffres précis.` — et `hub.html:723` réutilise `blocked` comme proxy d'« urgence ».
- `todo-jch.html` et `organigramme.html` sont statiques : ils affichent des données **figées dans le HTML**, donc périmées par construction.

### 1.5 Pathologies de performance et de sécurité observées

| # | Problème | Preuve | Impact |
|---|---|---|---|
| P1 | `provider_balance_status()` fait **5+ appels HTTP sortants synchrones** (timeout 12 s) à chaque requête, sans cache | `dashboard_server.py:1028-1219`, `json_request` `931-976` | `modeles.html` bloque potentiellement ~60 s au chargement. |
| P2 | `m1_status()` exécute `ping -c 1 -W 2` **synchrone** à chaque appel | `dashboard_server.py:825-836` | Jusqu'à 2-5 s de blocage ; appelé au chargement de `hub.html:881`. |
| P3 | `dashboard_health()` recalcule `kanban_snapshot()` + scanne 2 répertoires | `dashboard_server.py:801-822` | Or `dashboardctl.sh` **poll `/api/health` 30×** au démarrage (`bin/dashboardctl.sh:47-55`). |
| P4 | `Access-Control-Allow-Origin: *` sur **toutes** les réponses | `send_bytes` `1953`, `send_download` `1875` | Le `*` autorise explicitement la lecture de la réponse depuis n'importe quelle origine, y compris cross-origin. |
| P5 | Le token est accepté en **query string** `?token=` | `dashboard_server.py:1467-1474` | `log_message` (`1460-1461`) écrit la ligne de requête complète dans `tmp/dashboard.log`, **token inclus**. |
| P6 | `X-PKA-Dashboard: 1` utilisé comme garde CSRF | `1724`, `1737`, `1759` | Ce n'est pas un secret. La vraie garde est `is_local_request()` (`1710`) → **le mobile ne peut rien déclencher**, alors que c'est précisément le cas d'usage « 5 boutons ». |
| P7 | `log_message` écrit sur stdout sans rotation | `1460-1461`, `bin/dashboardctl.sh:12` | `tmp/dashboard.log` croît indéfiniment. |

---

## 2. Inventaire des routes API actuelles → verdict

**35 entrées de routage** : 29 GET (dont 1 fallback statique) + 4 POST, dont 2 POST existent sous **double forme d'URL** (`/launch/x` et `/api/launch/x`, `/save` et `/api/save`) — d'où le « ~36 » du brief.

Légende : **G** = garder · **G+** = garder + enrichir · **F** = fusionner · **R** = remplacer · **S** = supprimer · **A** = alias transitoire.

### 2.1 GET — lecture (29)

| # | Route actuelle | Handler | Verdict | Cible | Justification |
|---|---|---|---|---|---|
| 1 | `/` | redirect → `/hub.html` (`1488-1490`) | **R** | redirect → `/harnais.html` | La cible a un cockpit comme page d'accueil. |
| 2 | `/unlock` GET | `send_unlock_page` (`1476-1478`, `1788-1821`) | **G** | inchangé | Fonctionne, thème PKA respecté. |
| 3 | `/api/auth` | `is_authorized_request` (`1480-1482`) | **G+** | `/api/v1/auth` + `permission` | Doit renvoyer le **niveau de permission**, pas un booléen nu. |
| 4 | `/modeles` | redirect (`1492-1494`) | **A** | redirect → `/routage.html` | Renommage : le sujet est le routage, pas « les modèles ». |
| 5 | `/organigramme` | redirect (`1496-1498`) | **A** | redirect → `/equipe.html` | Renommage cohérent avec les 4 natures. |
| 6 | `/api/models` | projection `MODELS` (`1500-1511`) | **R** | `/api/v1/models` | Aucun lien avec `models-routing.json` : doit renvoyer la jointure runtimes × modèles + `serves[]` + santé. |
| 7 | `/api/health` | `dashboard_health()` (`1513-1515`) | **F** | scinder en `/api/v1/health` (liveness O(1)) + `/api/v1/status` (agrégat) | `dashboardctl.sh` poll cet endpoint 30× au boot alors qu'il recalcule le kanban (P3). |
| 8 | `/api/automation` | `automation_log()` (`1517-1519`) | **G+** | `/api/v1/automation` + `?since=` `?event=` | Base du futur flux d'activité du harnais. |
| 9 | `/api/m1-status` | `m1_status()` — ping synchrone (`1521-1523`) | **G+** | `/api/v1/m1` + cache 30 s + `stale` | Contrat identique, débloque P2. |
| 10 | `/api/kanban/summary` | `kanban_snapshot()` (`1525-1527`) | **G** | `/api/v1/kanban/summary` | Déjà sur `TTD.md` via `pka_kanban_source`. Contrat bon. |
| 11 | `/api/kanban/cards` | `kanban_cards_payload()` (`1529-1539`) | **G+** | `/api/v1/kanban/cards` + `?meta=1` | Ajouter `meta` pour absorber filtres + totaux + `updated_at` TTD. |
| 12 | `/api/kanban/filters` | `kanban_filters_payload()` (`1541-1544`) | **F** | → `/api/v1/kanban/cards?meta=1` | Un filtre est un dérivé des cartes ; 2ᵉ fetch évitable (`hub.html:796`). |
| 13 | `/api/cost` | `cost_snapshot()` (`1546-1548`) | **G+** | `/api/v1/cost` | Ajouter `by_model` et `by_script` (colonnes déjà présentes dans `llm_calls`) → alimente le routage niveau 3. |
| 14 | `/api/provider-balances` | `provider_balance_status()` (`1550-1552`) | **G+** | `/api/v1/providers` + cache 300 s | Contrat conservé, mais P1 (5+ appels réseau synchrones) doit être mise en cache. |
| 15 | `/api/projects` | `directory_items(03_PROJECTS)` (`1554-1556`) | **G** | `/api/v1/projects` | Simple et juste. |
| 16 | `/api/inbox` | `directory_items(00_INBOX)` (`1558-1560`) | **G+** | `/api/v1/inbox` + état de triage | Devient la source de la page Inbox (bouton « router »). |
| 17 | `/api/latest` | `directory_items(TEAM_Inbox, 8)` (`1562-1564`) | **G** | `/api/v1/latest` | Utile au cockpit (derniers livrables). |
| 18 | `/api/file-index/search` | `file_index_search_payload()` (`1566-1581`) | **G** | `/api/v1/files/search` | Cherche dans SQLite `file_index` (via `rebuild_file_index`) — solide. |
| 19 | `/api/file-index/filters` | `file_index_filters_payload()` (`1583-1587`) | **F** | → `/api/v1/files/search?meta=1` | Même raison que #12. |
| 20 | `/open` | `resolve_file_index_path` (`1589-1599`) | **G+** | `/api/v1/files/open` | Garde-fou `ALLOWED_FILE_INDEX_ROOTS` (`134-139`) correct ; ajouter `Content-Disposition` et refus de servir du HTML brut. |
| 21 | `/api/live/config` | `realtime_tools()` (`1601-1609`) | **G** | `/api/v1/live/config` | Dépendra du catalogue (les tools deviennent des entrées de catalogue). |
| 22 | `/api/decouvertes` | `decouvertes_places()` (`1611-1613`) | **G** | `/api/v1/travels/places` | Domaine autonome, aucun changement. |
| 23 | `/api/spots` | `spots_van()` (`1615-1617`) | **G** | `/api/v1/travels/spots` | idem. |
| 24 | `/api/circuit` | `circuit()` (`1619-1625`) | **G** | `/api/v1/travels/circuit` | idem. |
| 25 | `/api/circuit.gpx` | `circuit_gpx()` (`1627-1634`) | **G** | `/api/v1/travels/circuit.gpx` | Export téléchargeable, à conserver tel quel. |
| 26 | `/api/circuit.kml` | `circuit_kml()` (`1636-1643`) | **G** | `/api/v1/travels/circuit.kml` | idem. |
| 27 | `/api/sleep` | `park4night.find_sleep_spots` (`1645-1664`) | **G** | `/api/v1/travels/sleep` | Dépendance optionnelle déjà dégradée proprement (`_PARK4NIGHT_AVAILABLE`, `42-46`). |
| 28 | `/api/place` | `_place_payload_from_md` (`1666-1685`) | **G** | `/api/v1/travels/place` | Fallback `.md` robuste — bon design, à conserver. |
| 29 | *(fallback)* `serve_static` | `serve_static` (`1687`, `1823-1842`) | **R** | `/static/{path}` explicite ; `/api/*` inconnu → **404 JSON** | Aujourd'hui un `/api/typo` renvoie du HTML ou une 404 texte, pas du JSON. |

### 2.2 POST — action (4, sous 6 formes d'URL)

| # | Route actuelle | Handler | Verdict | Cible | Justification |
|---|---|---|---|---|---|
| 30 | `/unlock` POST | `1693-1704` | **G** | inchangé | Form token → cookie, correct. |
| 31 | `/api/realtime/call` | `post_realtime_call` (`1714-1721`) | **G+** | `/api/v1/live/call` | Garde le SDP en body brut ; documenter le `Content-Type` attendu. |
| 32 | `/api/live/tool` | `run_live_tool` (`1723-1734`) | **R** | `/api/v1/actions/{id}` (mode `inline`) | `run_live_tool` (`1437-1454`) est un `switch` de 6 tools sans permission ni garde-fou → devient une **entrée de catalogue**. |
| 33 | `/launch/{m}` **et** `/api/launch/{m}` | `1736-1756` | **F** | `/api/v1/launch/{runtime}` + alias | Deux formes non documentées (`len(parts) in (2,3)`). En garder **une**, alias l'autre. |
| 34 | `/save` **et** `/api/save` | `launch_save_prompt` (`1758-1771`) | **R** | `POST /api/v1/actions/session.save` | `/save` est une action parmi d'autres, pas un cas spécial. |
| 35 | *(fallback)* `{"error":"Route inconnue"}` | `1773` | **R** | 404 JSON (`code`, `hint`, `routes_proches`) + **405** si méthode erronée | Aujourd'hui un GET sur une route POST renvoie 404 HTML, pas 405. |

### 2.3 Synthèse des verdicts

| Verdict | Nombre | Routes |
|---|---|---|
| **G** (garder) | 19 | #2, 10, 15, 17, 18, 21, 22-28, 30 — le cœur métier est sain |
| **G+** (enrichir) | 8 | #3, 8, 9, 11, 13, 14, 16, 20, 31 |
| **F** (fusionner) | 4 | #7 (`health` scindé), 12, 19, 33 |
| **R** (remplacer) | 5 | #1, 6, 29, 32, 34, 35 |
| **A** (alias) | 2 | #4, #5 — redirects de renommage |
| **S** (supprimer) | 0 route — mais **3 blocs de code mort** : `ensure_plane_api_token` (`918-929`), `1.html`, `todo-jch.html` racine (doublon au CSS cassé) |

**Lecture** : les **27 routes de domaine sont bonnes** (découvertes, kanban, file-index, coût). Le problème n'est pas la qualité des handlers, c'est **l'absence de modèle d'action** (#32/34/35) et **l'absence de couche de routage** (#6/#33). C'est pourquoi la cible est additive à 80 %.

---

## 3. Architecture cible

### 3.1 Principes directeurs

| # | Principe | Traduction concrète |
|---|---|---|
| P1 | **Déclaratif avant impératif** | Une capacité est une **entrée de données** (JSON), pas un `elif`. Ajouter une action = éditer un JSON, pas le serveur. |
| P2 | **Une seule porte d'action** | Tout effet de bord passe par `POST /api/v1/actions/{id}`. |
| P3 | **Structure avant requête** (nature structurelle) | Le catalogue et son schéma de paramètres sont servis **avant** que l'UI dessine un bouton : l'IHM ne peut pas proposer une action non déclarée. |
| P4 | **Domaine pur, transport mince** | Les handlers sont déjà des fonctions pures en haut du fichier (`578-1454`) : on **garde** cette séparation. Le handler HTTP devient 3 lignes. |
| P5 | **Local-first, zéro dépendance nouvelle** | `http.server` + `sqlite3` + stdlib. Pas de Flask, pas de Redis, pas de Node. Les jobs vivent en mémoire + `team.db`. |
| P6 | **Dégradation gracieuse** | Déjà pratiqué (`_PARK4NIGHT_AVAILABLE` `42-46`, `file_index` → `ok:false` `590-591`) : on en fait une règle — toute réponse est `{ok, data?, error?, stale?}`. |
| P7 | **Alias plutôt que rupture** | Tout renommage laisse un alias qui émet `X-PKA-Deprecated` pendant une phase entière. |

### 3.2 Les six couches

```
┌──────────────────────────────────────────────────────────────────┐
│ L0 · INTERFACE          JCH_Inbox/01_DASHBOARDS/*.html           │
│      (ergonomique)      HTML/CSS/JS statique. 0 logique métier.   │
│                         Nav partagée injectée (fin des 8 copies). │
├──────────────────────────────────────────────────────────────────┤
│ L1 · ROUTEUR HTTP       scripts/hub/router.py                     │
│      (transport)        Table déclarative : (méthode, regex) →    │
│                         handler. Auth + permission en 1 endroit.  │
├──────────────────────────────────────────────────────────────────┤
│ L2 · DOMAINES           scripts/hub/domains/*.py                  │
│                         kanban, inbox, files, memory, cost,       │
│                         models, travels, live, status, team       │
│                         Fonctions pures. Aucune notion de HTTP.   │
├──────────────────────────────────────────────────────────────────┤
│ L3 · ACTIONS            scripts/hub/actions.py                    │
│      (fonctionnel)      Catalogue déclaratif + exécuteur + jobs.  │
│                         lit docs/system/actions-catalogue.json    │
├──────────────────────────────────────────────────────────────────┤
│ L4 · ROUTAGE MODÈLES    scripts/hub/routing.py                    │
│      (organisationnel)  Résolveur unique. lit models-routing.json │
│                         + llm_calls (santé/coût) + RUNTIMES.      │
├──────────────────────────────────────────────────────────────────┤
│ L5 · EXÉCUTION          scripts/hub/exec.py + journal.py          │
│                         subprocess/osascript/sqlite + audit trail │
│                         → team.db (table hub_actions)             │
└──────────────────────────────────────────────────────────────────┘
```

**Pourquoi découper en modules alors qu'aujourd'hui tout tient dans un fichier ?** Parce que la cible ajoute ~50 actions et ~15 endpoints : le fichier actuel fait 1974 lignes, la cible en ferait ~4000. Le découpage en `scripts/hub/` permet de tester chaque couche isolément — `python3 -m scripts.hub.routing "rédige un article"` renvoie du JSON sans démarrer de serveur. C'est ce qui rend la phase 0 vérifiable.

**Ce qu'on ne découpe pas** : le domaine `travels` (~400 lignes, `177-577`) reste **tel quel**. Il fonctionne, il n'appartient pas au harnais, aucune raison d'y toucher.

### 3.3 Pages du harnais — les 4 natures deviennent 4 zones

Mapping repris de `docs/system/harnais-pka.md:29-36`, appliqué à l'IHM.

| Zone (nature) | Page | Rôle | Alimentée par |
|---|---|---|---|
| **Ergonomique** | `harnais.html` (ex-`hub.html`) | Cockpit : radar d'état, 5 boutons self-service, flux d'activité | `/api/v1/status`, `/api/v1/actions`, `/api/v1/jobs`, `/api/v1/automation` |
| | `live.html` (ex-`dobby-live.html`) | Voix temps réel + tools | `/api/v1/live/*` |
| **Fonctionnel** | `actions.html` ⭐ **nouveau** | Catalogue des ~65 opérations, filtrable, avec `dry_run` | `/api/v1/actions`, `POST /api/v1/actions/{id}` |
| | `routage.html` (ex-`modeles.html`) | Quel modèle pour quelle tâche, lanceurs, soldes | `/api/v1/models`, `/api/v1/router`, `/api/v1/providers`, `POST /api/v1/launch/{rt}` |
| **Organisationnel** | `kanban.html` | Vue TTD (source `TTD.md`) | `/api/v1/kanban/*` |
| | `equipe.html` (ex-`organigramme.html`) | 31 spécialistes — **rendu dynamique** (aujourd'hui figé dans le HTML) | `/api/v1/team` ⭐ nouveau |
| | `memoire.html` ⭐ **nouveau** | Notes, mémoire, snapshots de session | `/api/v1/memory/*` |
| **Structurel** | `inbox.html` ⭐ **nouveau** | Triage : entrée non traitée → destination | `/api/v1/inbox`, action `inbox.route` |
| | `systeme.html` ⭐ **nouveau** | Santé, watchers, launchd, logs, permissions | `/api/v1/health`, `/api/v1/automation`, `/api/v1/m1` |
| *(hors harnais)* | `decouvertes.html`, `place.html`, `todo-jch.html` | Voyages / tâches perso — inchangés | routes `/travels/*` |

**Décision de nommage** : `hub.html` → `harnais.html`, avec **redirection** de `hub.html`, `1.html` et `/` vers la nouvelle page. Aucun bookmark ne casse. `todo-jch.html` reste hors périmètre (c'est un document, pas un outil) mais son CSS cassé est corrigé au passage.

**Nav partagée** : `01_DASHBOARDS/assets/pka-nav.js` injecte la sidebar dans `<div id="pka-nav">`. Les 8 copies de `hub.html:437-462` disparaissent ; ajouter une page = 1 ligne dans le tableau de nav.

### 3.4 Namespace `/api/v1` — contrat général

Toute réponse respecte l'enveloppe déjà utilisée par le code existant :

```json
{ "ok": true,  "data": { }, "stale": false, "generated_at": "2026-11-26T18:12:03Z" }
{ "ok": false, "error": "message court", "code": "KANBAN_UNAVAILABLE", "hint": "..." }
```

Règles :
- **HTTP status significatif** : 200 ok · 202 job accepté · 400 paramètre · 401 non authentifié · 403 permission insuffisante · 404 inconnu · 405 mauvaise méthode · 409 conflit (job déjà en cours) · 422 validation · 503 dépendance indisponible.
- **`stale: true`** quand la donnée vient d'un cache expiré servi en fallback (M1, providers).
- **`/api/*` inconnu → toujours du JSON**, jamais du HTML (corrige #29).
- **Pas de `Access-Control-Allow-Origin: *`** hors routes explicitement publiques (corrige P4).

### 3.5 Table de routes déclarative

```python
# scripts/hub/router.py
Route = namedtuple("Route", "method pattern handler permission cache_ttl")

ROUTES = [
  # --- statique & auth -------------------------------------------------
  Route("GET",  r"^/$",                     static_redirect("/harnais.html"), Public,   0),
  Route("GET",  r"^/unlock$",               unlock_page,                      Public,   0),
  Route("POST", r"^/unlock$",               unlock_submit,                    Public,   0),
  Route("GET",  r"^/static/(?P<path>.+)$",  serve_static_guarded,             Public,   0),
  Route("GET",  r"^/api/v1/auth$",          api_auth,                         Public,   0),

  # --- état ------------------------------------------------------------
  Route("GET",  r"^/api/v1/health$",        api_health,                       Auth,     0),
  Route("GET",  r"^/api/v1/status$",        api_status,                       Auth,    10),
  Route("GET",  r"^/api/v1/automation$",    api_automation,                   Auth,    15),
  Route("GET",  r"^/api/v1/m1$",            api_m1,                           Auth,    30),

  # --- actions & jobs (le coeur du harnais) ----------------------------
  Route("GET",  r"^/api/v1/actions$",                     api_actions_list,  Auth,      0),
  Route("POST", r"^/api/v1/actions/(?P<id>[\w.]+)$",      api_action_run,    Workspace, 0),
  Route("GET",  r"^/api/v1/jobs$",                        api_jobs_list,     Auth,      0),
  Route("GET",  r"^/api/v1/jobs/(?P<id>[\w-]+)$",         api_job_get,       Auth,      0),
  Route("POST", r"^/api/v1/jobs/(?P<id>[\w-]+)/cancel$",  api_job_cancel,    Workspace, 0),

  # --- routage modèles --------------------------------------------------
  Route("GET",  r"^/api/v1/models$",        api_models,                       Auth,    60),
  Route("GET",  r"^/api/v1/router$",        api_router_query,                 Auth,     0),
  Route("POST", r"^/api/v1/route$",         api_route_resolve,                Auth,     0),
  Route("GET",  r"^/api/v1/providers$",     api_providers,                    Auth,   300),
  Route("POST", r"^/api/v1/launch/(?P<rt>[\w-]+)$", api_launch,              Local,    0),

  # --- domaines ---------------------------------------------------------
  Route("GET",  r"^/api/v1/kanban/summary$", kanban_summary,                 Auth,    60),
  Route("GET",  r"^/api/v1/kanban/cards$",   kanban_cards,                   Auth,    60),
  Route("GET",  r"^/api/v1/inbox$",          api_inbox,                      Auth,     5),
  Route("GET",  r"^/api/v1/projects$",       api_projects,                   Auth,    60),
  Route("GET",  r"^/api/v1/latest$",         api_latest,                     Auth,    30),
  Route("GET",  r"^/api/v1/files/search$",   api_files_search,               Auth,     0),
  Route("GET",  r"^/api/v1/files/open$",     api_files_open,                 Auth,     0),
  Route("GET",  r"^/api/v1/cost$",           api_cost,                       Auth,    30),
  Route("GET",  r"^/api/v1/team$",           api_team,                       Auth,   300),
  Route("GET",  r"^/api/v1/memory/notes$",   api_memory_notes,               Auth,     0),
  Route("GET",  r"^/api/v1/live/config$",    api_live_config,                Auth,   300),
  Route("POST", r"^/api/v1/live/call$",      api_live_call,                  Local,    0),

  # --- voyages (inchangé) -----------------------------------------------
  Route("GET",  r"^/api/v1/travels/places$",      travels_places,            Auth,     0),
  Route("GET",  r"^/api/v1/travels/spots$",       travels_spots,             Auth,     0),
  Route("GET",  r"^/api/v1/travels/circuit$",     travels_circuit,           Auth,     0),
  Route("GET",  r"^/api/v1/travels/circuit.gpx$", travels_circuit_gpx,       Auth,     0),
  Route("GET",  r"^/api/v1/travels/circuit.kml$", travels_circuit_kml,       Auth,     0),
  Route("GET",  r"^/api/v1/travels/sleep$",       travels_sleep,             Auth,     0),
  Route("GET",  r"^/api/v1/travels/place$",       travels_place,             Auth,     0),
]
```

**Alias de compatibilité** — générés automatiquement ; un alias ajoute l'en-tête `X-PKA-Deprecated: /api/v1/...` et incrémente un compteur par route (pour savoir quand le retirer) :

```python
LEGACY_ALIASES = {
  r"^/api/health$":             "/api/v1/status",
  r"^/api/models$":             "/api/v1/models",
  r"^/api/kanban/summary$":     "/api/v1/kanban/summary",
  r"^/api/kanban/cards$":       "/api/v1/kanban/cards",
  r"^/api/kanban/filters$":     "/api/v1/kanban/cards?meta=1",
  r"^/api/cost$":               "/api/v1/cost",
  r"^/api/provider-balances$":  "/api/v1/providers",
  r"^/api/projects$":           "/api/v1/projects",
  r"^/api/inbox$":              "/api/v1/inbox",
  r"^/api/latest$":             "/api/v1/latest",
  r"^/api/file-index/search$":  "/api/v1/files/search",
  r"^/api/file-index/filters$": "/api/v1/files/search?meta=1",
  r"^/open$":                   "/api/v1/files/open",
  r"^/api/m1-status$":          "/api/v1/m1",
  r"^/api/automation$":         "/api/v1/automation",
  r"^/api/decouvertes$":        "/api/v1/travels/places",
  r"^/api/spots$":              "/api/v1/travels/spots",
  r"^/api/circuit$":            "/api/v1/travels/circuit",
  r"^/api/circuit.gpx$":        "/api/v1/travels/circuit.gpx",
  r"^/api/circuit.kml$":        "/api/v1/travels/circuit.kml",
  r"^/api/sleep$":              "/api/v1/travels/sleep",
  r"^/api/place$":              "/api/v1/travels/place",
  r"^/api/live/config$":        "/api/v1/live/config",
  r"^/api/realtime/call$":      "/api/v1/live/call",
  r"^/api/live/tool$":          "/api/v1/actions/{id}",   # + table nom_tool -> id
  r"^/(?:api/)?launch/(?P<m>[\w-]+)$": "/api/v1/launch/{m}",
  r"^/(?:api/)?save$":          "/api/v1/actions/session.save",
}
```

Une route legacy n'est **retirée** que lorsque son compteur d'appels reste à 0 pendant 7 jours consécutifs. Le compteur vit dans `team.db` (`hub_route_hits`), donc il survit aux redémarrages — contrairement à un compteur mémoire.

### 3.6 Nouveaux endpoints (au-delà des reprises)

| Endpoint | Méthode | Rôle | Répond à |
|---|---|---|---|
| `/api/v1/actions` | GET | Catalogue complet, avec schéma de params et niveau de permission | « quels boutons puis-je afficher ? » |
| `/api/v1/actions/{id}` | POST | Exécute une action → `202 {job_id}` ou `200` si inline | les 5 boutons + les ~60 autres |
| `/api/v1/jobs` | GET | Jobs récents (`?state=running`) | « ça tourne ? » |
| `/api/v1/jobs/{id}` | GET | Statut, `stdout` tronqué, `exit_code`, durée | feedback d'un transcript de 10 min |
| `/api/v1/jobs/{id}/cancel` | POST | Tue le process (SIGTERM puis SIGKILL après 5 s) | bouton « stop » |
| `/api/v1/router` | GET | Résolution de routage pour `?task=` | « quel modèle pour ce brief ? » |
| `/api/v1/route` | POST | Idem, avec contraintes (`max_cost`, `local_only`, `permission`) | routage programmatique |
| `/api/v1/team` | GET | Roster lu depuis `team.db` (`members`) + `TEAM/` | `equipe.html` dynamique |
| `/api/v1/memory/notes` | GET | Liste des daily notes (`wiki/Daily/**`) | `memoire.html` |
| `/api/v1/health` | GET | Liveness **O(1)** : process, version, uptime, `db:ok`, `ttd:mtime` | poller `dashboardctl.sh` |

**Ce que `/api/v1/health` contient volontairement PAS** : kanban, coûts, M1, providers. C'est la correction directe de P3 : `dashboardctl.sh:47-55` poll 30× au boot, un health agrégé y est absurde.

### 3.7 Arborescence cible

```
scripts/
├── dashboard_server.py          # point d'entrée : 60 lignes (serve + délègue)
└── hub/
    ├── __init__.py
    ├── router.py                # table ROUTES + LEGACY_ALIASES + dispatch
    ├── auth.py                  # token, cookie, permission, loopback
    ├── actions.py               # chargement catalogue, exécuteur, validation
    ├── jobs.py                  # JobManager (threads + team.db)
    ├── routing.py               # resolve_route() + RUNTIMES
    ├── exec.py                  # subprocess/osascript sûrs (allowlist)
    ├── journal.py               # hub_actions, hub_route_hits
    ├── cache.py                 # TTLCache générique (remplace les 3 caches ad hoc)
    └── domains/
        ├── status.py  kanban.py  inbox.py  files.py
        ├── cost.py    models.py  memory.py team.py
        ├── travels.py             # déplacé tel quel depuis dashboard_server
        └── live.py

docs/system/
├── actions-catalogue.json       # ⭐ SOURCE UNIQUE des actions (remplace catalogue-operations.md)
├── models-routing.json          # inchangé (source unique du routage)
└── harnais-pka.md               # mis à jour : pointe vers la surface Hub

JCH_Inbox/01_DASHBOARDS/
├── harnais.html  actions.html  routage.html  kanban.html
├── inbox.html    memoire.html  systeme.html  equipe.html  live.html
├── decouvertes.html  place.html  todo-jch.html      # hors périmètre
└── assets/  pka-theme.css  pka-nav.js  pka-api.js   # ⭐ client API commun
```

---

## 4. Les 5 boutons self-service

### 4.1 Le besoin, tel qu'il est déjà écrit

`docs/system/catalogue-operations.md` recense **~65 opérations**, dont **~10 branchées** et **~50 en ligne de commande** (`bin/`, `scripts/`, `skills/`). `AGENTS.md:67` formalise la règle : *« Avant toute tâche opérationnelle (imprimer, convertir, sauvegarder, router un fichier, rechercher, monitorer), scanner d'abord `bin/` + `docs/system/outils-index.md` »*.

Les 5 boutons self-service demandés ne sont donc pas 5 fonctionnalités à écrire — **ce sont 5 binaires existants à exposer** :

| Bouton | Binaire réel | Ce qu'il fait | Mode | Durée |
|---|---|---|---|---|
| **Router l'inbox** | `bin/pka-route` | `--list` / `--dry-run` / déplacement réel des livrables plats vers `03_PROJECTS/` | subprocess | < 5 s |
| **Transcript** | `bin/pka-transcript <URL>` | Sous-titres YouTube, sinon `yt-dlp` + Whisper local → `00_INBOX/YYYY-MM-DD_transcript-<slug>.md` | subprocess | 30 s → 10 min |
| **Imprimer** | `bin/pka-print <fichier>` | MD/DOCX/HTML → PDF (pandoc+xelatex) → `lp` sur EPSON ET-8550, recto seul | subprocess | 10-60 s |
| **Recherche** | `bin/pka-search "<q>"` + `file_index` + `wiki` | 3 portées : web (DeepSeek Search), base locale (SQLite `file_index`), wiki (grep) | inline | < 3 s |
| **Sauvegarder** | `bin/pka-save` → `scripts/pka_save.py --interactive` | Rituel de clôture : mémoire, TTD.md, snapshot d'état | **terminal** | interactif |

**Le cas `save` est particulier et c'est important** : `launch_save_prompt()` (`613-621`) ouvre **Terminal.app** via `osascript` parce que `pka_save.py --interactive` attend des réponses. On ne le convertit **pas** en subprocess muet. Le catalogue doit donc distinguer trois modes d'exécution, ce que le code actuel ne sait pas faire.

### 4.2 Le catalogue d'actions — `docs/system/actions-catalogue.json`

Source unique, dérivée de `catalogue-operations.md` (qui reste le document narratif). Schéma :

```json
{
  "version": "1.0",
  "updated": "2026-11-26",
  "actions": [
    {
      "id": "inbox.route",
      "label": "Router l'inbox",
      "family": "inbox",
      "nature": "structurel",
      "description": "Déplace les livrables plats de TEAM_Inbox vers leur projet canonique.",
      "mode": "subprocess",
      "command": ["bin/pka-route"],
      "params": {
        "apply": { "type": "boolean", "default": false,
                   "maps_to": { "true": [], "false": ["--dry-run"] } },
        "archive": { "type": "boolean", "default": false,
                     "maps_to": { "true": ["--archive"], "false": [] } }
      },
      "permission": "workspace",
      "danger": "medium",
      "confirm": true,
      "timeout_s": 60,
      "self_service": true,
      "button_label": "Router"
    },
    {
      "id": "inbox.transcript",
      "label": "Transcrire une vidéo",
      "family": "transcript",
      "nature": "structurel",
      "mode": "subprocess",
      "command": ["bin/pka-transcript"],
      "params": {
        "url":   { "type": "url", "required": true, "positional": 0,
                   "validate": "^https?://" },
        "model": { "type": "enum", "values": ["small","medium","large-v3"], "default": "small" }
      },
      "permission": "workspace",
      "danger": "low",
      "confirm": false,
      "timeout_s": 1800,
      "self_service": true,
      "button_label": "Transcrire"
    },
    {
      "id": "doc.print",
      "label": "Imprimer",
      "family": "print",
      "nature": "fonctionnel",
      "mode": "subprocess",
      "command": ["bin/pka-print"],
      "params": {
        "file": { "type": "workspace_path", "required": true, "positional": 0,
                  "roots": ["JCH_Inbox","TEAM_Inbox","wiki"] },
        "dry_run": { "type": "boolean", "default": true, "maps_to": {"true": ["--dry-run"]} }
      },
      "permission": "workspace",
      "danger": "medium",
      "confirm": true,
      "timeout_s": 180,
      "self_service": true,
      "button_label": "Imprimer"
    },
    {
      "id": "session.save",
      "label": "Sauvegarder la session",
      "family": "memory",
      "nature": "organisationnel",
      "mode": "terminal",
      "command": ["bin/pka-save"],
      "params": {},
      "permission": "local",
      "danger": "low",
      "confirm": true,
      "self_service": true,
      "button_label": "Sauvegarder"
    },
    {
      "id": "model.launch",
      "label": "Lancer un modèle",
      "family": "models",
      "nature": "fonctionnel",
      "mode": "terminal",
      "command": ["bin/dobby.sh", "--model"],
      "params": { "runtime": { "type": "runtime", "required": true } },
      "permission": "local",
      "danger": "low",
      "self_service": false
    }
  ]
}
```

**Champs qui portent le harnais** :
- `nature` : `ergonomique | fonctionnel | organisationnel | structurel` → filtre d'affichage par zone.
- `permission` : `read | workspace | local | full` → contrôle d'accès (voir §6).
- `danger` : `low | medium | high` → l'UI impose `confirm` et un `dry_run` par défaut pour `medium`+.
- `mode` : `inline | subprocess | terminal` → le seul vrai discriminant d'exécution.
- `command` : **liste d'arguments, jamais une chaîne shell** → pas d'injection possible. C'est le point de sécurité central (voir §6.3).

**`pka-search` est le seul bouton qui n'est pas un appel de commande** : c'est une action `inline` qui agrège 3 sources. Elle mérite donc un endpoint dédié (`GET /api/v1/search`) plutôt que le catalogue générique — voir §4.3.

### 4.3 Les 5 boutons → implémentation concrète

**Quatre passent par le catalogue générique** (`POST /api/v1/actions/{id}`) :

```
POST /api/v1/actions/inbox.route
  { "params": { "apply": true, "archive": false }, "confirm": true }
  → 202 { "ok": true, "job_id": "job_a1b2", "action": "inbox.route",
          "mode": "subprocess", "permission": "workspace" }

POST /api/v1/actions/inbox.transcript
  { "params": { "url": "https://youtube.com/watch?v=...", "model": "small" } }
  → 202 { "job_id": "job_c3d4", "timeout_s": 1800 }

POST /api/v1/actions/doc.print
  { "params": { "file": "TEAM_Inbox/2026-11-26_forge_architecture-harnais-dobby.md",
                "dry_run": false }, "confirm": true }
  → 202 { "job_id": "job_e5f6" }

POST /api/v1/actions/session.save
  { "confirm": true }
  → 200 { "ok": true, "mode": "terminal", "opened": true }
     (terminal : pas de job, l'effet est l'ouverture de Terminal.app)
```

**Le cinquième (recherche) a un endpoint dédié** parce qu'il unifie 3 sources qui existent déjà séparément :

| Portée | Implémentation | Existant aujourd'hui |
|---|---|---|
| `file` (base locale) | `rebuild_file_index.search_index(TEAM_DB, q, ...)` | `file_index_search_payload` `578-592` |
| `wiki` (notes) | `search_wiki(q)` | `1378-1401` |
| `web` | `bin/pka-search` (DeepSeek Search, ~0,75 $/1000 req) | CLI seulement — **coût réel, donc jamais par défaut** |

```
GET /api/v1/search?q=harnais&scope=all&limit=10
  → 200 { "ok": true, "data": {
        "file":  [ {path, excerpt, score} ],
        "wiki":  [ {path, excerpt} ],
        "web":   [ {title, url, snippet} ] | { "skipped": "scope=file,wiki" }
      } }
```

**Décision** : `scope` par défaut = `file,wiki`. Le web est **explicite** — il coûte de l'argent et sort du poste de travail. C'est cohérent avec la règle `AGENTS.md:67` (chercher d'abord localement).

### 4.4 Modèle de jobs (`scripts/hub/jobs.py`)

Le serveur est `ThreadingHTTPServer` (`1967`) : un thread par requête. Lancer `subprocess` dans le thread de la requête bloquerait le navigateur pour 10 minutes. D'où :

```python
class JobManager:
    """Jobs asynchrones en mémoire, journalisés dans team.db."""
    def submit(self, action, params, permission) -> Job:
        job = Job(id=uuid4().hex[:8], action_id=action["id"], state="queued",
                  started_at=now(), timeout_s=action["timeout_s"])
        threading.Thread(target=self._run, args=(job, resolve_argv(action, params)),
                         daemon=True).start()
        self._jobs[job.id] = job
        journal.record_start(job)          # team.db hub_actions
        return job

    def _run(self, job, argv):
        job.state = "running"
        proc = subprocess.Popen(argv, cwd=PKA_DIR, stdout=PIPE, stderr=STDOUT, text=True)
        try:
            job.stdout, _ = proc.communicate(timeout=job.timeout_s)
        except subprocess.TimeoutExpired:
            proc.kill(); job.state = "timeout"
        else:
            job.state = "done" if proc.returncode == 0 else "failed"
            job.exit_code = proc.returncode
        journal.record_end(job)
```

Contrat `GET /api/v1/jobs/{id}` :

```json
{ "ok": true, "data": {
    "id": "job_c3d4", "action_id": "inbox.transcript", "state": "running",
    "started_at": "2026-11-26T18:20:01Z", "elapsed_s": 42,
    "exit_code": null,
    "stdout_tail": "[00:12] téléchargement audio...\n[00:41] transcription 18%",
    "artifacts": [ { "path": "JCH_Inbox/00_INBOX/2026-11-26_transcript-xxx.md" } ]
} }
```

**Trois règles de robustesse** (apprises du code existant) :
1. **`stdout` borné** : on garde les derniers 8 Ko seulement. Un `pka-transcript` peut produire des Mo de sortie.
2. **Un seul job par `action_id`** si l'action déclare `"singleton": true` → la deuxième requête reçoit `409 Conflict` avec le `job_id` en cours. Sinon on empile. `pka-print` et `pka-route` sont `singleton` (ils touchent des ressources partagées : imprimante, arborescence).
3. **Timeout dur** : `timeout_s` du catalogue, appliqué par `communicate(timeout=...)`. Aujourd'hui `launch_terminal` n'a aucune borne.

**Où vivent les jobs ?** En mémoire (`dict`) + `team.db` pour le journal. Si le serveur redémarre (launchd `KeepAlive`), les jobs en cours sont perdus — acceptable, et **explicitement documenté** : `GET /api/v1/jobs/{id}` renvoie `404` + `{"code":"JOB_LOST","hint":"serveur redémarré"}`. Une persistance complète exigerait un démon, ce qui sort du principe P5 (local-first, zéro dépendance).

### 4.5 Schéma de la table de journalisation

```sql
CREATE TABLE IF NOT EXISTS hub_actions (
  id          TEXT PRIMARY KEY,          -- job id
  action_id   TEXT NOT NULL,
  argv_json   TEXT NOT NULL,             -- argv exact (audit)
  permission  TEXT NOT NULL,
  state       TEXT NOT NULL,             -- queued|running|done|failed|timeout
  exit_code   INTEGER,
  started_at  TEXT NOT NULL DEFAULT (datetime('now')),
  ended_at    TEXT,
  elapsed_ms  INTEGER,
  stdout_tail TEXT,
  source      TEXT                       -- hub|live|cli|agent
);
CREATE INDEX idx_hub_actions_started ON hub_actions(started_at);
CREATE INDEX idx_hub_actions_action  ON hub_actions(action_id);

CREATE TABLE IF NOT EXISTS hub_route_hits (
  route       TEXT PRIMARY KEY,
  hits        INTEGER NOT NULL DEFAULT 0,
  last_hit    TEXT NOT NULL
);
```

**Pourquoi une table dédiée et pas `memory_log` ?** `memory_log` (`automation_log` `774-798`) est un journal d'événements mémoire, filtré par `event_type`. Y mélanger des exécutions de commandes rendrait les deux illisibles, et `automation_log` deviendrait bruyant sur le Hub. Séparation nette : `memory_log` = mémoire, `hub_actions` = exécution.

---

## 5. Modèle de routage multi-modèles

### 5.1 Clarifier trois objets aujourd'hui confondus

Le mot « modèle » désigne trois choses différentes dans le code actuel. La cible les sépare nommément :

| Objet | Définition | Source unique | Exemple |
|---|---|---|---|
| **Provider** | l'endpoint et sa clé | `models-routing.json#providers` | `deepseek`, `anthropic`, `ollama-m1`, `openrouter` |
| **Modèle** | l'identifiant routable, avec rôle/ctx/tags | `models-routing.json#models` (18 entrées) | `claude-sonnet`, `deepseek-v4-pro`, `phi4:latest` |
| **Runtime** | le programme qu'on lance dans un terminal | `RUNTIMES` (ex-`MODELS`, 8 clés) | `anthropic` → `./bin/dobby.sh --model anthropic` |

Un **modèle** est une cible de raisonnement ; un **runtime** est un processus interactif. `claude-sonnet` (modèle) et `anthropic` (runtime) ne sont pas la même chose : le premier sert au routage d'une tâche déléguée, le second à ouvrir une session TUI.

### 5.2 Les trois niveaux de routage

```
┌─ Niveau 1 · SESSION ──────────────────────────────────────────────┐
│ « Quel runtime j'ouvre pour travailler ? »                        │
│ Entrée : clic sur un lanceur / intention générale                  │
│ Sortie : runtime ∈ RUNTIMES (8) → bin/dobby.sh --model X          │
│ Existant : POST /api/launch/{model}  (§2.2 #33)                    │
├─ Niveau 2 · TÂCHE ────────────────────────────────────────────────┤
│ « À quel modèle je confie ce brief ? »                            │
│ Entrée : texte libre (tâche, brief, transcript)                    │
│ Sortie : rule + primary + fallback[]  via models-routing.json      │
│ Existant : scripts/pka_model_router.py (CLI), pas d'API            │
├─ Niveau 3 · EXÉCUTION ────────────────────────────────────────────┤
│ « Le modèle a échoué / le quota est atteint : qui prend le relais ? »│
│ Entrée : erreur, timeout, solde insuffisant, permission limitée    │
│ Sortie : modèle suivant dans fallback[], filtré par santé réelle   │
│ Existant : RIEN — les fallbacks sont déclarés mais jamais exécutés │
└───────────────────────────────────────────────────────────────────┘
```

Le niveau 3 est **le vrai manque**. `models-routing.json` déclare 15 règles avec `fallback[]` (ex. `redaction-editoriale` → `claude-sonnet`, fallback `deepseek-v4-flash` + `mistral-nemo:latest`) mais **aucun code ne consomme ce fallback** : `pka_model_router.py:66-84` renvoie la règle et s'arrête. La cible en fait une politique appliquée.

### 5.3 `RUNTIMES` — la projection qui fait le pont

```python
# scripts/hub/routing.py
RUNTIMES = {
  "deepseek":  { "label": "DeepSeek V4",  "command": ["./bin/dobby.sh", "--model", "deepseek"],
                 "bg": "#30100b", "fg": "#f8f5f0", "cursor": "#c0392b",
                 "serves": ["deepseek-v4-flash", "deepseek-v4-pro"] },
  "anthropic": { "label": "Claude Opus 5.5", "command": ["./bin/dobby.sh", "--model", "anthropic"],
                 "bg": "#2b1a0b", "fg": "#f8f5f0", "cursor": "#d97757",
                 "serves": ["claude-sonnet"] },
  "openai":    { "label": "GPT-6.1 Sol",   "command": ["./bin/dobby.sh", "--model", "openai"],
                 "serves": [] },                      # ⚠ aucun modèle routable mappé
  "gemini":    { "label": "Gemini",        "command": ["./bin/dobby.sh", "--model", "gemini"],
                 "serves": ["gemini"] },
  "kimi":      { "label": "Kimi K3.1 Pro", "command": ["./bin/dobby.sh", "--model", "kimi"],
                 "serves": [] },                      # ⚠ Moonshot absent de models[]
  "codex":     { "label": "Codex (OpenRouter)", "command": ["./bin/dobby.sh", "--model", "codex"],
                 "serves": ["qwen3.7-plus", "qwen3.7-max"] },
  "kimi-code": { "label": "Kimi Code (OpenRouter)", "command": ["./bin/dobby.sh", "--model", "kimi-code"],
                 "serves": [] },
  "local":     { "label": "Local M1/M5",   "command": ["./bin/dobby.sh", "--model", "local"],
                 "serves": ["deepseek-r1:14b", "qwen2.5-coder:14b", "qwen3.5:latest",
                            "qwen3:30b-a3b", "llama3.2:3b", "dobby-prompt:latest",
                            "llama3.2-vision:11b", "mistral-nemo:latest", "phi4:latest",
                            "mxbai-embed-large", "qwen3.6:latest", "gemma4:latest"] },
}
```

**Les trois trous à combler** (décision à ratifier) :
1. `openai` et `kimi` n'ont **aucun modèle routable**. → Ajouter `gpt-6.1-sol` (provider `openai`) et `kimi-k3` (provider `kimi`) à `models-routing.json#models`, puis les référencer dans `serves`.
2. `nvidia` (provider déclaré) n'a **ni modèle ni runtime**. → Soit on ajoute `deepseek-v4-pro-nvidia`, soit on retire le provider.
3. `mxbai-embed-large` est un **embedding**, pas un modèle conversationnel. Il ne devrait jamais sortir d'un routage de tâche. → Champ `"capability": "embedding"` et exclusion du résolveur.

**Règle d'intégrité à vérifier au démarrage** (et à tester en CI) :
```
∀ runtime.runtime ∈ RUNTIMES : ∀ m ∈ runtime.serves : m ∈ models-routing.json#models
∀ m ∈ models-routing.json#models : ∃ au moins un runtime qui le sert  (ou "reachable": "api-only")
∀ rule ∈ routing : rule.primary ∈ models   et   ∀ f ∈ rule.fallback : f ∈ models
```
Ces trois invariants, testés, empêchent la dette de cohérence de se reconstituer. Aujourd'hui les trois sont violés.

### 5.4 Algorithme du résolveur (`scripts/hub/routing.py`)

```python
def resolve_route(task: str, *, constraints=None) -> dict:
    """Routage 3 niveaux. Pur, testable sans serveur."""
    constraints = constraints or {}
    data   = load_routing()                 # models-routing.json (cache mtime)
    health = provider_health()              # GET /api/v1/providers, cache 300 s
    stats  = model_stats()                  # agrégat llm_calls : succès, latence, coût

    t = normalize(task)                     # minuscules + sans accents (repris tel quel)
    scored = []
    for rule in data["routing"]:
        pos = sum(1 for kw in rule["keywords"] if normalize(kw) in t)
        if not pos:
            continue
        neg = sum(1 for kw in rule.get("anti_keywords", []) if normalize(kw) in t)
        scored.append((pos - 2 * neg, rule))

    if not scored:
        rule, matched = None, []
        candidates = [data["routing_default"]["primary"], *data["routing_default"]["fallback"]]
    else:
        top = max(s for s, _ in scored)
        winners = [r for s, r in scored if s == top]   # égalités gérées, pas "premier gagne"
        rule = tie_break(winners, stats)               # meilleur taux de succès historique
        matched = [kw for kw in rule["keywords"] if normalize(kw) in t]
        candidates = [rule["primary"], *rule["fallback"]]

    # --- filtrage des candidats : capability, permission, santé, coût, local ---
    chain, rejected = [], []
    for model_id in candidates:
        m = find_model(data, model_id)
        why = None
        if m is None:                                        why = "not_in_catalog"
        elif m.get("capability") == "embedding":             why = "not_conversational"
        elif provider_missing(m, health):                     why = "provider_missing_key"
        elif provider_broke(m, health):                       why = "provider_error"
        elif constraints.get("local_only") and is_cloud(m):   why = "cloud_forbidden"
        elif cost_exceeds(m, stats, constraints.get("max_cost_usd")): why = "over_budget"
        if why: rejected.append({"model": model_id, "reason": why})
        else:   chain.append(describe(data, model_id, stats, health))

    return {
        "task": task,
        "rule": rule["task"] if rule else None,
        "matched_keywords": matched,
        "confidence": min(1.0, len(matched) / 3) if rule else 0.0,
        "chain": chain,                       # ordre d'exécution = niveau 3
        "rejected": rejected,                 # traçabilité : pourquoi pas les autres
        "runtime": runtime_for(chain[0]["id"]) if chain else None,
    }
```

**Quatre améliorations par rapport à `pka_model_router.py:66-84`**, chacune justifiée par un défaut observé :

| Défaut actuel | Correction | Pourquoi ça compte |
|---|---|---|
| `if score > best_score` → **le premier gagne** en cas d'égalité (ordre du fichier JSON) | `winners` + `tie_break` par taux de succès historique | Réordonner `models-routing.json` ne doit pas changer silencieusement le routage |
| Aucun mot-clé négatif | `anti_keywords` avec pénalité ×2 | `« corrige le code de l'article »` matche `redaction-editoriale` ET `code-web` |
| Ne consulte jamais la **santé** du provider | `provider_missing` / `provider_broke` depuis `/api/v1/providers` | Un fallback vers un provider sans clé est une promesse en l'air (déjà visible : `deepseek` → `clé absente` si `DEEPSEEK_API_KEY` manque, `1038-1049`) |
| Ne consulte jamais le **coût** | `cost_exceeds` via `llm_calls` | `gemini` et `qwen3.7-max` sont chers ; le local est gratuit |

### 5.5 Contrat HTTP du routage

```
GET  /api/v1/router?task=r%C3%A9dige+un+article+sur+les+loups&max_cost=0.05
POST /api/v1/route
     { "task": "corrige le firmware ESP32 du capteur",
       "constraints": { "local_only": true, "max_cost_usd": 0 } }
```

Réponse (identique dans les deux cas) :

```json
{ "ok": true, "data": {
    "task": "corrige le firmware ESP32 du capteur",
    "rule": "code-embarque",
    "matched_keywords": ["firmware", "esp32", "capteur"],
    "confidence": 1.0,
    "chain": [
      { "id": "qwen2.5-coder:14b", "provider": "ollama-m1", "location": "local",
        "role": "code-local", "ctx": "32K",
        "health": "ok", "success_rate": 0.94, "avg_cost_usd": 0.0 },
      { "id": "deepseek-v4-flash", "provider": "deepseek", "location": "cloud",
        "role": "quotidien", "ctx": "1M",
        "health": "ok", "success_rate": 0.98, "avg_cost_usd": 0.0004 }
    ],
    "rejected": [ { "model": "phi4:latest", "reason": "not_matched" } ],
    "runtime": "local"
} }
```

**`runtime`** est la clé de jointure : c'est ce qu'on passe à `POST /api/v1/launch/{runtime}` pour matérialiser la décision en session interactive. Le Hub peut donc proposer, sous chaque résultat de routage, un bouton « ouvrir une session sur ce runtime ».

### 5.6 Politique de fallback (niveau 3)

```
Tentative n sur chain[n] :
  ├─ succès                      → stop, journalise llm_calls(script="hub.route", success=1)
  ├─ erreur provider (5xx, 429)  → chain[n+1]
  ├─ timeout                     → chain[n+1]
  ├─ clé absente / solde épuisé  → chain[n+1] et marque provider "warning" 10 min
  └─ erreur de validation (400)  → STOP (le brief est en cause, pas le modèle)
```

Trois garde-fous :
- **Jamais plus de 3 tentatives** : au-delà, on perd plus de temps qu'on n'en gagne.
- **Pas de fallback silencieux** : la réponse contient `"attempts": [...]` avec chaque échec. C'est la leçon de `realtime_instructions` (`1294-1299`), qui exige déjà explicitement de *« ne pas prétendre avoir lancé le modèle »*.
- **Le fallback est appliqué par l'appelant, pas par le serveur**, dans la phase 1 : le Hub expose la `chain`, et c'est l'outil appelant (agent, script, humain) qui itère. Le serveur ne pilote pas d'appels LLM lui-même — il n'a aujourd'hui aucune capacité à le faire (`post_realtime_call` `1325` est le seul appel sortant LLM, et il est spécifique au SDP WebRTC).

### 5.7 Ce qu'on garde de l'existant

| Élément | Verdict | Raison |
|---|---|---|
| `docs/system/models-routing.json` v2.0 | **garder intégralement** | Déjà déclaré source unique, 18 modèles, 15 règles, providers. On **ajoute** `anti_keywords`, `capability` ; on ne réécrit rien. |
| `normalize()` (`pka_model_router.py:33-38`) | **garder** | Déaccentuation NFD correcte, réutilisable. |
| `describe()` / `find_model()` (`41-63`) | **garder + enrichir** | Ajout de `health`, `success_rate`, `avg_cost_usd`. |
| `route()` (`66-84`) | **remplacer** | C'est le seul vrai remplacement de la spec (§5.4). |
| `pka_model_router.py` (CLI) | **garder comme wrapper** | `python3 scripts/pka_model_router.py "..."` délègue à `resolve_route()` → une seule implémentation, deux surfaces (CLI + HTTP). Les agents et les humains voient la même décision. |
| `bin/pka-delegate` | **garder** | Il consomme déjà `models-routing.json` ; il appellera `resolve_route()`. |
| `MODELS` (8 lanceurs) | **renommer `RUNTIMES`** + `serves[]` | Projection, pas source. |

---

## 6. Sécurité et niveaux de permission

Le harnais ajoute une capacité d'**action** au Hub, qui n'en avait presque pas. C'est le principal risque introduit par cette spec : un endpoint qui exécute `bin/pka-print` sur un chemin arbitraire, ou `bin/pka-transcript` sur n'importe quelle URL, est une surface d'attaque. Le code actuel n'a **aucun modèle de permission** : `X-PKA-Dashboard: 1` (`1724`, `1737`, `1759`) est un en-tête public, et `is_local_request()` (`1710`) est binaire.

### 6.1 Quatre niveaux (repris de l'analyse DeepSeek Harness)

Le gap identifié dans `TEAM_Inbox/2026-11-26_dobby_analyse-transcript-deepseek-harness.md` (*« Niveaux de permission : ❌ YOLO permanent »*) devient une brique du Hub :

| Niveau | Code | Peut faire | Attribution |
|---|---|---|---|
| **read** | `read` | Toutes les routes GET. Aucune action. | Défaut **mobile / distant** (token cookie, hors loopback) |
| **workspace** | `workspace` | `read` + actions `danger: low/medium` sur les racines autorisées (`JCH_Inbox`, `TEAM_Inbox`, `wiki`) | Défaut **local** (loopback) |
| **local** | `local` | `workspace` + actions `mode: terminal` (lancer un runtime, ouvrir `pka-save`) | Loopback **uniquement** — jamais accordable à distance |
| **full** | `full` | tout, y compris actions `danger: high` | Explicite, par variable d'env `PKA_HUB_PERMISSION=full`, session courte |

**Résolution** (`scripts/hub/auth.py`) :
```python
def permission_for(request) -> str:
    if not request.is_local():
        return "read"            # distant = lecture seule, quoi que dise le token
    if env_permission() in LEVELS:
        return env_permission()
    return "workspace"           # local par défaut
```

Cela **conserve** la règle actuelle « lecture seule depuis un appareil distant » (`1710-1712`) mais en fait un **niveau** au lieu d'un refus sec — et permet de l'assouplir plus tard (par ex. autoriser `session.save` en `read` depuis le mobile si JC le décide) sans refonte.

### 6.2 Matrice action × permission

| Action | `danger` | `read` | `workspace` | `local` | `full` |
|---|---|---|---|---|---|
| `pka_status`, `read_inbox`, `search` (file/wiki), kanban, cost | — | ✅ | ✅ | ✅ | ✅ |
| `search` scope `web` | low | ❌ | ✅ | ✅ | ✅ |
| `inbox.route` | medium | ❌ | ✅ (`dry_run` par défaut) | ✅ | ✅ |
| `inbox.transcript` | low | ❌ | ✅ | ✅ | ✅ |
| `doc.print` | medium | ❌ | ✅ (`dry_run` par défaut) | ✅ | ✅ |
| `session.save` (terminal) | low | ❌ | ❌ | ✅ | ✅ |
| `model.launch` (terminal) | low | ❌ | ❌ | ✅ | ✅ |
| actions `danger: high` (ex. `backup.restore`, futur) | high | ❌ | ❌ | ❌ | ✅ |

### 6.3 Anti-injection — la règle structurelle

**Le point le plus important de cette section.** Le code actuel construit des commandes shell par concaténation :
- `terminal_command()` (`142-152`) : `f"{palette}cd {quote_for_shell(PKA_DIR)} && {command}"` → puis `osascript do script` (`603-610`). `quote_for_shell` (`155-156`) protège `PKA_DIR` correctement, et `command` vient de `MODELS`, pas de l'utilisateur. **Aujourd'hui c'est sûr, parce que rien n'est paramétré par l'entrée.** Dès qu'on expose des actions paramétrées, ce modèle devient dangereux.

Deux règles non négociables :

1. **`argv` est une liste, jamais une chaîne.** Le catalogue déclare `"command": ["bin/pka-print"]` et les params sont ajoutés par `resolve_argv()` avec `subprocess.Popen(argv, shell=False)`. Aucun `shell=True` dans `scripts/hub/`. C'est la différence entre `pka-print --dry-run /path` (sûr) et `pka-print; rm -rf ~` (catastrophe).

2. **Les paramètres de type `workspace_path` sont validés par résolution**, pas par regex :
   ```python
   def validate_workspace_path(raw: str, roots) -> Path:
       p = (PKA_DIR / raw).resolve()
       rel = p.relative_to(PKA_DIR)                      # lève ValueError si hors racine
       if not any(rel == r or rel.is_relative_to(r) for r in roots):
           raise Validation(f"{raw} hors racines autorisées")
       return p
   ```
   C'est exactement le patron déjà éprouvé par `resolve_file_index_path` (`163-174`) et `ALLOWED_FILE_INDEX_ROOTS` (`134-139`), et par `serve_static` (`1835-1840`). **On réutilise une défense qui a fait ses preuves** au lieu d'en inventer une.

3. **Les paramètres `url` sont validés par schéma** (`^https?://`) et le binaire appelé reçoit l'URL comme argument positionnel — `pka-transcript` fait lui-même `yt-dlp`. Le risque résiduel (SSRF via `pka-search --fetch`) est hors périmètre : le Hub ne fetch pas, il délègue à un binaire qui fetch.

### 6.4 Correction des sept pathologies de §1.5

| # | Correction | Phase |
|---|---|---|
| P1 | `TTLCache(300)` sur `provider_balance_status()`. Le coût réseau n'est plus payé par le navigateur. | 3 |
| P2 | `TTLCache(30)` sur `m1_status()` + `{"stale": true}` si expiré. Idéal : sortir le ping du thread de requête (job `system.m1_probe` toutes les 30 s). | 3 |
| P3 | `/api/v1/health` O(1) (process, uptime, `db:ok`, `ttd:mtime`). `/api/v1/status` garde l'agrégat. `dashboardctl.sh` pointe sur `health`. | 1 |
| P4 | `Access-Control-Allow-Origin` supprimé par défaut ; réintroduit uniquement sur `/api/v1/travels/circuit.gpx|kml` (téléchargements externes) et sur `OPTIONS` préflight local. | 3 |
| P5 | Le token en query est **immédiatement échangé** contre un cookie puis redirigé (déjà fait, `1467-1474`) ; on ajoute la **rédaction** dans les logs : `?token=***`. | 0 |
| P6 | Les niveaux de permission (§6.1) remplacent `X-PKA-Dashboard` comme garde sémantique. L'en-tête reste accepté (CSRF), mais ce n'est plus la garde d'autorisation. | 1 |
| P7 | `RotatingFileHandler` (5 Mo × 3) ou `maxsize` via `logging` au lieu de `print`. | 3 |

La correction de **P5** doit être faite en **phase 0** : elle ne change aucun comportement et elle est triviale. Un token de dashboard dans un log en clair est une fuite silencieuse.

### 6.5 Mobile et accès distant

`docs/system/acces-mobile-dashboard-tailscale.md` existe et le tunnel est en place. Aujourd'hui, depuis le mobile, **toutes les écritures sont refusées** (`1710-1712`). Avec les 5 boutons, le cas d'usage « router mon inbox depuis le téléphone » est légitime mais risqué.

**Décision proposée** : en `read`, le mobile voit les actions et leur état, mais les boutons sont **désactivés avec une infobulle explicite** (`« écriture réservée au poste local »`) — pas masqués. Montrer ce qui existe mais n'est pas disponible est plus utile que de le cacher. L'ouverture à distance (`workspace` depuis un token) reste une décision ultérieure, hors périmètre de cette spec.

---

## 7. Plan de migration progressif

**Contrainte absolue** : le Hub tourne en permanence via launchd (`com.jchytech.pka-dashboard`, `bin/dashboardctl.sh:17`) et sert JC au quotidien. Chaque phase livre un état **fonctionnel et redéployable**, jamais un chantier ouvert.

**Garde-fou global — le harnais de non-régression par capture.** Avant la phase 0, on capture la réponse de chacune des 33 routes dans un fichier de référence :

```bash
./scripts/hub_snapshot.py --capture > tmp/contracts/base-2026-11-26.json
```

Puis, après chaque phase :
```bash
./scripts/hub_snapshot.py --diff tmp/contracts/base-2026-11-26.json
# exit 0 = aucun écart (hors champs explicitement autorisés à changer)
# exit 1 = régression → la phase n'est pas livrée
```

Le diff porte sur le **JSON normalisé** (`ok`, clés de premier niveau, types), pas sur les valeurs volatiles (`timestamp`, `modified`, `elapsed`). C'est ce qui permet de refactorer 1974 lignes en 8 modules sans casser un contrat — et c'est la première chose à écrire.

### Phase 0 — Socle et filet de sécurité (½ – 1 j)

| Tâche | Artefact | Vérification |
|---|---|---|
| Écrire `scripts/hub_snapshot.py` (capture + diff des 33 routes) | `scripts/hub_snapshot.py` | `--capture` produit 33 entrées ; rejouer `--diff` sur code inchangé → exit 0 |
| Extraire `ROUTES` / `LEGACY_ALIASES` dans `scripts/hub/router.py`, `do_GET`/`do_POST` deviennent 10 lignes de dispatch | `scripts/hub/router.py`, `scripts/dashboard_server.py` | `hub_snapshot --diff` → exit 0 (**zéro changement fonctionnel**) |
| Rédiger `?token=` dans `log_message` (correction P5) | `dashboard_server.py:1460-1461` | `grep -c 'token=' tmp/dashboard.log` après un unlock → 0 |
| Créer `scripts/hub/cache.py` (`TTLCache`) sans encore l'utiliser | `scripts/hub/cache.py` | tests unitaires basiques |
| Ajouter les tests de contrat à la CI (`bin/pka-gate` ou `.github/workflows`) | workflow | le job passe sur HEAD |

**Critère de sortie** : `hub_snapshot --diff` vide, `/hub.html` s'affiche normalement, `dashboardctl.sh restart && status` OK. **Aucune ligne de comportement n'a changé** — c'est le point le plus important de tout le plan.

### Phase 1 — Actions, jobs et self-service (4 – 6 j)

| Tâche | Artefact | Vérification |
|---|---|---|
| Écrire `docs/system/actions-catalogue.json` avec les 5 boutons + 3 actions déjà exposées (`model.launch`, `session.save`, les 6 tools live) | JSON | `python3 -m json.tool` ; validation de schéma |
| Implémenter `scripts/hub/actions.py` : chargement, validation de params, `resolve_argv()`, `permission` | module | tests unitaires sur `resolve_argv` (jamais de `shell=True`) |
| Implémenter `scripts/hub/jobs.py` + tables `hub_actions`, `hub_route_hits` | module + migration SQL | un job `sleep 2` soumis → `state=done` ; timeout → `state=timeout` |
| Exposer `GET /api/v1/actions`, `POST /api/v1/actions/{id}`, `GET /api/v1/jobs`, `GET /api/v1/jobs/{id}` | routes | appels curl documentés dans la spec de test |
| Exposer `GET /api/v1/search?scope=file,wiki` | route | recherche `harnais` → résultats file + wiki |
| Réimplémenter `run_live_tool` (`1437-1454`) comme **adaptateur** vers le catalogue : `/api/live/tool` reste servi mais délègue | `dashboard_server.py` | `dobby-live.html` fonctionne sans modification |
| Re-router `/save` et `/api/save` vers `session.save` | alias | `POST /save` → `200 {mode:"terminal"}` |
| `GET /api/v1/health` O(1) + `GET /api/v1/status` (ex-`health`) ; `/api/health` aliasé | route | `time curl /api/v1/health` < 50 ms ; `dashboardctl.sh` toujours vert |
| Baseline des permissions : `permission_for()`, appliquée à `read`/`workspace`/`local` | `scripts/hub/auth.py` | depuis un client non-loopback, `POST /api/v1/actions/doc.print` → 403 |

**Critère de sortie** : les 5 boutons sont déclenchables en `curl` ; `hub_snapshot --diff` vide pour les 33 routes legacy ; aucun process orphelin après un timeout.

### Phase 2 — Unification du routage (2 – 3 j)

| Tâche | Artefact | Vérification |
|---|---|---|
| Renommer `MODELS` → `RUNTIMES` + ajouter `serves[]` | `scripts/hub/routing.py` | les invariants de §5.3 passent (ou échouent **explicitement** sur les 3 trous connus) |
| Combler les 3 trous : `gpt-6.1-sol`, `kimi-k3`, `capability: embedding` sur `mxbai-embed-large` | `models-routing.json` | invariants verts |
| Implémenter `resolve_route()` (§5.4) | `scripts/hub/routing.py` | tests : égalité → tie-break ; provider sans clé → rejet motivé ; `local_only` → aucun cloud |
| `pka_model_router.py` devient un wrapper de `resolve_route()` | script | `python3 scripts/pka_model_router.py "..."` → sortie inchangée pour les 15 règles |
| Exposer `GET /api/v1/models` (jointure), `GET /api/v1/router`, `POST /api/v1/route` | routes | `/api/models` (legacy) reste aliasé et renvoie un sur-ensemble compatible |
| `POST /api/v1/launch/{runtime}` unifie les deux formes | route + alias | `hub.html:902` et `modeles.html:648` fonctionnent toutes les deux |

**Critère de sortie** : `GET /api/v1/router?task=<les 15 exemples du catalogue>` renvoie la règle attendue dans 15/15 cas ; les deux pages de lancement fonctionnent sans retouche.

### Phase 3 — Performance et durcissement (2 j)

| Tâche | Artefact | Vérification |
|---|---|---|
| `TTLCache` sur `providers` (300 s), `m1` (30 s), `status` (10 s), `kanban` (60 s — existe) | `cache.py` + domaines | `time curl /api/provider-balances` ×2 → 2ᵉ appel < 10 ms |
| Supprimer `Access-Control-Allow-Origin: *` par défaut (P4) | `send_bytes` | un `fetch` cross-origin échoue ; les pages Hub fonctionnent |
| `logging` + `RotatingFileHandler` (P7) | `dashboard_server.py` | `tmp/dashboard.log` plafonné |
| `m1_status()` hors du thread de requête (job périodique) ou cache + `stale` | `domains/status.py` | `/api/v1/m1` < 20 ms même M1 éteint |
| `dashboardctl.sh` cible `/api/v1/health` | `bin/dashboardctl.sh:47-55` | `restart` toujours < 6 s |

**Critère de sortie** : chargement de `harnais.html` < 500 ms à chaud ; aucun endpoint GET > 100 ms hors `travels`/`kanban` froid.

### Phase 4 — IHM (4 – 5 j)

| Tâche | Artefact | Vérification |
|---|---|---|
| `assets/pka-nav.js` + `assets/pka-api.js` (client fetch commun, `ok`/`error`/`stale`) | JS | les 9 pages partagent la nav |
| `harnais.html` : cockpit 4 quadrants + 5 boutons + flux d'activité ; `hub.html` → redirection | HTML | parité fonctionnelle avec `hub.html` (test manuel 12 points) |
| `actions.html` : catalogue filtrable par `nature`, `dry_run` par défaut | HTML | les 8 actions du catalogue s'affichent et s'exécutent |
| `inbox.html`, `systeme.html` | HTML | boutons actifs en local, désactivés + infobulle en `read` |
| `equipe.html` devient dynamique via `/api/v1/team` | HTML + route | le roster correspond à `team.db` |
| `kanban.html` inchangé fonctionnellement | — | `hub_snapshot` toujours vert |

**Critère de sortie** : JC peut faire son tour du matin (état, tâches, inbox, coûts, lancer un modèle) **sans ouvrir un terminal**.

### Phase 5 — Décommission et clôture (1 j)

| Tâche | Artefact | Vérification |
|---|---|---|
| Supprimer les routes legacy dont `hub_route_hits.hits` est resté à 0 sur 7 jours | `LEGACY_ALIASES` | `hub_snapshot --diff` après retrait → échec attendu **uniquement** sur les routes retirées, listées explicitement |
| Supprimer `ensure_plane_api_token()` (`918-929`), `scripts/pka_plane_adapter.py`, `seed_wildnexus_plane.py`, `bin/install_plane_autostart_launchd.sh` | suppression | `grep -ri plane scripts/ bin/` → ne reste que `mcp_plane_server.py` si JC le garde pour MCP |
| Mettre à jour `outils-index.md` (section « Kanban & Plane » → « Kanban TTD ») et `INDEX.md` (nouvelles pages) | docs | revue |
| `1.html`, `todo-jch.html` racine : supprimer le stub et le doublon cassé | suppression | `/1.html` → 404 JSON ; `/todo-jch.html` pointe vers `legacy/` |
| Ajouter les tables `hub_actions`/`hub_route_hits` au backup (`bin/pka-backup`) | script | un backup contient les 2 tables |

**Critère de sortie** : `grep` ne trouve plus de référence Plane dans le chemin du dashboard ; le snapshot de contrat est régénéré comme nouvelle référence.

### 7.1 Vue d'ensemble et dépendances

```
Phase 0 ──┬── Phase 1 ──┬── Phase 3 ── Phase 4 ── Phase 5
 (socle)  │  (actions)   │  (perf)     (IHM)      (clôture)
          └── Phase 2 ───┘
              (routage)
```

| Phase | Dépend de | Durée | Livre | Risque de rupture |
|---|---|---|---|---|
| 0 Socle | — | ½ – 1 j | table de routes + filet de non-régression | **nul** (refactor iso-comportement) |
| 1 Actions | 0 | 4 – 6 j | 5 boutons + jobs + permissions | faible (additif ; `/api/live/tool` et `/save` aliasés) |
| 2 Routage | 0 | 2 – 3 j | résolveur unique + `/api/v1/router` | faible (`MODELS` → `RUNTIMES` aliasé) |
| 3 Perf | 1 | 2 j | caches, CORS, logs | moyen (CORS : à tester page par page) |
| 4 IHM | 1, 2 | 4 – 5 j | cockpit 4 natures, 5 boutons visibles | moyen (`hub.html` → redirection) |
| 5 Clôture | 1–4 | 1 j | suppression legacy + Plane | faible (compteurs de hits comme filet) |

**Total : ~14 – 18 jours ouvrés** (≈ 3 semaines à temps partiel).

**Ordre non négociable** : `0 → (1 ‖ 2) → 3 → 4 → 5`. La phase 0 doit précéder tout refactor ; sans elle, on n'a aucun moyen de prouver qu'on n'a rien cassé. Les phases 1 et 2 sont parallélisables (fichiers disjoints). La phase 4 ne peut pas précéder la 1 : dessiner un bouton qui n'a pas d'endpoint est une impasse.

**Un point d'arrêt volontaire après la phase 1** : à ce moment, les 5 boutons existent en API. Si JC n'utilise pas les boutons en `curl`/script pendant une semaine, la phase 4 (l'IHM) est prématurée — c'est le meilleur test d'utilité disponible, et il est gratuit.

---

## 8. Risques et décisions ouvertes

### 8.1 Risques identifiés

| # | Risque | Pourquoi ça compte | Mitigation |
|---|---|---|---|
| R1 | **Le catalogue devient une seconde vérité** à côté de `catalogue-operations.md` | Deux listes qui divergent : le mal que cette spec veut éliminer | `catalogue-operations.md` devient un **document narratif généré** depuis le JSON (script `--render`), ou il est supprimé. Décision à trancher en phase 1. |
| R2 | **Refactor des 1974 lignes** casse un contrat non couvert | `hub_snapshot` ne couvre que les réponses ; les **effets de bord** (launch, save) ne sont pas capturables | Phase 0 ne touche pas aux handlers ; les actions restent testées manuellement. Un test d'intégration `osascript` mocké serait un plus. |
| R3 | **Jobs perdus au redémarrage** launchd | Un `pka-transcript` de 10 min interrompu à 9 min = travail perdu | Documenté (`JOB_LOST`). Mitigation optionnelle : reprendre les jobs `state=running` au boot en les marquant `interrupted`, sans les relancer (un transcript partiel est dans `00_INBOX`). |
| R4 | **Injection de commande** via un paramètre | Exécution arbitraire sur le Mac de JC | §6.3 : `argv` en liste, `shell=False`, validation par résolution de chemin. **Test unitaire obligatoire** sur `resolve_argv`. |
| R5 | **`pka-print` sur un mauvais fichier** imprime 200 pages sur l'EPSON | Coût papier réel, et l'imprimante est en réseau avec IP DHCP instable (`MEMORY.md:82`) | `dry_run: true` par défaut dans le catalogue + `confirm: true` + affichage du nombre de pages avant impression. |
| R6 | **Le mobile en `read` frustre** plus qu'il n'aide | JC attend peut-être de router depuis le téléphone | §6.5 : boutons visibles mais désactivés. Décision d'ouverture explicite à prendre après usage réel. |
| R7 | **`provider-balances` cache 300 s** affiche un solde périmé | Un solde à 0,00 € affiché « ok » pendant 5 min | `stale: true` + horodatage visible dans l'UI ; bouton « rafraîchir » qui force `?fresh=1` (rate-limité). |
| R8 | **Scope creep** : 65 actions d'un coup | La phase 1 livre 8 actions, pas 65. Le reste est un chantier permanent | Le catalogue est **ouvert** (on ajoute sans toucher au code) : c'est justement pour ça qu'il est déclaratif. Livrer 8, mesurer, continuer. |
| R9 | **Découpage en 8 modules** ajoute des imports et de la latence de démarrage | 30 ms de plus au boot, négligeable | Mesurer en phase 0 ; si > 200 ms, fusionner les petits domaines. |

### 8.2 Décisions à ratifier par JC

| # | Question | Recommandation de Forge |
|---|---|---|
| D1 | `hub.html` → `harnais.html` (renommage + redirection) ou garder `hub.html` ? | **Renommer.** Le nom doit dire ce que la chose est. La redirection protège les bookmarks. |
| D2 | `models-routing.json` reste la source unique, `MODELS` devient `RUNTIMES` ? | **Oui.** Le fichier le déclare déjà lui-même (« SOURCE UNIQUE »). |
| D3 | Combler les 3 trous de cohérence (ajouter `gpt-6.1-sol`, `kimi-k3`, `capability: embedding`) ? | **Oui**, sans quoi les invariants de §5.3 resteront violés. |
| D4 | `catalogue-operations.md` : généré depuis le JSON, ou supprimé ? | **Généré** (`--render`) : le Markdown reste lisible en revue, le JSON reste exécutable. Une seule source, deux vues. |
| D5 | `mcp_plane_server.py` : garder pour MCP ou supprimer avec le reste de Plane ? | **À trancher par Dobby** — hors périmètre Hub. La spec ne le supprime pas. |
| D6 | Ouverture des écritures au mobile (`workspace` depuis un token) ? | **Non pour l'instant.** `read` seul. Rouvrir après 2 semaines d'usage réel du Hub. |
| D7 | Nouvelle table `hub_actions` ou réutilisation de `memory_log` ? | **Nouvelle table.** Un journal d'exécution et un journal de mémoire n'ont pas le même cycle de vie ni la même rétention. |

### 8.3 Ce que cette spec ne fait pas

Pour éviter les malentendus :

- **Elle ne construit pas un runtime maison.** `docs/system/harnais-pka.md:44-51` identifie DeepSeek TUI comme le seul maillon non possédé ; cette spec **ne le remplace pas**. Elle rend le Hub capable de *piloter* les runtimes, pas de s'y substituer.
- **Elle n'implémente pas de RAG sémantique.** `mxbai-embed-large` est déclaré, mais `file_index` (SQLite FTS) suffit et fonctionne. Un RAG est un chantier séparé (`docs/system/fts5-sessions-design.md`).
- **Elle ne touche pas au kanban TTD.** La décision du 26/11 est appliquée et fonctionne (`pka_kanban_source.py` → `_all_kanban_cards` → `/api/kanban/*`). Seule réserve : 3 statuts canoniques inatteignables (§1.2), à traiter en phase 4 si JC le souhaite.
- **Elle ne couvre pas les watchers/automations** (`bin/pka-watch-*`, launchd). Ils restent hors Hub : ce sont des processus, pas des boutons.
- **Elle ne tranche pas la refonte visuelle.** `pka-theme.css` est conservé tel quel ; les 4 zones sont un découpage d'information, pas un nouveau design system.

---

## 9. Annexes

### 9.1 Exemples d'appels — les 5 boutons en `curl`

```bash
# 1. Router l'inbox (dry-run par défaut)
curl -s -X POST localhost:8787/api/v1/actions/inbox.route \
  -H 'Content-Type: application/json' -d '{"params":{"apply":false}}' | jq

# 2. Transcrire une vidéo
curl -s -X POST localhost:8787/api/v1/actions/inbox.transcript \
  -H 'Content-Type: application/json' \
  -d '{"params":{"url":"https://www.youtube.com/watch?v=XXXX","model":"small"}}' | jq -r .job_id

# 3. Imprimer (dry-run d'abord)
curl -s -X POST localhost:8787/api/v1/actions/doc.print \
  -H 'Content-Type: application/json' \
  -d '{"params":{"file":"TEAM_Inbox/2026-11-26_forge_architecture-harnais-dobby.md","dry_run":true}}' | jq

# 4. Rechercher (local d'abord, web sur demande explicite)
curl -s 'localhost:8787/api/v1/search?q=harnais&scope=file,wiki' | jq
curl -s 'localhost:8787/api/v1/search?q=deepseek+harness&scope=web' | jq

# 5. Sauvegarder la session (ouvre Terminal.app — local uniquement)
curl -s -X POST localhost:8787/api/v1/actions/session.save \
  -H 'Content-Type: application/json' -d '{"confirm":true}' | jq

# Suivi d'un job
curl -s localhost:8787/api/v1/jobs/$JOB_ID | jq '.data | {state, elapsed_s, stdout_tail}'
```

### 9.2 Table de correspondance rapide ancien → nouveau

| Ancien | Nouveau | Type |
|---|---|---|
| `/hub.html` | `/harnais.html` | page |
| `/modeles.html`, `/modeles` | `/routage.html`, `/routage` | page |
| `/organigramme.html`, `/organigramme` | `/equipe.html`, `/equipe` | page |
| `/dobby-live.html` | `/live.html` | page |
| *(nouvelles)* | `/actions.html`, `/inbox.html`, `/systeme.html`, `/memoire.html` | pages |
| `/api/health` | `/api/v1/status` (+ `/api/v1/health` nouveau, O(1)) | API |
| `/api/models` | `/api/v1/models` | API |
| `/api/provider-balances` | `/api/v1/providers` | API |
| `/api/file-index/*` | `/api/v1/files/*` | API |
| `/open` | `/api/v1/files/open` | API |
| `/api/kanban/filters` | `/api/v1/kanban/cards?meta=1` | API |
| `/api/decouvertes`, `/api/spots`, `/api/circuit*`, `/api/sleep`, `/api/place` | `/api/v1/travels/*` | API |
| `/api/realtime/call` | `/api/v1/live/call` | API |
| `/api/live/tool` | `/api/v1/actions/{id}` | API |
| `/launch/{m}`, `/api/launch/{m}` | `/api/v1/launch/{runtime}` | API |
| `/save`, `/api/save` | `/api/v1/actions/session.save` | API |
| `MODELS` (dict) | `RUNTIMES` (dict + `serves[]`) | code |
| `run_live_tool()` | `actions.run()` via catalogue | code |
| `pka_model_router.route()` | `routing.resolve_route()` | code |
| `ensure_plane_api_token()` | *(supprimé)* | code mort |

### 9.3 Références

| Document | Rôle |
|---|---|
| `scripts/dashboard_server.py` (1974 l.) | objet de la refonte |
| `scripts/pka_kanban_source.py` (123 l.) | source kanban TTD — **conservée telle quelle** |
| `scripts/pka_kanban_schema.py`, `pka_kanban_service.py` | validation et agrégation kanban — conservées |
| `docs/system/models-routing.json` (v2.0) | source unique du routage — **conservée, enrichie** |
| `scripts/pka_model_router.py` | devient un wrapper |
| `docs/system/catalogue-operations.md` (~65 ops) | base du futur `actions-catalogue.json` |
| `docs/system/harnais-pka.md` | les 4 natures — cadre conceptuel de §3.3 |
| `USER.md:54-58` | définition du harnais et des 4 natures |
| `AGENTS.md:67` | règle « scanner `bin/` avant de réinventer » — justifie les 5 boutons = 5 binaires |
| `MEMORY.md:18` | décision 26/11 (widget coût + 4 améliorations harnais) |
| `bin/dashboardctl.sh` (193 l.) | lancement/launchd/poll health — impacté par phase 1 et 3 |
| `bin/pka-route`, `pka-transcript`, `pka-print`, `pka-search`, `pka-save` | les 5 binaires self-service |

---

### 9.4 Convergence avec la veille Iris (2026-11-26)

`TEAM_Inbox/2026-11-26_iris_veille-harnais-dashboard.md` (332 l., veille concurrentielle sur les harnais) a été produite le même jour, indépendamment. **Les deux documents convergent sur les mêmes conclusions** — ce qui renforce la cible :

| Constat Iris | Traduction dans cette spec | Statut |
|---|---|---|
| « Boutons d'action rapide — les 3-5 gestes qu'on fait cent fois par jour » (§21) | les 5 boutons self-service de §4 | ✅ identique |
| « Galerie de 6-8 boutons = workflows déjà scriptés : analyse-transcript, veille, routage inbox, save session, impression » (§145) | le catalogue `actions-catalogue.json` (§4.2), avec `self_service: true` sur ces entrées | ✅ identique |
| « Panneau Blocks = catalogue **par catégories**, exécution via PrimaryActionBar » (§138) | `actions.html` filtrable par `nature` (§3.3) | ✅ identique |
| « Une page d'accueil de pilotage = **liste de tâches avec statut**, pas une zone de saisie » (§255) | le cockpit `harnais.html` = radar + flux d'activité, la saisie devient des boutons | ✅ identique |
| « La capacité n'est jamais découverte en fouillant un dossier : elle est **présentée** » (§225) | invariant `P3 · structure avant requête` (§3.1) | ✅ identique |
| « `/undo` de harnais : bouton "annuler la dernière action" ; PKA a déjà `revert_turn`, il faut l'exposer » (§106) | **absent de cette spec** | ⚠️ à ajouter |

**Le seul apport d'Iris que cette spec n'a pas** : un bouton **« annuler la dernière action »**. Il s'intègre sans changement de design — c'est une entrée de catalogue `system.undo` de `mode: inline`, qui consulte `hub_actions` (dernière ligne de la session) et rejoue l'inverse quand il existe : `inbox.route` → re-déplacer vers l'origine, `memory.capture` → retirer l'entrée, `files.write` → restaurer depuis le side-git snapshot (mécanisme `revert_turn` déjà présent dans le runtime de l'agent).

**Limite à assumer** : `doc.print` **n'est pas réversible**. Le catalogue doit donc déclarer un champ `reversible: true | false` par action, et l'UI ne propose « annuler » que sur les réversibles. C'est une ligne à ajouter au schéma de §4.2, et une raison de plus de faire de `hub_actions` (§4.5) la source de vérité de l'historique.

**Recommandation** : intégrer `system.undo` en **phase 1** (pas en phase 5). C'est l'action qui transforme un bouton en filet de sécurité — et sans elle, un bouton « router l'inbox » qui déplace 30 fichiers est une opération à sens unique.

---

*Spec technique — Forge 🦦, 2026-11-26. Compagnon de `docs/system/harnais-pka.md` (le cadre) et de `TEAM_Inbox/2026-11-26_iris_veille-harnais-dashboard.md` (le benchmark) : ce document est le plan de la **surface de contrôle**. À ratifier avant phase 1.*
