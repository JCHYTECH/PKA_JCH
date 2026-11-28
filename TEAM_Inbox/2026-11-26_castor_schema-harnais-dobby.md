# SCHÉMA — Couche de données & source de vérité unique du harnais Dobby

> **Castor 🦫** — Database & Systems Engineer (garde du schéma), PKA_JCH
> Date : 2026-11-26 · Statut : proposition de schéma cible, à arbitrer par JC
> Périmètre : la **couche de données** du harnais (natures STRUCTURELLE + ORGANISATIONNELLE
> au sens de `docs/system/harnais-pka.md` §2). Hors périmètre : routes HTTP et IHM
> (voir Forge, `TEAM_Inbox/2026-11-26_forge_architecture-harnais-dobby.md`) et veille
> interfaces (voir Iris, `TEAM_Inbox/2026-11-26_iris_veille-harnais-dashboard.md`).

---

## 0. Résumé exécutif

Le harnais Dobby n'a pas un problème de *stockage* : il a un problème de **propriété du champ**.
Onze sources décrivent le même état du monde, et **cinq déclarent être « la source de vérité »
dans leur propre en-tête** :

| Fichier | Ce qu'il déclare |
|---|---|
| `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/hardware-state.md:1` | « HARDWARE STATE — **Single Source of Truth** » |
| `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/lupo-materiel.md:3-4` | « **source de vérité unique** pour l'équipement du van » |
| `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/photo-materiel.md:3-4` | « **source de vérité unique** pour le matériel photo » |
| `docs/system/registre-achats.md:3-4` | « **Fichier central** des commandes et achats » |
| `docs/system/models-routing.json` | « SOURCE UNIQUE » (champ `note`, cf. Forge §1.3) |
| `JCH_Inbox/03_PROJECTS/TTD.md:2` | « **Fichier dérivé** » — mais **aucun script ne le génère** (§2.3) |

Le résultat est mesurable, pas théorique : **3 projets actifs sur 10 sont absents du TTD donc du
kanban** (`03_WILDNEXUS`, `10_FUTURE_INVEST`, `12_VENTE_OCCASION`) ; `etat-snapshot.md`, qui
proclame « Lire ce fichier au lieu des 18 fichiers State », date de **53 jours** ; la table
`team.db.inbox` n'a **rien reçu depuis le 2026-10-01** alors que 107 livrables existent dans
`TEAM_Inbox/` ; le coût LLM mesuré est de **0,021 $ sur 80 appels**, tous produits par un seul
script.

**Le principe que ce document installe : un champ = un seul écrivain.** La question n'est pas
« quel fichier est le plus complet » mais « **quel fichier a le droit d'écrire ce champ** ». Tout
le reste est une projection, marquée comme telle, avec un watermark vérifiable.

Trois artefacts portent la cible :

1. `_local/schema/state-manifest.yaml` — **registre unique** des sources (nature, propriétaire,
   seuil de fraîcheur, champs possédés). Remplace les **3 listes divergentes** codées en dur (§2.4).
2. `scripts/pka_ttd_build.py` — le générateur qui manque, pour que « dérivé » soit vrai.
3. Un **en-tête machine-readable normalisé** par fichier State (§3.9) : c'est le harnais
   *structurel* — la structure est déclarée **avant** d'interroger le LLM, pas déduite par lui.

---

## 1. Inventaire des sources de données du harnais

### 1.1 Légende

- **C** = canonique (seul écrivain légitime du champ ; édition humaine ou Dobby en session)
- **D** = dérivé (ne jamais éditer à la main ; régénérable à l'identique depuis ses sources)
- **E** = état externe (vérité terrain hors workspace : le matériel, l'API du provider, le FS)
- **Âge** = `2026-11-26 − last_updated` du header, ou mtime si pas de header.

### 1.2 Niveau 1 — état vivant (chargé au bootstrap, en entier)

| # | Source | Chemin | Format | N | Champs possédés (exclusifs) | Producteur | Âge |
|---|--------|--------|--------|---|------------------------------|-----------|-----|
| S01 | État projets | `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/etat-projets.md` | MD tables | **C** | `projet.statut`, `.blocage`, `.prochaine_etape`, `.specialistes` | Dobby (session) | 5 j |
| S02 | Priorités | `…/priorites-actives.md` | MD tables | **C** | `priorite.rang`, `.justification` (transverse seulement) | Dobby | 0 j |
| S03 | Décisions actives | `…/decisions-actives.md` | MD tables | **C** | `decision.statut`, `.options`, `.date`, `.arbitre` | Dobby | 0 j |
| S04 | Hardware détaillé | `…/hardware-state.md` | MD tables (12,8 Ko) | **C** | `achat.prix`, `.fournisseur`, `.statut_reception` — *scope contesté, §5.2* | Dobby | 0 j |
| S05 | Matériel van | `…/lupo-materiel.md` | MD tables | **C** | `equipement.*` (van) | Dobby | **13 j 🟡** |
| S06 | Matériel photo | `…/photo-materiel.md` | MD tables | **C** | `equipement.*` (photo) | Dobby | **13 j 🟡** |
| S07 | Risques | `…/risques-et-frottements.md` | MD tables | **C** | `risque.*` | Dobby | 0 j |
| S08 | Roadmap 90 j | `…/roadmap-90-jours.md` | MD | **C** | `jalon.*` horizon 90 j | Dobby | 0 j |
| S09 | Roadmap LT | `…/roadmap-long-terme.md` | MD | **C** | `jalon.*` horizon long | Dobby | **aucun header** ⚠️ |
| S10 | Décisions structurelles | `…/decisions-pka.md` | MD | **C** | `decision.structurelle` | Dobby | **29 j 🟠** |
| S11 | Matrice modèles | `…/matrice-modeles.md` | MD tables | **C** | `modele.cout_estime`, `.usage_recommande` | Dobby | 2 j |
| S12 | Registre prix | `…/registre-prix-canonique.md` | MD tables | **C** | `prix_marche.*` (+ date + source obligatoires) | Dobby | **19 j 🟠** |

### 1.3 Niveau 2 — sources primaires par projet

| # | Source | Chemin | Format | N | Champs possédés | Âge |
|---|--------|--------|--------|---|-----------------|-----|
| S13 | Thread files (8 racine + 3 imbriqués) | `JCH_Inbox/03_PROJECTS/*/thread-*.md` + `03_WILDNEXUS/{WILDNEXUS_DEVICE,NEXUS_ACOUSTIC,INSECTNET}/thread-*.md` | MD + bloc `## TTD — Pending` | **C** | `tache.*` (texte, prio, échéance/condition, owner), `projet.etat_courant`, `projet.decisions_cles` | 07/11 → 25/11 — **`thread-iot.md` : 15 j 🟠** |
| S14 | Registre d'achats | `docs/system/registre-achats.md` | MD table | **C** | `achat.ligne_comptable` (date, article, prix, vendeur, statut, ref inbox) | 0 j |

### 1.4 Niveau 3 — dérivés (jamais édités à la main)

| # | Source | Chemin | Format | N | Régénéré par | Âge / état |
|---|--------|--------|--------|---|--------------|-----------|
| D01 | TTD consolidé | `JCH_Inbox/03_PROJECTS/TTD.md` | MD, 53 lignes tâche | **D (déclaré)** — *de facto manuel* | `/save` par le LLM… **sans script** | 1 j |
| D02 | Kanban (cartes) | `GET /api/kanban/cards` ← `scripts/pka_kanban_source.py:73` | JSON (schéma `pka_kanban_schema.py:25-33`) | **D** | requête (cache TTL) | live |
| D03 | Kanban (résumé) | `GET /api/kanban/summary` ← `pka_kanban_service.build_summary` | JSON | **D** | requête | live |
| D04 | Kanban (HTML) | `JCH_Inbox/01_DASHBOARDS/kanban.html` | HTML+JS | **D** | lecture API au chargement | live |
| D05 | Snapshot d'état | `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/etat-snapshot.md` | MD | **D** | `pka_state_snapshot.py --write` (**jamais relancé**) | **53 j 🔴** |
| D06 | Contexte de bootstrap | `_local/bootstrap-context.md` | MD consolidé | **D** | `pka_bootstrap.py` (`bin/dobby.sh`) | à chaque lancement |
| D07 | Miroir roster | `TEAM/ROSTER.md` | MD | **D** | maintenu à la main ⚠️ | 2026-11-02 |
| D08 | Index des fichiers | `team.db.file_index` (4 831 lignes) | SQLite | **D** (du FS) | `pka_vault_maintenance.py` | 0 orphelin déclaré |
| D09 | Balances providers | `GET /api/provider-balances` | JSON (API distante) | **E/D** | requête live | live |
| D10 | Coût | `GET /api/cost` ← `team.db.llm_calls` | SQLite | **C visé, sous-alimenté** | scripts instrumentés | **4 j, 80 lignes** 🟠 |

### 1.5 Niveau 4 — base relationnelle et registres machine

| # | Source | Chemin | Format | N | Contenu mesuré (2026-11-26) |
|---|--------|--------|--------|---|------------------------------|
| S15 | Roster / agents | `team.db.members` | SQLite | **C** | 34 lignes · `responsibilities` 210 lignes |
| S16 | Inbox structurée | `team.db.inbox` | SQLite (CHECK status) | **C… abandonnée** | 17 lignes · **14 `pending`, la plus récente 2026-10-01** 🔴 |
| S17 | Connaissances | `team.db.knowledge` | SQLite | **C** | 55 lignes, dernière 2026-11-24 |
| S18 | Journal mémoire | `team.db.memory_log` | SQLite | **C** | 373 lignes (dont écritures `/save`) |
| S19 | Follow-ups | `team.db.follow_ups` | SQLite | **C** | 3 lignes |
| S20 | Coûts LLM | `team.db.llm_calls` | SQLite | **C visé** | 80 lignes, **un seul `script` = `pka_memory_review`**, total **0,021 $** 🔴 |
| S21 | Idées / buts / journal / skills | `team.db.{ideas 3, goals 0, journal 120, skills 40, user_model 29, retro_recommendations}` | SQLite | **C** | `goals` = **0 ligne** ⚠️ |
| S22 | Routage modèles | `docs/system/models-routing.json` | JSON (10 providers, 18 modèles, 15 règles) | **C** | déclaré « SOURCE UNIQUE » |
| S23 | Lanceurs/runtimes | `scripts/dashboard_server.py:75-132` (`MODELS`) | Python | **D** de fait | 8 clés — *runtimes*, pas modèles |
| S24 | Catalogue d'opérations | `docs/system/catalogue-operations.md` | MD (~65 ops) | **C** | généré 2026-11-24 |
| S25 | Manifeste harnais | `docs/system/harnais-pka.md` | MD | **C** | carte des 4 natures |

---

## 2. Constats mesurés (les preuves du §0)

### 2.1 Le kanban voit 7 projets sur 10 et perd un champ par ligne

```
$ python3 -c "from scripts.pka_kanban_source import load_cards; ..."
cards 53
Counter({'11_IOT': 14, '02_ARTEON': 13, '01_AI_IT_TOOLS': 11, '08_VETALYX': 7,
         '05_PHOTO_AI_JURY': 4, '07_TRAVELS': 3, '06_PHOTO_NATURE': 1})
Counter({'En validation': 24, 'En cours': 22, 'Termine': 5, 'En attente': 2})
Counter({'P2': 20, 'P1': 17, 'P0': 8, 'P3': 1, 'P4': 1, 'P6': 1, 'P7': 1,
         'P8': 1, 'P9': 1, 'P10': 1, 'À réception': 1})
```

Trois défauts structurels :

1. **Couverture** — `03_WILDNEXUS` (P0 engineering, 19 SOP + 16 ADR), `10_FUTURE_INVEST`
   (réactivé 21/11) et `12_VENTE_OCCASION` (thread du 07/11) n'apparaissent pas. Les sections de
   `TTD.md` sont `01, 02, 05, 06, 07, 08, 11` (`grep -n "^## " TTD.md`), alors que
   `03_PROJECTS/` contient 10 dossiers actifs.
2. **Grammaire à 3 champs, schéma à 2** — une ligne TTD est
   `- [ ] **P8 · M1 test aveugle · (JC + Dobby)** desc`. Le parseur
   (`pka_kanban_source.py:34-51`) ne garde que `priorité` et `owner` : **le champ du milieu
   (échéance ou condition : `2026-12-12`, `15/12`, `après 03:17`, `si nouvelle coupure USB`,
   `à réception`) est perdu**. Le kanban ne peut afficher aucune deadline.
3. **Priorité non contrainte** — `pka_kanban_schema.py:25-33` liste 7 champs requis mais aucune
   énumération de priorité : on récolte `P0…P10` **et** `À réception`. Idem statut :
   `En validation` (24 cartes) est une **heuristique** (`_JC_RE` matche `jc` dans `(JC + Dobby)`),
   pas une donnée.

### 2.2 Contradiction canonique ↔ canonique, aujourd'hui invisible

| Sujet | `TTD.md` (1 j) / `thread-iot.md` (15 j) | `hardware-state.md` (0 j) |
|---|---|---|
| RPi Home | « diagnostic physique… **non joignable au 10/11** » (ligne P0 JC) | « RPi Home ✅ raccordé (`192.168.129.57`, HA `:80`) » (section IT) |

Les deux fichiers sont canoniques, aucun ne cite l'autre, et **aucun outil ne les compare** :
`check_state_freshness.py` ne mesure que l'âge, pas la cohérence. Le seul détecteur existant
(`pka_state_snapshot.py:46-51`, listes de mots `NEG`/`POS`) produit du bruit : sur le snapshot du
2026-10-04, il signale 6 « contradictions » du type « *rpi* négatif dans 6 fichiers vs positif
dans 3 » — techniquement vrai, décisionnellement inutile, parce qu'il compare des **mots** et non
des **champs**.

### 2.3 « Dérivé » est un mensonge non implémenté

`TTD.md:2` affirme : « généré à chaque `/save` depuis les seuls blocs `TTD — Pending` des thread
files ». Mesures :

- `grep -rln TTD scripts/ bin/` → `pka_kanban_source.py` (lecture), `pka_bootstrap.py` (lecture),
  `pka_save.py` (… une seule occurrence, **dans un message d'avertissement** : « puis régénérer
  TTD.md », `pka_save.py:240`), `bin/dobby.sh`, `scripts/qwen.py`.
- **Aucun script n'écrit `TTD.md`.** La régénération est une action du LLM en fin de session.
  C'est le contraire d'un dérivé : c'est un **canonique déguisé**, avec les pannes silencieuses
  d'un dérivé (les 3 projets oubliés du §2.1).
- Conséquence secondaire : `thread-wildnexus.md:34` **possède** bien un bloc
  `## TTD — Pending`, mais en prose (« ### Ordre de reprise proposé ») → même consolidé, le
  parseur `_LINE_RE` n'y trouverait **0 tâche, sans erreur**. Le contrat de format n'est ni
  validé ni signalé.

### 2.4 Trois listes de State files divergentes, dans trois scripts

| Script | Ligne | Liste | Seuils |
|---|---|---|---|
| `scripts/check_state_freshness.py` | `24-33` | 8 fichiers (dont `matrice-modeles.md`, `docs/system/registre-achats.md`) + globs procurement | **WARN > 7 j, CRITICAL > 14 j** |
| `scripts/pka_state_snapshot.py` | `29-38` | 7 fichiers (dont `roadmap-long-terme.md`, **sans** `matrice-modeles.md`) | **WARN > 7 j, CRIT > 30 j** |
| `scripts/pka_bootstrap.py` | `47-58` | 8 fichiers (dont `photo-materiel.md`, `lupo-materiel.md`, **sans** `roadmap-long-terme.md`) | aucune |

Trois conséquences concrètes : `lupo-materiel.md` et `photo-materiel.md` sont **chargés à chaque
bootstrap** mais **jamais vérifiés en fraîcheur** (13 j aujourd'hui, invisibles) ;
`roadmap-long-terme.md` (sans header de date) est **vérifié mais jamais chargé** ;
`decisions-pka.md` (29 j, registre des décisions structurelles) n'est dans **aucune** des trois
listes.

### 2.5 Les dérivés qui ne sont jamais régénérés

- `etat-snapshot.md` : généré le **2026-10-04**, âge **53 j**, et il contient cette phrase :
  « Lire ce fichier au lieu des 18 fichiers State ». Un LLM qui la suit décide sur un état de fin
  septembre (IOT non booté, VETALYX pré-arbitrage). **C'est le risque le plus coûteux du lot** :
  un dérivé périmé n'est pas une gêne, c'est une source d'erreur qui a l'autorité d'un canonique.
- `TEAM/ROSTER.md` : miroir déclaré de `team.db.members` (34 lignes) mais maintenu à la main,
  daté 2026-11-02.
- `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/INDEX.md` : daté **2026-05-13**, il documente trois fichiers
  qui n'existent plus (`arbitrages-decisions.md`, `kpi-portefeuille.md`,
  `opportunites-a-suivre.md`) et ignore les 8 qui existent. 197 jours de dérive.

### 2.6 Deux inbox, dont une morte

| Implémentation | Artefact | Volume | Dernière activité |
|---|---|---|---|
| Fichiers | `TEAM_Inbox/*.md` | **107 fichiers** | 2026-11-26 (aujourd'hui) |
| Table | `team.db.inbox` | 17 lignes, **14 `pending`** | **2026-10-01** |

Le Hub expose `inbox_db_counts()` (`dashboard_server.py:723-736`) qui lit la **table morte** : le
dashboard affiche donc « 0 en cours / 0 livré / 0 rejeté » pendant que 107 livrables attendent
dans `TEAM_Inbox/`. Par ailleurs `JCH_Inbox/00_INBOX/` est un **troisième** sens du mot « inbox »
(Notes, SITES, web-clips, email_triage) : trois objets, un seul mot — défaut de nommage de
schéma, pas de code.

### 2.7 Le coût est une entité déclarée, non alimentée

`team.db.llm_calls` : 80 lignes, **un seul `script`** (`pka_memory_review`), **0,021 $ au total**,
dernier appel **2026-11-22**. `/api/cost` (fenêtres 24 h / 7 j / 30 j,
`dashboard_server.py:739-771`) affiche donc ~0 $ en permanence, alors que les sessions tournent
quotidiennement. `matrice-modeles.md:54-62` porte des **estimations** (~5–15 $/mois) : c'est
aujourd'hui la seule source de coût, et c'est une source *estimée*. Le schéma doit dire lequel des
deux est « le coût » — sinon le Hub affichera un chiffre faux avec l'autorité d'une mesure.

### 2.8 Le matériel a cinq écrivains pour un champ

`registre-achats.md` (ligne comptable : date, prix, vendeur, statut, ref inbox) ·
`hardware-state.md` (auto-déclaré SSOT, et qui **délègue** : « Vue opérationnelle canonique du
matériel Lupo : `lupo-materiel.md` ») · `lupo-materiel.md` (auto-déclaré « source de vérité
unique ») · `photo-materiel.md` (idem) · `registre-prix-canonique.md` (prix de marché, pas prix
d'achat). Cinq fichiers, cinq « vérités », et un même composant (Geekworm X1205, ZBDongle-E,
RPi 5) décrit dans au moins trois d'entre eux avec des états différents.

---

## 3. Schéma cible de l'état du harnais

### 3.1 Trois règles de conception

1. **Un champ, un écrivain** (*single-writer*). Un champ est possédé par une seule source ; les
   autres le **référencent** (`source_ref`) ou l'affichent, jamais ne l'écrivent.
2. **Le canonique est en texte, à plat, versionné** : Markdown dans le vault (States, thread
   files), JSON pour la configuration (`models-routing.json`, `state-manifest.yaml`), SQLite
   uniquement pour ce qui a besoin d'un index ou d'un compteur (`members`, `file_index`,
   `llm_calls`, `inbox`). Pas de base unique en V1 : le vault est déjà backup, diff et audit.
3. **Tout dérivé porte son watermark** (`generated_at`, `source_hash`, `generator`) et peut être
   supprimé puis reconstruit **sans perte**. Un fichier qui échoue à ce test n'est pas un dérivé :
   c'est un canonique qui s'ignore (cas actuel de `TTD.md`, §2.3).

### 3.2 Entités, identifiants, propriétaires

| Entité | ID stable | Canonique (seul écrivain) | Dérivés qui la lisent |
|---|---|---|---|
| **Projet** | `PRJ-<dossier>` → `PRJ-11_IOT` | `etat-projets.md` (statut/blocage/prochaine étape) + thread file (état détaillé) | `priorites-actives.md`, TTD, kanban, snapshot |
| **Tâche** | `TSK-<projet>-<hash8>` sur le texte | thread file, bloc `## TTD — Pending` | `TTD.md`, `/api/kanban/cards` |
| **Décision** | `DEC-<yyyy-mm-dd>-<slug>` | `decisions-actives.md` (en attente) · `decisions-pka.md` (structurelles tranchées) · thread file (décision projet) | snapshot, briefing |
| **Priorité** | `PRI-<yyyy-mm-dd>` = **un arbitrage daté**, pas un niveau | `priorites-actives.md`, **transverse seulement** | kanban : le `priority` d'une carte est `TSK.priorite`, jamais `PRI` |
| **Inbox / demande** | `INB-<yyyymmdd>-<agent>-<slug>` | **le fichier** `TEAM_Inbox/<date>_<agent>_<slug>.md` | `team.db.inbox` (miroir), Hub |
| **Modèle** | `MDL-deepseek-v4-pro` | `models-routing.json#models` | `matrice-modeles.md` (projection), `RUNTIMES` |
| **Provider** | `PRV-<id>` | `models-routing.json#providers` | routage |
| **Runtime** | `RT-<id>` | `MODELS` de `dashboard_server.py:75-132` → renommé `RUNTIMES` (Forge §5.3) | Hub `/modeles` |
| **Agent** | `AGT-<nom>` | `team.db.members` + persona `TEAM/<nom>.md` | `ROSTER.md` (miroir), kanban `owner` |
| **Appel LLM** | `CALL-<id>` | `team.db.llm_calls` (**mesure**) | `/api/cost` |
| **Estimation de coût** | — | `matrice-modeles.md:54-62` (**estimation**, jamais présentée comme mesure) | — |
| **Matériel** | `HW-<slug>` | ligne comptable : `registre-achats.md` ; inventaire opérationnel : `lupo-materiel.md` / `photo-materiel.md` | `hardware-state.md` (projection d'achat) |
| **Prix de marché** | — | `registre-prix-canonique.md` (date + URL obligatoires) | — |
| **Source / fraîcheur** | `SRC-<id>` | `_local/schema/state-manifest.yaml` (**nouveau**) | tous les vérificateurs |

### 3.3 Relations (MCD)

```
                     ┌────────────────────┐
                     │  SRC (manifest)    │  nature C/D, owner, seuil, champs possédés
                     └─────────┬──────────┘
                               │ décrit
      ┌────────────────────────┼─────────────────────────────┐
      ▼                        ▼                             ▼
 ┌──────────┐  1     n  ┌────────────┐  n     1   ┌──────────────┐
 │  PROJET  │──────────│   TÂCHE    │────────────│    AGENT     │
 │  PRJ-…   │          │   TSK-…    │  owner[]   │    AGT-…     │
 └────┬─────┘          └─────┬──────┘            └──────┬───────┘
      │ 1                    │ n (source)                 │ n (mesure)
      │ n                    ▼                            ▼
 ┌──────────┐        ┌────────────────┐            ┌──────────────┐
 │ DÉCISION │        │  TTD  (dérivé) │            │  APPEL LLM   │
 │  DEC-…   │        │  KANBAN (dér.) │            │   CALL-…     │
 └──────────┘        └────────────────┘            └──────┬───────┘
      │ 1                                                  │ n
      │ n                                                  │ 1
      ▼                                                    ▼
 ┌──────────┐        ┌────────────────┐            ┌──────────────┐
 │ PRIORITÉ │        │ INBOX/DEMANDE  │            │ MODÈLE/PROV  │
 │  PRI-…   │        │     INB-…      │            │ MDL- / PRV-  │
 └──────────┘        └───────┬────────┘            └──────┬───────┘
                             │ n                          │ 1
                             ▼                            ▼
                     ┌────────────────┐            ┌──────────────┐
                     │   MATÉRIEL     │            │   RUNTIME    │
                     │     HW-…       │            │     RT-…     │
                     └───────┬────────┘            └──────────────┘
                             │ 1
                             ▼
                     ┌────────────────┐
                     │  PRIX MARCHÉ   │  (registre-prix-canonique : date + source)
                     └────────────────┘
```

Cardinalités : un **projet** a 0..n tâches et 0..n décisions ; une **tâche** a 1..n owners
(`Dobby`, `JC`, `Forge`…) ; un **agent** est owner de 0..n tâches et de 0..n appels LLM ; un
**appel LLM** référence 1 modèle ; un **modèle** est servi par 1..n runtimes ; un **matériel** a
0..1 ligne d'achat et 0..n prix de marché (historique daté).

### 3.4 Entité PROJET — champs

| Champ | Type | Propriétaire | Règle |
|---|---|---|---|
| `id` | `PRJ-<dossier>` | `etat-projets.md` | doit correspondre à un dossier de `03_PROJECTS/` (**INV-1**) |
| `nom` | texte | `etat-projets.md` | — |
| `statut` | enum `P0 · P1 · reactive · gele · archive` | `etat-projets.md` | remplace les emojis 🔴🟢⚪🔶 qui sont aujourd'hui les seuls porteurs de la donnée |
| `sante` | enum `actif · ralenti · bloque · veille` | thread file | agrège les axes du thread |
| `blocage` | texte court | `etat-projets.md` | 1 ligne max, sinon lien vers un `DEC-…` |
| `prochaine_etape` | texte | `etat-projets.md` | doit citer un `TSK-…` ou un `DEC-…` (**INV-2**) |
| `specialistes[]` | `AGT-…` | `etat-projets.md` | doivent exister dans `team.db.members` (**INV-3**) |
| `thread_file` | chemin | `state-manifest.yaml` | obligatoire dès qu'un projet a des tâches (**INV-4**) |
| `deadline` | date | `etat-projets.md` | seule source de « deadline dure » |

### 3.5 Entité TÂCHE — champs (et grammaire de ligne à figer)

Le format actuel a **3 champs** et le schéma n'en conserve que 2. Cible :

```
- [ ] **P1 · <échéance|condition|—> · (Owner[ + Owner])** description
```

| Champ | Position | Exemple | Contrainte |
|---|---|---|---|
| `done` | `[ ]` / `[x]` | `[ ]` | — |
| `priorite` | champ 1 | `P1` | **enum `P0…P3` + `P?`** — `P6…P10` et `À réception` sont des anomalies à migrer (**INV-5**) |
| `echeance_ou_condition` | champ 2 | `2026-12-12` · `15/12` · `—` · `après 03:17` · `si nouvelle coupure USB` | date ISO **ou** `—` **ou** condition préfixée `si `/`après `/`avant ` (**INV-6**) |
| `owners[]` | parenthèses | `(JC + Dobby)` | séparateur `+` ; chaque nom doit exister dans `members` (**INV-7**) |
| `description` | après `**` | texte | 1 ligne, impératif, ≤ 300 caractères |
| `projet` | contexte | déduit du bloc `## <dossier>` | — |
| `statut` | — | **explicite** : `ouvert · en_cours · en_attente · fait · abandonne` | **ne doit plus être déduit de l'owner** (fin de l'heuristique `_JC_RE`, `pka_kanban_source.py:50`) |
| `bloque_par` | optionnel | `INB-…` / `DEC-…` / texte | remplace la détection par mots-clés (`_BLOCKED_HINTS`, `pka_kanban_source.py:26-29`) |

### 3.6 Entités DÉCISION et PRIORITÉ

**Décision** (`DEC-…`) — champs : `date`, `sujet`, `contexte` (pourquoi maintenant), `options[]`
(A/B/C), `arbitre` (JC par défaut), `statut` (`en_attente · tranchee · abandonnee · supersedee`),
`date_arbitrage`, `source_ref` (le livrable qui motive), `projets[]`.

Cycle de vie (aujourd'hui purement manuel — la dérive VETALYX de ~9 jours corrigée le 26/11 en
est la preuve) : une décision `en_attente` **doit** figurer dans `decisions-actives.md` ; dès
qu'elle est `tranchee`, elle migre en « Décisions antérieures » **dans la même passe** que la mise
à jour du thread file, avec `date_arbitrage` renseignée. Une décision sans `date_arbitrage` est
`en_attente` par définition — c'est une contrainte, pas une convention.

**Priorité** (`PRI-…`) — c'est un **arbitrage daté** : `date`, `projets[]` ordonnés,
`justification`, `deadline_porteuse`. Le fichier `priorites-actives.md` porte déjà la bonne règle
en pied de page (« Si une priorité n'influence plus l'arbitrage, elle retourne dans le projet ») :
c'est exactement `PRI ⊂ {projets transverses}`. Le **niveau** d'une tâche (`P0…P3`) n'est pas une
priorité au sens de cette entité — confondre les deux est ce qui produit les `P6…P10` du §2.1.

### 3.7 Entités MODÈLE / PROVIDER / RUNTIME / AGENT / COÛT

| Entité | Champs minimaux | Point d'attention |
|---|---|---|
| `MDL-…` | `id`, `provider`, `label`, `context`, `cout_in`, `cout_out`, `tags[]`, `role` | `models-routing.json` est déjà le bon objet (10 providers, 18 modèles, 15 règles) — **ne pas dupliquer** dans `matrice-modeles.md`, qui devient une projection « guide de choix » |
| `PRV-…` | `id`, `endpoint`, `cle_ref` (jamais la clé en clair), `sante` | la santé est une donnée **live** (`/api/provider-balances`), jamais un State |
| `RT-…` | `id`, `label`, `command`, `serves[]` (→ `MDL`) | la jointure `serves[]` est le correctif proposé par Forge §5.3 |
| `AGT-…` | `id`, `nom`, `animal`, `role`, `status`, `persona_path`, `tables_owned[]` | source = `team.db.members` (34 lignes) ; `ROSTER.md` = miroir généré |
| `CALL-…` | `ts`, `script`, `project`, `model`, `tokens_in/out`, `cost_usd`, `latency_ms`, `success` | **à instrumenter** (80 lignes = 1 seul script) ; sans ça l'entité coût n'existe pas |
| `EST-COUT` | modèle, usage, fourchette mensuelle | `matrice-modeles.md` ; toute restitution doit porter l'étiquette **estimation** |

### 3.8 Entités INBOX et MATÉRIEL

**Inbox** — un seul sens par contexte, et le **fichier** est canonique : `INB-…` =
`TEAM_Inbox/<date>_<agent>_<slug>.md`, avec front-matter `de`, `pour`, `statut`, `projet`,
`livrable_de`. `team.db.inbox` devient un **miroir** alimenté par `pka_vault_maintenance` — ou
disparaît. `JCH_Inbox/00_INBOX/` n'est **pas** une inbox de demandes : c'est un **sas
d'ingestion** (mail, clips, notes) → à déclarer `kind: intake` dans le manifeste pour tuer
l'homonymie.

**Matériel** — découpage en trois propriétaires **disjoints**, ce qui supprime le conflit du §2.8 :

| Champ | Propriétaire unique | Exemple |
|---|---|---|
| `achat.*` (date, prix payé, vendeur, statut réception, ref justificatif) | `docs/system/registre-achats.md` | « RPi 5 4GB, 132,09 €, Amazon, reçu, 2026-06-10 » |
| `equipement.*` (dans quel ensemble, état opérationnel, IP, port) | `lupo-materiel.md` (van) · `photo-materiel.md` (photo) | « ZBDongle-E Lupo : port `3-2`, opérationnel » |
| `prix_marche.*` (prix neuf aujourd'hui) | `registre-prix-canonique.md` | « microSD 256 Go ≈ 89 €, idealo, 2026-07-13 » |

`hardware-state.md` ne possède alors **plus aucun champ** : il devient une **projection** « où en
est chaque projet côté matériel » (ou il est absorbé dans `registre-achats.md` + `lupo-materiel.md`).
C'est l'arbitrage le plus visible à trancher par JC (§6, D3) — mais le schéma, lui, ne peut pas
rester à cinq propriétaires.

### 3.9 En-tête machine-readable normalisé (la brique « structurelle »)

Chaque fichier du manifeste porte un bloc de tête fixe, **parsable sans LLM** :

```markdown
<!-- pka-state
id: S01
kind: state                # state | derived | registry | intake
owner: dobby               # seul autorisé à écrire
scope: [projet.statut, projet.blocage, projet.prochaine_etape]
last_updated: 2026-11-21
revision: 12
freshness_max_days: 7
derived_from: []           # vide = canonique
-->
```

Pour un dérivé, le bloc porte en plus `derived_from: [S13, S01]`, `source_hash: sha256:…` (hash
des sources concaténées), `generated_at` et `generator: pka_ttd_build/1.0`. Le vérificateur
recalcule le hash : **différent = fichier périmé, point**. C'est la différence entre « un humain
espère que c'est à jour » et « le système sait que ce n'est pas à jour ».

### 3.10 Mapping existant → cible (ce qui bouge, ce qui reste)

| Aujourd'hui | Cible | Action |
|---|---|---|
| `TTD.md` « dérivé » maintenu par le LLM | dérivé réellement généré | **écrire `scripts/pka_ttd_build.py`** (§6 P0-2) |
| 3 listes de State files en dur | `_local/schema/state-manifest.yaml` | **créer le manifeste**, les 3 scripts le lisent (§6 P0-1) |
| `etat-snapshot.md` (53 j) | dérivé régénéré au `/save` | soit le rebrancher, soit le **supprimer** (un dérivé mort est un piège) |
| `team.db.inbox` (morte) | miroir de `TEAM_Inbox/` | vider les 14 `pending` obsolètes, brancher le miroir, ou archiver la table |
| `llm_calls` (1 script) | instrumenté dans `model_client.py` / `or_route.py` / `pka_model_router.py` | sinon retirer `/api/cost` du Hub plutôt que d'afficher 0 $ |
| `hardware-state.md` SSOT | projection sans champ propre | migration en 1 passe (§6 P1-5) |
| `matrice-modeles.md` (modèles + coûts + guide) | projection de `models-routing.json` | ne garder que le **guide de choix** et les estimations |
| `decisions-pka.md` (29 j, non vérifié) | canonique vérifié | l'ajouter au manifeste (`freshness_max_days: 30`) |
| `INDEX.md` (197 j) | index généré | générer ou supprimer |

---

## 4. Contrats de données

### 4.1 Le contrat central : qui fait foi pour quoi

Pour chaque question qu'un humain ou un LLM pose au harnais, **un seul** fichier a le droit de
répondre. C'est la table à mettre dans le prompt du Hub.

| Question | Fait foi | Ne PAS consulter | Péremption |
|---|---|---|---|
| « Où en est le projet X ? » | `etat-projets.md` (statut/blocage/prochaine étape) + `thread-X.md` (détail) | `MEMORY.md`, `etat-snapshot.md`, `TTD.md` | 7 j |
| « Qu'est-ce que je dois faire maintenant ? » | `priorites-actives.md` (ordre transverse) puis `TSK.priorite` du kanban | `roadmap-90-jours.md` (horizon, pas exécution) | 7 j |
| « Quelles décisions attendent JC ? » | `decisions-actives.md` (statut `en_attente`) | `MEMORY.md`, thread files | 7 j |
| « Qu'est-ce qui a été décidé et pourquoi ? » | `decisions-actives.md` § « Décisions antérieures » + `decisions-pka.md` | `MEMORY.md` (chronologie, pas état) | 7 / 30 j |
| « Quelle est la liste exhaustive des tâches ? » | **thread files** (`## TTD — Pending`) — jamais `TTD.md` | — | 7 j par thread |
| « Quel est l'état du kanban ? » | `/api/kanban/cards` (projection, jamais édité) | `TTD.md` à la main | live |
| « Où est le matériel / l'ai-je reçu ? » | `registre-achats.md` (achat) + `lupo-materiel.md` / `photo-materiel.md` (inventaire) | `hardware-state.md` | 7 j |
| « Combien ça coûte / ça vaut ? » | `registre-prix-canonique.md` (marché, daté) · `registre-achats.md` (payé) | `MEMORY.md` | 30 j + date par ligne |
| « Quel modèle pour cette tâche ? » | `models-routing.json` | `matrice-modeles.md`, `MODELS`, `MEMORY.md` | 14 j |
| « Combien ai-je dépensé en LLM ? » | `team.db.llm_calls` (**mesure**) — à défaut, dire « non mesuré » | `matrice-modeles.md` (estimation) | live |
| « Qui fait quoi dans l'équipe ? » | `team.db.members` + `responsibilities` | `ROSTER.md` (miroir) | trimestriel |
| « Quelle est la prochaine action de la session ? » | `_local/bootstrap-context.md` (assemblé dans l'ordre canonique) | — | à chaque lancement |

### 4.2 Qui régénère quoi (matrice de production)

| Dérivé | Déclencheur | Générateur | Sources lues | Watermark obligatoire |
|---|---|---|---|---|
| `TTD.md` | `/save` **et** à la demande (`pka-ttd build`) | `scripts/pka_ttd_build.py` **(à créer)** | manifeste → thread files | `source_hash`, `generated_at` |
| `/api/kanban/cards` | requête HTTP | `pka_kanban_source.load_cards()` | `TTD.md` | cache TTL (déjà) |
| `/api/kanban/summary` | requête HTTP | `pka_kanban_service.build_summary()` | cartes | — |
| `etat-snapshot.md` | `/save` | `pka_state_snapshot.py --write` | States + `team.db` | `generated_at` + **âge affiché** |
| `_local/bootstrap-context.md` | lancement `bin/dobby.sh` | `pka_bootstrap.py` | manifeste (ordre canonique) | horodatage (déjà) |
| `ROSTER.md` | migration `members` | à écrire | `team.db.members` | `source_hash` |
| `team.db.file_index` | `pka-vault-maintenance` | existant | FS | `indexed_on` (déjà) |
| `team.db.inbox` (miroir) | après écriture d'un `TEAM_Inbox/*.md` | à écrire | FS | — |
| `INDEX.md` (04_PILOTAGE) | à la demande | à écrire | FS du dossier | `generated_at` |

### 4.3 Règles d'écriture (les 6 commandements du harnais)

1. **On n'écrit jamais dans un dérivé.** Si un dérivé est faux, on corrige la source et on
   régénère. (Corollaire : `TTD.md` ne doit **plus jamais** être édité à la main — ce qui suppose
   d'écrire le générateur d'abord.)
2. **Une session qui touche un projet met à jour, dans la même passe** : le thread file (TTD +
   état + décisions), puis `etat-projets.md` si le statut change, puis `decisions-actives.md` si
   un arbitrage tombe. Trois fichiers, un seul geste — c'est le point de rupture actuel (§2.5).
3. **Un chiffre (prix, coût, date d'échéance) n'est jamais écrit de mémoire** : il est copié d'un
   registre, avec sa date et sa source (règle déjà présente dans `registre-prix-canonique.md:3`).
4. **Un état de matériel ne se déduit pas** : pas dans `registre-achats.md` / `lupo-materiel.md`
   → on demande à JC (règle déjà présente dans `hardware-state.md:4`).
5. **`MEMORY.md` est un journal, pas un état.** Il ne fait foi pour rien (§4.1) ; il raconte.
6. **Tout ajout de fichier State passe par le manifeste**, sinon il n'est ni vérifié ni chargé —
   c'est précisément la faille des §2.4 / §2.5.

### 4.4 Invariants vérifiables (à coder comme tests)

| ID | Invariant | Détection |
|---|---|---|
| INV-1 | `PRJ-…` de `etat-projets.md` = dossier de `03_PROJECTS/` | diff des deux ensembles |
| INV-2 | `prochaine_etape` cite un `TSK-…` ou un `DEC-…` | regex |
| INV-3 | `specialistes[]` ⊂ `team.db.members` | jointure |
| INV-4 | tout projet avec ≥ 1 tâche a un `thread_file` déclaré | manifeste × TTD |
| INV-5 | `priorite ∈ {P0,P1,P2,P3,P?}` | regex ligne TTD |
| INV-6 | champ 2 = date ISO, `—`, ou condition préfixée | regex ligne TTD |
| INV-7 | `owners[]` ⊂ `team.db.members` ∪ `{JC, JCH, Notaire, veille, …}` | jointure + liste blanche |
| INV-8 | tout `derived_from` existe et son hash correspond | recalcul sha256 |
| INV-9 | aucune décision `en_attente` sans ligne dans `decisions-actives.md` | jointure DEC |
| INV-10 | aucun `equipement.*` sans `achat.*` correspondant (et inversement) | jointure matériel |
| INV-11 | zéro `State` chargé au bootstrap absent du manifeste, et inversement | ensembliste |

---

## 5. Règles de fraîcheur et anti-dérive

### 5.1 Alignement sur la décision du 2026-11-26

La décision « Geler Plane comme source kanban » (`decisions-actives.md:118`) contient déjà le
garde-fou : « `warn_stale_states`, States > 7 j signalés ». Le mécanisme existe
(`pka_save.py:208-240` → `check_state_freshness.py --json`), il est correct dans son principe et
**insuffisant dans son périmètre**. Trois écarts, tous mesurés :

1. **Il ne couvre pas les dérivés.** `TTD.md`, `etat-snapshot.md`, `ROSTER.md`, `INDEX.md` ne sont
   dans aucune liste → un dérivé peut pourrir 53 jours sans un mot (§2.5).
2. **Il ne couvre pas tous les canoniques chargés.** `lupo-materiel.md`, `photo-materiel.md`,
   `decisions-pka.md` sont invisibles (§2.4).
3. **Il ne détecte pas la contradiction**, seulement l'âge (§2.2) — alors que c'est la
   contradiction qui coûte cher, pas la vieillesse en soi.

**Règle retenue (V1)** : les **4 States chauds** restent à **7 jours** (conforme à la décision
26/11) ; les autres seuils sont **explicites dans le manifeste**, par fichier, jamais codés en dur
dans un script.

### 5.2 Seuils par classe de source (dans `state-manifest.yaml`)

| Classe | `freshness_max_days` | Sources | Justification |
|---|---|---|---|
| **CHAUD** | **7** | `etat-projets.md`, `priorites-actives.md`, `decisions-actives.md`, `hardware-state.md`, **`TTD.md`**, thread files | ce qui pilote une décision dans la semaine |
| **TIÈDE** | **14** | `roadmap-90-jours.md`, `matrice-modeles.md`, `lupo-materiel.md`, `photo-materiel.md`, `registre-achats.md`, `models-routing.json` | dérive lente, coût faible |
| **FROID** | **30** | `decisions-pka.md`, `roadmap-long-terme.md`, `registre-prix-canonique.md`, `ROSTER.md`, `INDEX.md` | référence |
| **LIVE** | 0 (jamais jugé sur l'âge) | `/api/*`, `llm_calls`, `provider-balances`, `file_index` | la fraîcheur est celle de la requête |
| **INTAKE** | n/a | `JCH_Inbox/00_INBOX/` | sas, pas un état |

Niveaux de sortie, unifiés : `OK` (≤ seuil) · `WARN` (> seuil) · `CRITICAL` (> 2 × seuil). Cela
supprime la divergence 14 j / 30 j des deux scripts actuels.

### 5.3 Détecter un State périmé — 4 tests indépendants

| Test | Ce qu'il attrape | Implémentation |
|---|---|---|
| **T1 · Âge déclaré** | la simple vieillesse | `last_updated` du header vs `freshness_max_days` (existant, à généraliser) |
| **T2 · Âge réel des sources** | le header menti ou oublié | si `mtime > last_updated + 1 j` → **WARN `edited_without_bump`** ; c'est le cas de `roadmap-long-terme.md` (aucun header) |
| **T3 · Watermark** | un dérivé jamais régénéré | `source_hash` recalculé ≠ stocké → **CRITICAL `stale_derived`** ; `generated_at` > 2 × seuil → `CRITICAL` |
| **T4 · Contradiction structurée** | deux canoniques divergents | comparaison **par entité** : pour chaque `PRJ-…`, `(statut, blocage)` identique entre `etat-projets.md` et le thread file ; pour chaque `HW-…`, `statut` identique entre `registre-achats.md` et `lupo-materiel.md` ; pour chaque `DEC-…`, statut identique entre `decisions-actives.md` et le thread |

**Ce qu'on remplace** : les listes de mots `NEG`/`POS` de `pka_state_snapshot.py:46-51` (bruit :
6 fausses contradictions sur 7 détections). Une contradiction n'est pas « le mot *rpi* apparaît
près de *bloqué* » ; c'est « `PRJ-11_IOT` dit `bloque` ici et `actif` là ».

### 5.4 Rituel `/save` cible (garde-fou de fin de session)

```
1. écrire le daily + memory_log                        (existant)
2. réconcilier les States depuis les thread files      (LLM, règle §4.3-2)
3. régénérer les dérivés : TTD.md → snapshot           (pka_ttd_build.py, pka_state_snapshot.py)
4. auditer fraîcheur + watermarks + contradictions     (pka_state_audit --strict)
5. si CHAUD > 7 j ou CRITICAL : message bloquant       (pas un simple warning)
6. journaliser le résultat dans memory_log             (event_type='state_audit')
```

Aujourd'hui l'étape 2 est faite (à peu près) et les étapes 3–6 sont absentes ou non bloquantes :
`warn_stale_states()` **avertit** puis la session se ferme (`pka_save.py:268`). Un garde-fou qui
n'empêche rien n'est pas un garde-fou, c'est une décoration.

### 5.5 Panneau « fraîcheur » à exposer dans le Hub

Une seule source d'affichage, calculée à la requête, jamais stockée :

```
GET /api/state/health →
{ "generated_at": "…",
  "ok":      [{"id":"S01","file":"etat-projets.md","age_days":5,"threshold":7}],
  "warning": [{"id":"S05","file":"lupo-materiel.md","age_days":13,"threshold":14}],
  "critical":[{"id":"D05","file":"etat-snapshot.md","age_days":53,"kind":"stale_derived"}],
  "contradictions":[{"entity":"PRJ-11_IOT","field":"statut","a":"S01","b":"S13"}],
  "orphans": {"projects_without_thread":[], "threads_without_section":[]} }
```

C'est la brique qui rend le harnais *structurel* : le Hub **dit** ce qui n'est pas fiable avant
que JC (ou le LLM) ne s'appuie dessus. C'est aussi la contrepartie visible du `warn_stale_states`
de la décision 26/11, aujourd'hui imprimé dans un terminal et oublié.

### 5.6 Anti-dérive de fond : trois orphelins à surveiller en continu

| Orphelin | Exemple mesuré aujourd'hui | Détection |
|---|---|---|
| Projet sans thread file consolidé | `10_FUTURE_INVEST` (réactivé 21/11) absent de TTD | `INV-4` |
| Thread file sans section TTD | `thread-vente.md` (07/11) ; `thread-wildnexus.md` (TTD en prose) | `INV-4` |
| Owner hors roster | `veille`, `Notaire` mêlés à `JC` dans les cartes | `INV-7` |

---

## 6. Plan de mise en œuvre priorisé

### 6.1 P0 — cette semaine (avant d'exposer les 5 boutons du Hub)

| # | Étape | Artefact | Vérification |
|---|---|---|---|
| **P0-1** | Registre unique des sources | `_local/schema/state-manifest.yaml` (entrées S01–S25) + `scripts/pka_state_registry.py` | les 3 scripts (`check_state_freshness`, `pka_state_snapshot`, `pka_bootstrap`) lisent le registre ; sur les fichiers communs, la sortie est **identique** à aujourd'hui (diff vide) |
| **P0-2** | Générateur de TTD | `scripts/pka_ttd_build.py` (parse `## TTD — Pending` de **tous** les thread files du manifeste, imbriqués inclus) + `--check` (dry-run + diff) | `--check` sur l'état actuel : diff **nul** sur les 7 sections existantes ; puis ajout des 3 sections manquantes (`03_WILDNEXUS`, `10_FUTURE_INVEST`, `12_VENTE_OCCASION`) ; `source_hash` écrit en tête |
| **P0-3** | Linter de grammaire TTD | `pka_ttd_build.py --lint` | sur les 53 lignes actuelles : remonte les `P6…P10` (5), `À réception` (1) et les blocs TTD en prose (1) — aujourd'hui silencieux |
| **P0-4** | En-tête `<!-- pka-state … -->` sur les fichiers chauds/tièdes | 9 States + `derived_from` sur `TTD.md` et `etat-snapshot.md` | 100 % des fichiers du manifeste parsés ; audit OK sur les 4 States chauds |
| **P0-5** | Sort de `etat-snapshot.md` | décision JC (D4) | si conservé : régénéré au `/save` + âge affiché en tête ; si supprimé : retiré du manifeste et le pointeur « Lire ce fichier au lieu des 18 » disparaît |

### 6.2 P1 — les deux semaines suivantes

| # | Étape | Artefact | Vérification |
|---|---|---|---|
| **P1-1** | Audit unifié `pka_state_audit` (T1–T4 + INV-1…INV-11) | `scripts/pka_state_audit.py` + `bin/pka-state-audit` | sur l'état du jour : exactement **2** contradictions attendues (RPi Home §2.2, matériel §2.8) et **3** dérivés critiques (`etat-snapshot`, `INDEX`, `ROSTER`) — ni plus (bruit) ni moins |
| **P1-2** | Brancher `/save` sur l'audit (étape 5 bloquante) | `pka_save.py` (remplace `warn_stale_states`) | test : forcer `etat-projets.md` à J-8 → le `/save` sort en code ≠ 0 et nomme le fichier |
| **P1-3** | Endpoint `/api/state/health` (§5.5) | `dashboard_server.py` ou `hub/router.py` (Forge) | réponse conforme au JSON du §5.5 sur l'état du jour |
| **P1-4** | Migration des anomalies de priorité TTD | lignes des thread files | `--lint` ne remonte plus aucune anomalie P5+ ni condition-dans-priorité |
| **P1-5** | Arbitrage matériel (D3) exécuté | `registre-achats.md` + `lupo-materiel.md` + `photo-materiel.md` ; `hardware-state.md` → projection | `INV-10` passe : chaque `HW-…` a une ligne d'achat et une ligne d'inventaire, zéro doublon de composant |
| **P1-6** | Inbox : trancher (D2) | `team.db.inbox` (purge des 14 `pending`) + miroir ou archivage | `/api/inbox` reflète les 107 fichiers de `TEAM_Inbox/`, ou n'affiche plus de compteur mensonger |

### 6.3 P2 — le mois

| # | Étape | Vérification |
|---|---|---|
| **P2-1** | Instrumentation coût (`CALL-…`) dans `model_client.py`, `or_route.py`, `pka_model_router.py` | après 24 h d'usage : `llm_calls` couvre ≥ 3 scripts distincts ; `/api/cost` ≠ 0 |
| **P2-2** | Kanban schéma v2 : `due_date`, `condition`, `statut` explicite, `bloque_par` | `/api/kanban/cards` expose les 4 champs ; les échéances datées du TTD deviennent visibles |
| **P2-3** | Générer `ROSTER.md` et `INDEX.md` (04_PILOTAGE) | `source_hash` présent ; diff nul après régénération |
| **P2-4** | `matrice-modeles.md` → projection de `models-routing.json` | aucun `MDL-…` défini deux fois ; guide de choix + estimations conservés |

### 6.4 Ordre de dépendance

```
P0-1 (manifeste) ─┬─> P0-4 (en-têtes) ─> P1-1 (audit) ─> P1-2 (/save bloquant) ─> P1-3 (API)
                  └─> P0-2 (générateur TTD) ─> P0-3 (lint) ─> P2-2 (schéma v2)
P1-5 (matériel) et P1-6 (inbox) sont indépendants : ils peuvent être menés en parallèle.
```

Rien ne doit être exposé en API (P1-3) avant que l'audit (P1-1) ne sache dire quels fichiers sont
fiables : sinon on construit un écran qui affiche de la dérive avec l'autorité d'un tableau de bord.

---

## 7. Ce que je ne tranche pas (arbitrages JC)

| # | Question | Options | Recommandation Castor |
|---|---|---|---|
| **D1** | `TTD.md` : généré par script, ou maintenu par le LLM en fin de session ? | A) généré (dérivé strict) / B) maintenu, mais déclaré canonique | **A**. Un dérivé maintenu à la main combine les défauts des deux natures : l'autorité d'un canonique et la fragilité d'un dérivé. Coût : un script + un lint. |
| **D2** | `team.db.inbox` : miroir, mort ou vivant ? | A) miroir de `TEAM_Inbox/` / B) archivage de la table / C) réutilisation (statuts structurés) | **A puis C à terme** : le fichier est le livrable (lisible, diffable, versionné) ; la table apporte les statuts et les compteurs. Purger d'abord les 14 `pending`. |
| **D3** | Matériel : qui possède `achat.*`, `equipement.*`, `prix_marche.*` ? | A) découpage du §3.8 / B) `hardware-state.md` reste SSOT, les autres disparaissent | **A**. `hardware-state.md` fait 12,8 Ko chargés à chaque bootstrap pour un contenu qui appartient à trois registres distincts. |
| **D4** | `etat-snapshot.md` : réparer ou supprimer ? | A) régénérer au `/save` / B) supprimer (`/api/state/health` le remplace) | **B à terme, A en transition.** Un fichier qui dit « lis-moi à la place des 18 autres » avec 53 jours de retard est plus dangereux qu'aucun fichier. |
| **D5** | Coût : instrumenter ou renoncer ? | A) instrumenter (P2-1) / B) retirer `/api/cost`, n'exposer que les estimations | **A**, et court terme : afficher « non mesuré » plutôt que `0,00 $`. Un zéro faux est pire qu'une absence. |
| **D6** | Modèles : `models-routing.json` seul canonique ? | A) oui, `matrice-modeles.md` devient projection / B) deux sources assumées | **A**, aligné sur Forge §5.1 et §5.3 (`RUNTIMES.serves[]`). |

---

## 8. Ce que ce schéma garantit (et ce qu'il ne garantit pas)

**Garanti** : une question → un fichier ; un fichier → un propriétaire ; un dérivé → un hash
vérifiable ; une dérive → une alerte nommée, pas une impression. C'est la définition du harnais
*structurel* : la structure précède la requête, elle ne se négocie pas à chaque prompt.

**Non garanti** : la vérité terrain. Si JC n'a pas dit qu'il avait reçu le composant,
`registre-achats.md` ne le saura pas. Le schéma garantit seulement qu'on saura **quel fichier est
en retard** et **lequel contredit lequel** — c'est-à-dire qu'on saura *quand demander*, au lieu de
supposer.

---

## 9. Annexe — preuves exécutées (2026-11-26)

| Commande | Résultat retenu |
|---|---|
| `python3 scripts/pka_kanban_source.py` + comptage Python | **53 cartes**, **7 projets**, statuts 24/22/5/2, priorités `P0…P10` + `À réception` |
| `grep -n "^## " JCH_Inbox/03_PROJECTS/TTD.md` | 7 sections (`01, 02, 05, 06, 07, 08, 11`) vs 10 dossiers dans `03_PROJECTS/` |
| `ls -lt JCH_Inbox/03_PROJECTS/*/thread-*.md` | de `2026-11-25` (ai-it-tools) à `2026-11-07` (vente) → `thread-iot.md` = 15 j |
| `python3 scripts/check_state_freshness.py --json` | 4 States chauds OK ; `etat-projets.md` à 5 j ; `matrice-modeles.md` à 2 j (exit 0) |
| `sqlite3 TEAM/team.db ".tables"` | 40 tables ; schémas lus : `models`(0), `llm_calls`(80), `inbox`(17), `knowledge`(55), `follow_ups`(3), `goals`(0), `ideas`(3), `members`(34), `responsibilities`(210), `file_index`(4831), `skills`(40), `memory_log`(373), `user_model`(29), `journal`(120) |
| `sqlite3 … "select min(ts),max(ts),count(*),sum(cost_usd) from llm_calls"` | `2026-10-22` → `2026-11-22`, **80 appels**, **0,021 $**, un seul script (`pka_memory_review`) |
| `sqlite3 … "select status,count(*) from inbox group by status"` | `pending` 14 · `done` 2 · `delivered` 1 ; dernier `pending` créé le **2026-10-01** |
| `grep -rln "TTD" scripts/ bin/` | `pka_kanban_source.py`, `pka_bootstrap.py`, `pka_save.py` (message seul, l. 240), `bin/dobby.sh`, `scripts/qwen.py` → **aucun générateur** |
| `sed -n '24,33p' scripts/check_state_freshness.py` vs `sed -n '29,38p' scripts/pka_state_snapshot.py` vs `sed -n '47,58p' scripts/pka_bootstrap.py` | 3 listes différentes, 2 seuils CRITICAL différents (14 j / 30 j) |
| `ls -l JCH_Inbox/04_PILOTAGE_STRATEGIQUE/etat-snapshot.md` + en-tête | généré le **2026-10-04**, contient « Lire ce fichier au lieu des 18 fichiers State » |
| `ls TEAM_Inbox/*.md \| wc -l` | **107** livrables (dernier : `2026-11-26_*`) |

---

*Castor 🦫 — garde du schéma — 2026-11-26. Complément de Forge (architecture/API) et d'Iris
(veille interfaces) : ce document ne traite que la **propriété des données** et les **règles de
fraîcheur**.*





