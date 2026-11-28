# Synthèse Dobby 🦉 — Hub JCH → Harnais Dobby
> Nouvelle structure & configuration — arbitrage des 4 experts.
> Date : 2026-11-26 · À ratifier par JC.
> Sources : Iris (veille web) · Forge (archi technique) · Vega (UX/IA) · Castor (schéma data) · `docs/system/harnais-pka.md` (cadre).

---

## 1. Le verdict en une phrase

Le Hub JCH n'est **pas cassé** — il est **de lecture**. Il *affiche* l'état, il ne *pilote* pas.
Le harnais Dobby sait faire ~65 opérations (`docs/system/catalogue-operations.md`) ; le Hub n'en expose ~10.
Le chantier : transformer un **dashboard de lecture** en **surface de pilotage**, en conservant le socle (serveur stdlib local-first, données à nous, harnais-agnostique).

**On ne construit pas un runtime maison.** Le runtime (DeepSeek TUI) reste le seul maillon emprunté. On rend le Hub capable de *piloter* les runtimes et les opérations, pas de s'y substituer.

---

## 2. Les 6 constats mesurés (croisés entre les 4 experts)

1. **3-4 listes de projets divergentes** : `hub.html` (10 cartes codées en dur) vs `INDEX.md` (8) vs `RESUME-PROJETS.md` (9) vs `TTD.md` (7 sections). → le kanban ne voit que **7 projets sur 10**.
2. **`TTD.md` se déclare « dérivé » mais aucun script ne le génère** (seulement des lecteurs). → la colonne « Terminé » du kanban est structurellement vide.
3. **5 fichiers se disent « source de vérité »** dans leur en-tête ; le matériel a jusqu'à **5 écrivains** pour un champ.
4. **Deux inbox, dont une morte** : `team.db.inbox` inactive depuis le 01/10, face à **107 livrables** dans `TEAM_Inbox/`.
5. **3 listes de State files divergentes** dans 3 scripts, avec 2 seuils CRITICAL différents (**14 j vs 30 j**).
6. **Accessibilité/cohérence UI** : contraste `--texte-mute` = 3.31:1 (échec WCAG), aucun `:focus-visible`, palette `:root` dupliquée (hub.html + pka-theme.css).

> Le point commun : **personne ne possède les champs**. Le problème n'est pas le stockage, c'est la *propriété* et la *génération* des données.

---

## 3. La nouvelle structure — 6 pages + 1 tiroir (surface)

Arbitrage Dobby : j'adopte la carte **opérateur** de Vega (6 pages), pas la carte développeur de Forge (9 pages). Les 9 pages de Forge se replient en onglets de `systeme.html`. Le moteur de Forge (couches + `/api/v1`) reste intact dessous.

```
PKA · Harnais Dobby                                   127.0.0.1:8787
│
├── ① harnais.html ..... COCKPIT (accueil) — 8 zones, « qu'est-ce qui m'attend ? »
│      └── tiroir lecteur markdown (on ne quitte jamais l'écran)
│
├── ② ma-file.html ..... MA FILE — ce qui attend JC (label en-attente-jch)
├── ③ travaux.html ..... TRAVAUX — tout le TTD par projet (ex-kanban.html)
├── ④ inbox.html ....... INBOX & LIVRABLES — atterrissage + triage
│
├── ⑤ systeme.html ..... SYSTÈME — 4 onglets (ancres deep-linkables)
│      ├── #agents ..... roster dynamique, tâches durables, automations, activité
│      ├── #modeles .... routage, santé M1, soldes providers
│      ├── #couts ...... 24h / 7j / 30j, par modèle, par script
│      └── #memoire .... States, dernier /save, dérive, fraîcheur
│
├── ⑥ actions.html ..... ATELIER — les ~65 opérations, filtrables par nature
│
└── Outils (rail bas) .. Découvertes · Dobby Live (voix) · Organigramme
```

**Mapping 4 natures → zones** (colonne vertébrale, reprise de `harnais-pka.md`) :

- **Ergonomique** → `harnais.html` (cockpit) + `live.html`
- **Fonctionnel** → `actions.html` (catalogue ~65 opérations) + `systeme#modeles` (routage)
- **Organisationnel** → `travaux.html` + `systeme#agents` + `systeme#memoire`
- **Structurel** → `inbox.html` (triage) + `systeme#memoire` (fraîcheur/anti-dérive) + cartes d'approbation `decision-gate`

**Le cockpit (①) — 8 zones**, qui répondent « où j'en suis, qu'est-ce qui m'attend » :

1. **Priorité du jour** — bandeau plafonné à **3 cartes** (jamais trente).
2. **Radar** — uniquement ce qui attend JC ou ce qui est cassé (zéro métrique de vanité).
3. **5 boutons self-service** (cf. §5).
4. **File d'approbations** — les `decision-gate` en attente (Approuver / Refuser / Modifier).
5. **Bandeau narré** — le fil d'exécution en cours (pattern Cowork).
6. **Panneau livrables** — les derniers livrables (au lieu d'aller dans `TEAM_Inbox/`).
7. **Santé harnais** — M1, providers, coûts du jour.
8. **Inbox** — ce qui est entré, à router.

**Règle de profondeur** : aucune page au-delà de 2 niveaux. Les onglets sont des **ancres**, pas des fichiers.

---

## 4. La nouvelle configuration — le moteur (couches + sources uniques)

### 4.1 Six couches (Forge)

```
L0 INTERFACE      JCH_Inbox/01_DASHBOARDS/*.html  (nav partagée injectée — fin des 8 copies)
L1 ROUTEUR HTTP   scripts/hub/router.py           (table déclarative, auth+permission en 1 point)
L2 DOMAINES       scripts/hub/domains/*.py        (kanban, inbox, files, memory, cost, models, travels…)
L3 ACTIONS        scripts/hub/actions.py          (catalogue déclaratif + jobs) ← lit actions-catalogue.json
L4 ROUTAGE        scripts/hub/routing.py          (résolveur unique) ← lit models-routing.json + llm_calls
L5 EXÉCUTION      scripts/hub/exec.py + journal.py (subprocess/osascript + audit → team.db table hub_actions)
```

Le domaine `travels` (~400 lignes) **reste tel quel** — il fonctionne, il n'appartient pas au harnais.

### 4.2 API — namespace `/api/v1` + table de routes déclarative

- Toute réponse : enveloppe `{ ok, data, stale, generated_at }` ; `/api/*` inconnu → **toujours JSON, jamais HTML**.
- Routes déclaratives `(méthode, regex) → handler + permission + cache_ttl` (fini la chaîne `if path ==` de 226 lignes).
- **Alias de compatibilité** générés (`/api/health` → `/api/v1/status`, etc.) avec en-tête `X-PKA-Deprecated`.
- **Jobs asynchrones** : `POST /api/v1/actions/{id}` → `202 + job_id` ; suivi `GET /api/v1/jobs/{id}`.
- **Permissions 4 niveaux** : `public` / `read` (mobile) / `workspace` (actions sur le repo) / `local` (subprocess/Terminal).

### 4.3 Trois sources uniques (l'anti-dérive)

| Fichier | Rôle | Remplace |
|---|---|---|
| `docs/system/actions-catalogue.json` | source unique des **actions** (id, params, permission, `dry_run` par défaut) | code en dur + `catalogue-operations.md` (devient rendu généré) |
| `docs/system/models-routing.json` | source unique du **routage modèles** (niveaux session/tâche/exécution) | `MODELS` dict → renommé `RUNTIMES` |
| `_local/schema/state-manifest.yaml` | registre unique des **States** (quel fichier = canonique, fraîcheur, écrivain) | 3 listes divergentes dans 3 scripts |

### 4.4 La règle d'or (Castor) : **« un champ = un seul écrivain »**

- `TTD.md` est **dérivé** → il faut le **générateur manquant** `scripts/pka_ttd_build.py` (aujourd'hui il est écrit à la main, personne ne le régénère).
- En-tête machine-readable `<!-- pka-state -->` par State file (canonique/derived, owner, threshold).
- `team.db.inbox` morte → **une seule inbox canonique** : `JCH_Inbox/00_INBOX/` (team.db.inbox = décommission ou alias).
- 11 invariants à coder en tests (ex : « TTD.md est le produit de pka_ttd_build, pas une source »).

---

## 5. Les 5 boutons self-service (cœur fonctionnel du harnais)

Chaque bouton = une entrée de `actions-catalogue.json`, `dry_run` **par défaut** (règle Flash), exécution en job visible :

1. **Router l'inbox** (`inbox.route`) — dry-run par défaut, puis routage vers destination.
2. **Transcrire** (`transcript`) — une vidéo/transcript → analyse + conseil.
3. **Imprimer** (`doc.print`) — nombre de pages affiché avant lancement (garde-fou papier).
4. **Rechercher** (`search`) — local (FTS `file_index` + wiki) d'abord, web sur demande explicite.
5. **Sauvegarder la session** (`session.save`) — ouvre Terminal (local uniquement).

---

## 6. Décisions à ratifier par JC (consolidées)

| # | Question | Recommandation Dobby |
|---|---|---|
| **A1** | Renommer `hub.html` → `harnais.html` (redirection conservée) ? | **Oui** — le nom dit ce que la chose est ; les bookmarks ne cassent pas. |
| **A2** | Carte opérateur **6 pages** (Vega) vs carte développeur **9 pages** (Forge) ? | **6 pages** — JC est un opérateur. Le moteur de Forge reste intact dessous. |
| **A3** | `actions-catalogue.json` source unique, `catalogue-operations.md` = rendu généré ? | **Oui** — une source, deux vues (JSON exécutable + Markdown lisible). |
| **A4** | `models-routing.json` source unique, `MODELS` → `RUNTIMES`, combler les 3 trous (gpt-6.1-sol, kimi-k3, capability:embedding) ? | **Oui** — sinon les invariants de routage restent violés. |
| **A5** | Écrire le générateur `pka_ttd_build.py` + `state-manifest.yaml` + en-têtes `<!-- pka-state -->` ? | **Oui, en P0** — c'est le préalable avant d'exposer les 5 boutons (sinon on expose des données fausses). |
| **A6** | Permissions : mobile en `read` seul, écritures fermées ? | **Oui** — `read` seul, rouvrir après 2 semaines d'usage réel. |
| **A7** | Nouvelle table `hub_actions` (journal d'exécution) vs réutiliser `memory_log` ? | **Nouvelle table** — cycles de vie et rétention différents. |

> **Décision D5 de Forge** (sort de `mcp_plane_server.py`) : hors périmètre Hub, à trancher à part.

---

## 7. Plan de migration (croisé Forge × Castor)

- **Phase 0 — Socle & filet (½–1 j)** : `scripts/hub_snapshot.py` (capture + diff des 33 routes) → extraire la table de routes → zéro changement fonctionnel. *Préalable : c'est ce qui rend tout refactor sans risque.*
- **P0 data (Castor, cette semaine)** : `state-manifest.yaml` + `pka_ttd_build.py` + en-têtes machine-readable + fix des 2 seuils CRITICAL (14 j / 30 j → 7 j unique).
- **Phase 1 — Actions & jobs (4–6 j)** : `actions-catalogue.json` (8 actions, pas 65) + `jobs.py` + `/api/v1/actions` + `/api/v1/search` + baseline permissions.
- **Phase 2 — Routage unifié (2–3 j)** : `MODELS` → `RUNTIMES`, résolveur 3 niveaux, cache providers (fix des 5+ appels réseau).
- **Phase 3-4 — IHM (4–5 j)** : `harnais.html` (cockpit 8 zones) + `ma-file`/`travaux`/`inbox`/`systeme`/`actions`, nav partagée, contrastes WCAG + `:focus-visible`.
- **Phase 5 — Décommission (1 j)** : retrait des aliases morts, `mcp_plane_server.py` (si tranché), `1.html`.

**Effort estimé** : ~3 semaines à temps partiel, additif d'abord (les 33 routes restent servies jusqu'à migration).

---

## 8. Livrables produits ce jour (TEAM_Inbox/)

- `2026-11-26_iris_veille-harnais-dashboard.md` — 10 patterns, 18 sources, priorisation P1/P2/P3.
- `2026-11-26_forge_architecture-harnais-dobby.md` — spec L0-L5, `/api/v1`, jobs, migration 6 phases, D1-D7.
- `2026-11-26_vega_ux-harnais-dobby.md` — IA 6 pages + cockpit 8 zones, 6 décisions design, mesures WCAG.
- `2026-11-26_castor_schema-harnais-dobby.md` — 13 entités + MCD, contrats, 11 invariants, P0/P1/P2.
- **Ce fichier** — la synthèse à ratifier.

*Synthèse Dobby 🦉 — 2026-11-26.*
