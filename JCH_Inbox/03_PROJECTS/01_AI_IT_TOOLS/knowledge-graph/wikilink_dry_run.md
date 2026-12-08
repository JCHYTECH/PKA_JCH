---
date: 2026-12-08
model: DeepSeek V4
type: wikilink-dry-run
status: proposal
---

# Wikilink Dry Run - 25 files

> Proposal only. No source note has been modified.

- scanned notes: 3154
- files with suggestions: 25
- line suggestions: 302

## `JCH_Inbox/00_INBOX/2026-11-30_grillplats-enceintes-rapport-appairage.md`

### Line 4

- terms: 11_IOT
- before:
  `project: 11_IOT`
- after:
  `project: [[11_IOT]]`

### Line 6

- terms: Apple
- before:
  `scope: M5, iPhone sous iOS 26, Apple TV, RPi Home Assistant, IKEA GRILLPLATS`
- after:
  `scope: M5, iPhone sous iOS 26, [[Apple]] TV, RPi Home Assistant, IKEA GRILLPLATS`

### Line 13

- terms: Apple
- before:
  `L’objectif est d’allumer automatiquement les enceintes du bureau lorsque le M5 joue du son avec **Google Chrome ou Apple Music au premier plan**, puis de les éteindre après une période d’inactivité.`
- after:
  `L’objectif est d’allumer automatiquement les enceintes du bureau lorsque le M5 joue du son avec **Google Chrome ou [[Apple]] Music au premier plan**, puis de les éteindre après une période d’inactivité.`

### Line 19

- terms: Trace
- before:
  `**Constat technique important :** les journaux consultés du Matter Server ne contiennent aucune trace visible de demande de commissionnement après les tentatives. Cela oriente le diagnostic vers l’iPhone, Bluetooth, Thread ou la transmission de la demande vers Home Assistant. Ce n’est pas une preuve suffisante pour désigner un composant défectueux.`
- after:
  `**Constat technique important :** les journaux consultés du Matter Server ne contiennent aucune [[Trace]] visible de demande de commissionnement après les tentatives. Cela oriente le diagnostic vers l’iPhone, Bluetooth, Thread ou la transmission de la demande vers Home Assistant. Ce n’est pas une preuve suffisante pour désigner un composant défectueux.`

### Line 36

- terms: Apple, Apple, Apple
- before:
  `| Apple TV « Salle de loisirs » | Concentrateur Apple Home « Default » | Compatible Thread sur le papier ; téléviseur non allumé sans importance si l’Apple TV reste alimentée |`
- after:
  `| [[Apple]] TV « Salle de loisirs » | Concentrateur [[Apple]] Home « Default » | Compatible Thread sur le papier ; téléviseur non allumé sans importance si l’[[Apple]] TV reste alimentée |`

### Line 37

- terms: Apple
- before:
  `| Apple TV « Chambre » | Alternative évoquée, non caractérisée | Modèle, rôle de concentrateur et réseau non vérifiés |`
- after:
  `| [[Apple]] TV « Chambre » | Alternative évoquée, non caractérisée | Modèle, rôle de concentrateur et réseau non vérifiés |`

### Line 53

- terms: Apple
- before:
  `Le Bluetooth de l’iPhone ne sert qu’au commissionnement initial. L’Apple TV sert de passerelle Thread ; **aucun son ne doit passer par elle**.`
- after:
  `Le Bluetooth de l’iPhone ne sert qu’au commissionnement initial. L’[[Apple]] TV sert de passerelle Thread ; **aucun son ne doit passer par elle**.`

### Line 60

- terms: Apple
- before:
  `- détection volontairement limitée à Chrome/Music, sans détection YouTube précise ni activation de « JavaScript from Apple Events » dans Chrome.`
- after:
  `- détection volontairement limitée à Chrome/Music, sans détection YouTube précise ni activation de « JavaScript from [[Apple]] Events » dans Chrome.`

### Line 132

- terms: Apple, Apple, Apple
- before:
  `- Le concentrateur Apple a été vérifié dans **Apple Home → Home Settings → Home Hubs & Bridges** : Apple TV « Salle de loisirs » affichée comme `Default`.`
- after:
  `- Le concentrateur [[Apple]] a été vérifié dans **[[Apple]] Home → Home Settings → Home Hubs & Bridges** : [[Apple]] TV « Salle de loisirs » affichée comme `Default`.`

### Line 141

- terms: Apple
- before:
  `2. Bluetooth de l’iPhone activé et proximité de la prise/Apple TV ;`
- after:
  `2. Bluetooth de l’iPhone activé et proximité de la prise/[[Apple]] TV ;`

### Line 162

- terms: Apple
- before:
  `| Rôle de l’Apple TV mal compris | Elle sert de routeur Thread, jamais de sortie audio | Clarifié |`
- after:
  `| Rôle de l’[[Apple]] TV mal compris | Elle sert de routeur Thread, jamais de sortie audio | Clarifié |`

### Line 163

- terms: Apple
- before:
  `| Apple TV non « allumée » | `Default` est le statut utile ; elle peut être en veille si alimentée | Clarifié |`
- after:
  `| [[Apple]] TV non « allumée » | `Default` est le statut utile ; elle peut être en veille si alimentée | Clarifié |`

### Line 188

- terms: Apple
- before:
  `3. Redémarrer l’Apple TV sans réinitialisation d’usine.`
- after:
  `3. Redémarrer l’[[Apple]] TV sans réinitialisation d’usine.`

### Line 195

- terms: Apple
- before:
  `### Piste B — Vérifier le réseau de l’Apple TV`
- after:
  `### Piste B — Vérifier le réseau de l’[[Apple]] TV`

### Line 197

- terms: Apple, Apple
- before:
  `Apple recommande, en cas de problème Thread avec une Apple TV connectée en Ethernet, de la connecter temporairement au **même Wi-Fi que l’iPhone**.`
- after:
  `[[Apple]] recommande, en cas de problème Thread avec une [[Apple]] TV connectée en Ethernet, de la connecter temporairement au **même Wi-Fi que l’iPhone**.`

### Line 201

- terms: Apple
- before:
  `- Apple TV actuellement en Ethernet ou Wi-Fi ;`
- after:
  `- [[Apple]] TV actuellement en Ethernet ou Wi-Fi ;`

### Line 202

- terms: Apple
- before:
  `- iPhone, Apple TV et RPi sur le même LAN/VLAN ;`
- after:
  `- iPhone, [[Apple]] TV et RPi sur le même LAN/VLAN ;`

### Line 209

- terms: Apple
- before:
  `### Piste C — Tester l’appairage dans Apple Home, puis partager vers Home Assistant`
- after:
  `### Piste C — Tester l’appairage dans [[Apple]] Home, puis partager vers Home Assistant`

### Line 211

- terms: Apple
- before:
  `Cette piste permet de séparer un problème matériel/Apple d’un problème Companion/Home Assistant :`
- after:
  `Cette piste permet de séparer un problème matériel/[[Apple]] d’un problème Companion/Home Assistant :`

### Line 213

- terms: Apple
- before:
  `1. Essayer d’ajouter la prise directement dans **Apple Home**.`
- after:
  `1. Essayer d’ajouter la prise directement dans **[[Apple]] Home**.`

### Line 214

- terms: Apple, Apple
- before:
  `2. Si Apple Home échoue aussi, poursuivre sur la prise, le Bluetooth, le réseau Thread ou le concentrateur Apple.`
- after:
  `2. Si [[Apple]] Home échoue aussi, poursuivre sur la prise, le Bluetooth, le réseau Thread ou le concentrateur [[Apple]].`

### Line 215

- terms: Apple
- before:
  `3. Si Apple Home réussit, la prise et Thread sont au moins partiellement validés.`
- after:
  `3. Si [[Apple]] Home réussit, la prise et Thread sont au moins partiellement validés.`

### Line 216

- terms: Apple
- before:
  `4. Dans Home Assistant, utiliser **Matter → Add device → Yes. It’s already in use**, puis partager l’accessoire depuis Apple Home vers Home Assistant.`
- after:
  `4. Dans Home Assistant, utiliser **Matter → Add device → Yes. It’s already in use**, puis partager l’accessoire depuis [[Apple]] Home vers Home Assistant.`

### Line 218

- terms: Apple
- before:
  `Un succès dans Apple Home ne garantit pas encore toute la chaîne multi-contrôleurs : le RPi devra toujours atteindre la prise via le routeur Thread.`
- after:
  `Un succès dans [[Apple]] Home ne garantit pas encore toute la chaîne multi-contrôleurs : le RPi devra toujours atteindre la prise via le routeur Thread.`

### Line 224

- terms: Apple
- before:
  `- Si elle devient accessible dans Apple Home, rechercher une mise à jour firmware par le canal constructeur.`
- after:
  `- Si elle devient accessible dans [[Apple]] Home, rechercher une mise à jour firmware par le canal constructeur.`

### Line 227

- terms: Apple
- before:
  `### Piste E — Autre routeur Thread, seulement si la piste Apple reste bloquée`
- after:
  `### Piste E — Autre routeur Thread, seulement si la piste [[Apple]] reste bloquée`

### Line 236

- terms: Apple
- before:
  `- Ne pas réinitialiser l’Apple TV ni les réglages réseau de l’iPhone pour le moment.`
- after:
  `- Ne pas réinitialiser l’[[Apple]] TV ni les réglages réseau de l’iPhone pour le moment.`

### Line 237

- terms: Apple
- before:
  `- Ne pas activer JavaScript from Apple Events dans Chrome.`
- after:
  `- Ne pas activer JavaScript from [[Apple]] Events dans Chrome.`

### Line 254

- terms: Trace, Apple, Apple
- before:
  `Commencer par la **piste A**, en capturant le message exact et les journaux d’une tentative unique. Si elle échoue sans nouvelle trace Matter, utiliser la **piste C — Apple Home puis partage** comme test discriminant, tout en vérifiant la piste B si l’Apple TV est en Ethernet.`
- after:
  `Commencer par la **piste A**, en capturant le message exact et les journaux d’une tentative unique. Si elle échoue sans nouvelle [[Trace]] Matter, utiliser la **piste C — [[Apple]] Home puis partage** comme test discriminant, tout en vérifiant la piste B si l’[[Apple]] TV est en Ethernet.`

### Line 261

- terms: Apple, Apple
- before:
  `- Apple — alertes « Thread Border Router Required / Needs Thread Network » : https://support.apple.com/en-us/102078`
- after:
  `- [[Apple]] — alertes « Thread Border Router Required / Needs Thread Network » : https://support.[[Apple]].com/en-us/102078`

### Line 262

- terms: Apple, Apple, Apple
- before:
  `- Apple — configurer une Apple TV comme concentrateur : https://support.apple.com/en-us/HT207057`
- after:
  `- [[Apple]] — configurer une [[Apple]] TV comme concentrateur : https://support.[[Apple]].com/en-us/HT207057`

### Line 266

- terms: Dobby
- before:
  `Rapport interne Dobby / Kimi Code. Aucun mot de passe, jeton, QR Matter ou identifiant Thread n’est inclus. Les préférences affichées sur iOS sont rapportées par JC ; les états du RPi et des capteurs sont issus de contrôles techniques en lecture seule.`
- after:
  `Rapport interne [[Dobby]] / Kimi Code. Aucun mot de passe, jeton, QR Matter ou identifiant Thread n’est inclus. Les préférences affichées sur iOS sont rapportées par JC ; les états du RPi et des capteurs sont issus de contrôles techniques en lecture seule.`

## `JCH_Inbox/00_INBOX/email_triage/Autres/2026-11-30_140507_jc-havaux.md`

### Line 3

- terms: Dobby
- before:
  `- **De :** Dobby <jc.havaux@gmail.com>`
- after:
  `- **De :** [[Dobby]] <jc.havaux@gmail.com>`

## `JCH_Inbox/00_INBOX/email_triage/_UNSUBSCRIBE/2026-12-03_081448_fw-cyber-monday-encore-low-prices-continue-save-more-with-al.md`

### Line 132

- terms: Apple
- before:
  `[[GaN Tech] Blitzwolf® BW-S36 1200W 12 Ports USB PD Charger LED LIGHT 8USB-C+4USB-A QC PD Fast Charging Desktop Charging Station for iPhone 17 16 16 Pro 15 14 13 Pro Max for MacBook Pro for Airpods for Apple Watch] <https://news.banggood.com/u/nrd.php?p=BcA0btvyyw_271560_7298395_1_2624&ems_l=10623686&i=1&d=bWFpbF8yNmN5YmVyMDJfZW1haWw%3D%7CbmV3c2xldHRlcmVtYXJzeXM%3D%7CZThhYTM1ODVjYzY4YmU0NDE%3D%7CNjcxNTAxMjcy%7CQmNBMGJ0dnl5dw%3D%3D%7C&_esuh=_11_b23e268dab769365f6339e9f0517a90adfa545d57b155c5e70eded336b140aa5>`
- after:
  `[[GaN Tech] Blitzwolf® BW-S36 1200W 12 Ports USB PD Charger LED LIGHT 8USB-C+4USB-A QC PD Fast Charging Desktop Charging Station for iPhone 17 16 16 Pro 15 14 13 Pro Max for MacBook Pro for Airpods for [[Apple]] Watch] <https://news.banggood.com/u/nrd.php?p=BcA0btvyyw_271560_7298395_1_2624&ems_l=10623686&i=1&d=bWFpbF8yNmN5YmVyMDJfZW1haWw%3D%7CbmV3c2xldHRlcmVtYXJzeXM%3D%7CZThhYTM1ODVjYzY4YmU0NDE%3D%7CNjcxNTAxMjcy%7CQmNBMGJ0dnl5dw%3D%3D%7C&_esuh=_11_b23e268dab769365f6339e9f0517a90adfa545d57b155c5e70eded336b140aa5>`

### Line 175

- terms: ChatGPT, Claude
- before:
  `[AI Smart Speaker Robot OverseasVersion ChatGPT/Claude/Gemini 66 Languages Supported Voice Assistant 52MM Speaker 1000mAh Type-C Interactive Companion Educational Toy English Learning Parental Control] <https://news.banggood.com/u/nrd.php?p=BcA0btvyyw_271560_7298395_1_2638&ems_l=10623686&i=1&d=bWFpbF8yNmN5YmVyMDJfZW1haWw%3D%7CbmV3c2xldHRlcmVtYXJzeXM%3D%7CZThhYTM1ODVjYzY4YmU0NDE%3D%7CNjcxNTAxMjg2%7CQmNBMGJ0dnl5dw%3D%3D%7C&_esuh=_11_14e4af6d6e4ba1f6799fcc60a77d90d73c2eec8c4910d3c9e476dbf3291f6473>`
- after:
  `[AI Smart Speaker Robot OverseasVersion [[ChatGPT]]/[[Claude]]/Gemini 66 Languages Supported Voice Assistant 52MM Speaker 1000mAh Type-C Interactive Companion Educational Toy English Learning Parental Control] <https://news.banggood.com/u/nrd.php?p=BcA0btvyyw_271560_7298395_1_2638&ems_l=10623686&i=1&d=bWFpbF8yNmN5YmVyMDJfZW1haWw%3D%7CbmV3c2xldHRlcmVtYXJzeXM%3D%7CZThhYTM1ODVjYzY4YmU0NDE%3D%7CNjcxNTAxMjg2%7CQmNBMGJ0dnl5dw%3D%3D%7C&_esuh=_11_14e4af6d6e4ba1f6799fcc60a77d90d73c2eec8c4910d3c9e476dbf3291f6473>`

## `JCH_Inbox/00_INBOX/email_triage/_UNSUBSCRIBE/README.md`

### Line 5

- terms: Dobby
- before:
  `Dobby les détecte automatiquement (≤ 30 min), extrait le lien de désabonnement, et te demande validation (notification ntfy). Après ton « go », il :`
- after:
  `[[Dobby]] les détecte automatiquement (≤ 30 min), extrait le lien de désabonnement, et te demande validation (notification ntfy). Après ton « go », il :`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-07-03_dobby_analyse-threads-memory-system.md`

### Line 3

- terms: Dobby
- before:
  `> Dobby 🦉 — DeepSeek V4 — 2026-07-03`
- after:
  `> [[Dobby]] 🦉 — DeepSeek V4 — 2026-07-03`

### Line 15

- terms: Python, Claude
- before:
  `| **Daily Logs** | Journal quotidien automatique | Script Python nocturne → lit transcripts Claude → résume via Haiku → écrit dans `/daily-logs/` |`
- after:
  `| **Daily Logs** | Journal quotidien automatique | Script [[Python]] nocturne → lit transcripts [[Claude]] → résume via Haiku → écrit dans `/daily-logs/` |`

### Line 16

- terms: Obsidian
- before:
  `| **Second Brain** | Knowledge base structurée 5 sections | Tana/Obsidian : actions/projets, meetings, quick capture, documents |`
- after:
  `| **Second Brain** | Knowledge base structurée 5 sections | Tana/[[Obsidian]] : actions/projets, meetings, quick capture, documents |`

### Line 30

- terms: Claude
- before:
  `| Script nocturne | `retro_digest.py` (1448 lignes) | Multi-source (DeepSeek + Claude), patterns récurrents, score d'importance |`
- after:
  `| Script nocturne | `retro_digest.py` (1448 lignes) | Multi-source (DeepSeek + [[Claude]]), patterns récurrents, score d'importance |`

### Line 31

- terms: Obsidian, SQLite
- before:
  `| Second Brain | Obsidian vault PKA + `team.db` SQLite | Base relationnelle + wiki interlinké, 31 spécialistes, FTS5 |`
- after:
  `| Second Brain | [[Obsidian]] vault PKA + `team.db` [[SQLite]] | Base relationnelle + wiki interlinké, 31 spécialistes, FTS5 |`

### Line 60

- terms: Forge
- before:
  `### Forge 🔨 — Analyse technique`
- after:
  `### [[Forge]] 🔨 — Analyse technique`

### Line 71

- terms: Claude, Claude
- before:
  `- Dépendance Claude : le script nocturne lit les transcripts Claude + API Haiku`
- after:
  `- Dépendance [[Claude]] : le script nocturne lit les transcripts [[Claude]] + API Haiku`

### Line 85

- terms: Argus
- before:
  `### Argus 👁️ — Évaluation qualité/risques`
- after:
  `### [[Argus]] 👁️ — Évaluation qualité/risques`

### Line 90

- terms: Claude
- before:
  `- Script nocturne « reads through all conversations for the day » — repose sur l'accès au filesystem local de Claude, non documenté`
- after:
  `- Script nocturne « reads through all conversations for the day » — repose sur l'accès au filesystem local de [[Claude]], non documenté`

### Line 93

- terms: Claude
- before:
  `- **Vendor lock-in léger** : script lié à Claude (transcripts + API Haiku)`
- after:
  `- **Vendor lock-in léger** : script lié à [[Claude]] (transcripts + API Haiku)`

### Line 106

- terms: Dobby
- before:
  `| **AI_IT_TOOLS** | 🔴 MAJEUR | Amélioration directe du système mémoire Dobby |`
- after:
  `| **AI_IT_TOOLS** | 🔴 MAJEUR | Amélioration directe du système mémoire [[Dobby]] |`

### Line 112

- terms: Argus
- before:
  `| **PHOTO_AI_JURY** | 🟢 MODÉRÉ | Suivi analyses Argus |`
- after:
  `| **PHOTO_AI_JURY** | 🟢 MODÉRÉ | Suivi analyses [[Argus]] |`

### Line 129

- terms: Dobby
- before:
  `**Responsable** : Dobby 🦉`
- after:
  `**Responsable** : [[Dobby]] 🦉`

### Line 139

- terms: Forge
- before:
  `**Responsable** : Forge 🔨`
- after:
  `**Responsable** : [[Forge]] 🔨`

### Line 144

- terms: Graphify, Dobby
- before:
  `**Action** : Consolider la recherche multi-source (team.db, graphify, file_index, MEMORY.md, wiki) en une commande unique `pka recall "[query]"` que Dobby peut appeler en une ligne.`
- after:
  `**Action** : Consolider la recherche multi-source (team.db, [[Graphify]], file_index, MEMORY.md, wiki) en une commande unique `pka recall "[query]"` que [[Dobby]] peut appeler en une ligne.`

### Line 146

- terms: Forge
- before:
  `**Responsable** : Forge 🔨`
- after:
  `**Responsable** : [[Forge]] 🔨`

### Line 155

- terms: Dobby
- before:
  `| 1 | Créer template `thread-[projet].md` standard | Dobby | Aujourd'hui |`
- after:
  `| 1 | Créer template `thread-[projet].md` standard | [[Dobby]] | Aujourd'hui |`

### Line 156

- terms: Dobby
- before:
  `| 2 | Implémenter skill `pka-thread-file` (read + write auto) | Dobby | 17 juillet |`
- after:
  `| 2 | Implémenter skill `pka-thread-file` (read + write auto) | [[Dobby]] | 17 juillet |`

### Line 157

- terms: Dobby
- before:
  `| 3 | Mettre à jour `etat-projets.md` → ajouter colonne "Thread file" | Dobby | Aujourd'hui |`
- after:
  `| 3 | Mettre à jour `etat-projets.md` → ajouter colonne "Thread file" | [[Dobby]] | Aujourd'hui |`

### Line 158

- terms: Dobby
- before:
  `| 4 | Déplacer source → `03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/threads-memory-system_2026-07-03/` | Dobby | Aujourd'hui |`
- after:
  `| 4 | Déplacer source → `03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/threads-memory-system_2026-07-03/` | [[Dobby]] | Aujourd'hui |`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-07-09_dobby_traitement-inbox-yolo.md`

### Line 2

- terms: Dobby
- before:
  `> 2026-07-09 — Dobby 🦉`
- after:
  `> 2026-07-09 — [[Dobby]] 🦉`

### Line 29

- terms: Araignée
- before:
  `→ **Action possible pour Araignée** : intégrer ces seuils de fusibles dans le firmware DS300-Tap comme limites de sécurité.`
- after:
  `→ **Action possible pour [[Araignée]]** : intégrer ces seuils de fusibles dans le firmware DS300-Tap comme limites de sécurité.`

### Line 32

- terms: Trace
- before:
  `Devis/commande daté du **15 janvier 2026** pour un **Stylevan Equinox 4** (porteur Ford, 170ch A8, 4x4, gris Matter) — 91 138,67€ TTC. Ce modèle **n'a pas été retenu** : le van final acheté est le **Westfalia Kelsey** (« Lupo »), commandé le 30 juin 2026 chez Vanomobil pour 94 174,46€ TTC (cf. `fiche-technique-lupo-kelsey.md`). Document archivé comme trace de la phase de sélection, pas d'action requise.`
- after:
  `Devis/commande daté du **15 janvier 2026** pour un **Stylevan Equinox 4** (porteur Ford, 170ch A8, 4x4, gris Matter) — 91 138,67€ TTC. Ce modèle **n'a pas été retenu** : le van final acheté est le **Westfalia Kelsey** (« Lupo »), commandé le 30 juin 2026 chez Vanomobil pour 94 174,46€ TTC (cf. `fiche-technique-lupo-kelsey.md`). Document archivé comme [[Trace]] de la phase de sélection, pas d'action requise.`

### Line 40

- terms: Argus
- before:
  `### 6. Configuration Reolink Argus MagiCam`
- after:
  `### 6. Configuration Reolink [[Argus]] MagiCam`

### Line 41

- terms: ESP32
- before:
  `Guide d'installation caméra dashcam/sécurité pour le Westfalia Kelsey — recoupe avec le projet caméras déjà exploré le 2026-07-04 (`07_ARCHIVES/inbox-2026-07-04-cameras-lupo/`, projet caméras ESP32+relais). Points clés extraits :`
- after:
  `Guide d'installation caméra dashcam/sécurité pour le Westfalia Kelsey — recoupe avec le projet caméras déjà exploré le 2026-07-04 (`07_ARCHIVES/inbox-2026-07-04-cameras-lupo/`, projet caméras [[ESP32]]+relais). Points clés extraits :`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-07-13_dobby_analyse-obsidian-ai-note-system.md`

### Line 1

- terms: Obsidian
- before:
  `# Analyse — 2 Transcripts NoteGPT : Obsidian + AI Note System`
- after:
  `# Analyse — 2 Transcripts NoteGPT : [[Obsidian]] + AI Note System`

### Line 3

- terms: Dobby
- before:
  `> Dobby 🦉 — DeepSeek V4 (TUI 0.8.39) — 2026-07-13`
- after:
  `> [[Dobby]] 🦉 — DeepSeek V4 (TUI 0.8.39) — 2026-07-13`

### Line 10

- terms: Apple, Obsidian, Claude, Claude
- before:
  `Deux transcripts d'une même chaîne YouTube (Sanja / Atelier Geek Pratique) sur le passage d'un système de notes classique (Evernote/Apple Notes) à **Obsidian + IA (Claude Code)**. Le second décrit un système complet « second brain » construit avec un seul prompt Claude Code.`
- after:
  `Deux transcripts d'une même chaîne YouTube (Sanja / Atelier Geek Pratique) sur le passage d'un système de notes classique (Evernote/[[Apple]] Notes) à **[[Obsidian]] + IA ([[Claude]] Code)**. Le second décrit un système complet « second brain » construit avec un seul prompt [[Claude]] Code.`

### Line 14

- terms: Obsidian
- before:
  `## Transcript 1 — Pourquoi quitter Evernote pour Obsidian (FR, ~12 min)`
- after:
  `## Transcript 1 — Pourquoi quitter Evernote pour [[Obsidian]] (FR, ~12 min)`

### Line 21

- terms: Obsidian
- before:
  `**Obsidian en contrepoint :**`
- after:
  `**[[Obsidian]] en contrepoint :**`

### Line 29

- terms: Apple
- before:
  `## Transcript 2 — I Replaced Apple Notes With AI (EN, ~16 min)`
- after:
  `## Transcript 2 — I Replaced [[Apple]] Notes With AI (EN, ~16 min)`

### Line 31

- terms: Claude, Obsidian
- before:
  `**Système « second brain » basé sur Claude Code + Obsidian :**`
- after:
  `**Système « second brain » basé sur [[Claude]] Code + [[Obsidian]] :**`

### Line 36

- terms: Apple
- before:
  `| **Person tracking** | « Tim Cook is my contact at Apple » → connecte aux infos existantes |`
- after:
  `| **Person tracking** | « Tim Cook is my contact at [[Apple]] » → connecte aux infos existantes |`

### Line 40

- terms: Obsidian, Claude
- before:
  `| **Mobile** | Obsidian iOS + Claude Code remote control |`
- after:
  `| **Mobile** | [[Obsidian]] iOS + [[Claude]] Code remote control |`

### Line 43

- terms: Obsidian
- before:
  `- 1 dossier = 1 vault Obsidian`
- after:
  `- 1 dossier = 1 vault [[Obsidian]]`

### Line 44

- terms: Claude
- before:
  `- 1 prompt Claude Code qui construit tout`
- after:
  `- 1 prompt [[Claude]] Code qui construit tout`

### Line 83

- terms: Dobby
- before:
  `- **Action** : Ajouter un mode « quick » à `ingest` — l'utilisateur balance une phrase, Dobby la classe`
- after:
  `- **Action** : Ajouter un mode « quick » à `ingest` — l'utilisateur balance une phrase, [[Dobby]] la classe`

### Line 88

- terms: Obsidian
- before:
  `- **Action** : Créer `pka_maintenance.py` : détecter doublons dans team.db, liens Obsidian cassés, notes orphelines`
- after:
  `- **Action** : Créer `pka_maintenance.py` : détecter doublons dans team.db, liens [[Obsidian]] cassés, notes orphelines`

### Line 100

- terms: Obsidian
- before:
  `- **Obsidian** : confirmé, gratuit, Markdown, 2026 toujours leader des PKM`
- after:
  `- **[[Obsidian]]** : confirmé, gratuit, Markdown, 2026 toujours leader des PKM`

### Line 101

- terms: Claude
- before:
  `- **Claude Code** : outil de développement CLI par Anthropic, utilisé ici comme « OS pour notes »`
- after:
  `- **[[Claude]] Code** : outil de développement CLI par Anthropic, utilisé ici comme « OS pour notes »`

### Line 110

- terms: Forge
- before:
  `| 1 | Ajouter `--scan-dates` à `pka_memory_capture.py` | Forge | 🔴 P0 |`
- after:
  `| 1 | Ajouter `--scan-dates` à `pka_memory_capture.py` | [[Forge]] | 🔴 P0 |`

### Line 111

- terms: Forge
- before:
  `| 2 | Créer mode quick-capture pour `ingest` | Forge | 🟡 P1 |`
- after:
  `| 2 | Créer mode quick-capture pour `ingest` | [[Forge]] | 🟡 P1 |`

### Line 112

- terms: Forge
- before:
  `| 3 | Créer `pka_maintenance.py` | Forge | 🟡 P1 |`
- after:
  `| 3 | Créer `pka_maintenance.py` | [[Forge]] | 🟡 P1 |`

### Line 113

- terms: Dobby, Forge
- before:
  `| 4 | Mettre à jour `outils-index.md` avec les nouveaux scripts | Dobby | Après Forge |`
- after:
  `| 4 | Mettre à jour `outils-index.md` avec les nouveaux scripts | [[Dobby]] | Après [[Forge]] |`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-07-16_dobby_analyse-prompt-master-architecture.md`

### Line 1

- terms: Dobby
- before:
  `> Dobby 🦉 — DeepSeek V4 — 2026-07-16`
- after:
  `> [[Dobby]] 🦉 — DeepSeek V4 — 2026-07-16`

### Line 7

- terms: Dobby, Codex
- before:
  `**Nature** : Brief de mission écrit par JC, adressé à Dobby (alors exécuté avec Codex), demandant la conception d'une « Master Architecture » pour le système PKA_JCH.`
- after:
  `**Nature** : Brief de mission écrit par JC, adressé à [[Dobby]] (alors exécuté avec [[Codex]]), demandant la conception d'une « Master Architecture » pour le système PKA_JCH.`

### Line 22

- terms: Dobby
- before:
  `| Organisation des agents | TEAM/ (30 spécialistes + Dobby) | ✅ Fait |`
- after:
  `| Organisation des agents | TEAM/ (30 spécialistes + [[Dobby]]) | ✅ Fait |`

### Line 25

- terms: Obsidian
- before:
  `| Conventions Obsidian | skill obsidian-knowledge-graph, wikilinks | En cours |`
- after:
  `| Conventions [[Obsidian]] | skill obsidian-knowledge-graph, wikilinks | En cours |`

### Line 28

- terms: Graphify
- before:
  `| Automatisations | 40+ skills PKA, graphify, scripts/ | ✅ Avancé |`
- after:
  `| Automatisations | 40+ skills PKA, [[Graphify]], scripts/ | ✅ Avancé |`

### Line 29

- terms: Python, Docker, SQLite, Obsidian, Git
- before:
  `| Stack technique | Python, MCP, Docker, SQLite, Obsidian, Git | ✅ Fait |`
- after:
  `| Stack technique | [[Python]], MCP, [[Docker]], [[SQLite]], [[Obsidian]], [[Git]] | ✅ Fait |`

### Line 36

- terms: Argus
- before:
  `### Argus 👁️ — Évaluation objective`
- after:
  `### [[Argus]] 👁️ — Évaluation objective`

### Line 46

- terms: Codex
- before:
  `- Spécifique à un outil (mentionne « exécuté avec Codex ») — obsolète depuis l'arrivée de DeepSeek TUI`
- after:
  `- Spécifique à un outil (mentionne « exécuté avec [[Codex]] ») — obsolète depuis l'arrivée de DeepSeek TUI`

### Line 52

- terms: Pie
- before:
  `### Pie 🪶 — Prompt engineering / sécurité`
- after:
  `### [[Pie]] 🪶 — Prompt engineering / sécurité`

### Line 60

- terms: Castor
- before:
  `### Castor 🏗️ — Architecture`
- after:
  `### [[Castor]] 🏗️ — Architecture`

### Line 87

- terms: Dobby
- before:
  `Le document peut compléter le fonctionnement de Dobby de 3 façons :`
- after:
  `Le document peut compléter le fonctionnement de [[Dobby]] de 3 façons :`

### Line 91

- terms: Dobby
- before:
  `Les 14 axes listés (lignes 46-63) forment une grille d'auto-évaluation. Dobby pourrait périodiquement vérifier la couverture de chaque axe :`
- after:
  `Les 14 axes listés (lignes 46-63) forment une grille d'auto-évaluation. [[Dobby]] pourrait périodiquement vérifier la couverture de chaque axe :`

### Line 116

- terms: Codex
- before:
  `- Mention « exécuté avec Codex » → PKA utilise maintenant DeepSeek, Gemini, Qwen, etc.`
- after:
  `- Mention « exécuté avec [[Codex]] » → PKA utilise maintenant DeepSeek, Gemini, Qwen, etc.`

### Line 128

- terms: Dobby
- before:
  `**Valeur pour Dobby** : Ce document est un **miroir des intentions originales de JC**. Il peut servir périodiquement à vérifier l'alignement du système avec sa vision fondatrice. Les gaps identifiés (sécurité, sauvegardes, coûts, roadmap) sont des pistes d'amélioration légitimes.`
- after:
  `**Valeur pour [[Dobby]]** : Ce document est un **miroir des intentions originales de JC**. Il peut servir périodiquement à vérifier l'alignement du système avec sa vision fondatrice. Les gaps identifiés (sécurité, sauvegardes, coûts, roadmap) sont des pistes d'amélioration légitimes.`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-07-16_dobby_analyse-threads-memory-system.md`

### Line 1

- terms: Dobby
- before:
  `> Dobby 🦉 — DeepSeek V4 — 2026-07-16`
- after:
  `> [[Dobby]] 🦉 — DeepSeek V4 — 2026-07-16`

### Line 30

- terms: Claude
- before:
  `- Généré automatiquement par un script nocturne (Claude a écrit le script)`
- after:
  `- Généré automatiquement par un script nocturne ([[Claude]] a écrit le script)`

### Line 37

- terms: Python
- before:
  `- Script Python qui lit tous les transcripts de conversation`
- after:
  `- Script [[Python]] qui lit tous les transcripts de conversation`

### Line 45

- terms: Obsidian
- before:
  `- Dans Tana ou Obsidian`
- after:
  `- Dans Tana ou [[Obsidian]]`

### Line 61

- terms: Castor
- before:
  `### Castor 🏗️ — Architecture`
- after:
  `### [[Castor]] 🏗️ — Architecture`

### Line 63

- terms: Claude
- before:
  `Le système d'Ev Chapman est un **pattern émergent**, pas conçu a priori. Il est né de la frustration (Claude qui « oubliait tout » après compaction) et a évolué organiquement. C'est exactement comme PKA : MEMORY.md est né du même besoin.`
- after:
  `Le système d'Ev Chapman est un **pattern émergent**, pas conçu a priori. Il est né de la frustration ([[Claude]] qui « oubliait tout » après compaction) et a évolué organiquement. C'est exactement comme PKA : MEMORY.md est né du même besoin.`

### Line 71

- terms: Python
- before:
  `| Automatisation | Script Python + Haiku | `pka_memory_capture.py` + Gemma3/DeepSeek |`
- after:
  `| Automatisation | Script [[Python]] + Haiku | `pka_memory_capture.py` + Gemma3/DeepSeek |`

### Line 72

- terms: Obsidian, Graphify
- before:
  `| Base de connaissances | Tana/Obsidian tags | team.db + graphify + MEMORY.md |`
- after:
  `| Base de connaissances | Tana/[[Obsidian]] tags | team.db + [[Graphify]] + MEMORY.md |`

### Line 75

- terms: Graphify
- before:
  `PKA est en avance sur tous les axes, notamment grâce à team.db (structuré) et graphify (graphe de connaissances).`
- after:
  `PKA est en avance sur tous les axes, notamment grâce à team.db (structuré) et [[Graphify]] (graphe de connaissances).`

### Line 77

- terms: Argus
- before:
  `### Argus 👁️ — Évaluation`
- after:
  `### [[Argus]] 👁️ — Évaluation`

### Line 81

- terms: Graphify
- before:
  `- Knowledge graph (graphify) vs liens manuels`
- after:
  `- Knowledge graph ([[Graphify]]) vs liens manuels`

### Line 83

- terms: Git
- before:
  `- Versioning et traçabilité (Git, MEMORY.md horodaté)`
- after:
  `- Versioning et traçabilité ([[Git]], MEMORY.md horodaté)`

### Line 103

- terms: 01_AI_IT_TOOLS
- before:
  `| **01_AI_IT_TOOLS** | 🟡 Élevé | Validation externe de l'architecture mémoire PKA |`
- after:
  `| **[[01_AI_IT_TOOLS]]** | 🟡 Élevé | Validation externe de l'architecture mémoire PKA |`

### Line 117

- terms: Graphify
- before:
  `5. **graphify** — navigation sémantique`
- after:
  `5. **[[Graphify]]** — navigation sémantique`

### Line 133

- terms: archive
- before:
  `**Valeur** : Document de validation externe. Archive dans `01_AI_IT_TOOLS/99_REFERENCES/`.`
- after:
  `**Valeur** : Document de validation externe. [[archive]] dans `01_AI_IT_TOOLS/99_REFERENCES/`.`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-07-17_dobby_analyse-loop-engineering-completive.md`

### Line 3

- terms: Dobby
- before:
  `> Dobby 🦉 — DeepSeek V4 — 2026-07-17`
- after:
  `> [[Dobby]] 🦉 — DeepSeek V4 — 2026-07-17`

### Line 23

- terms: Git
- before:
  `2. **Worktrees** — isolation parallèle (git worktree)`
- after:
  `2. **Worktrees** — isolation parallèle ([[Git]] worktree)`

### Line 29

- terms: Codex, Claude
- before:
  `Osmani note que Codex et Claude Code ont convergé sur les mêmes primitives, rendant le « loop shape » tool-agnostic. Il met en garde contre les coûts tokens et le « loopmaxxing » (lancer des loops sans stratégie).`
- after:
  `Osmani note que [[Codex]] et [[Claude]] Code ont convergé sur les mêmes primitives, rendant le « loop shape » tool-agnostic. Il met en garde contre les coûts tokens et le « loopmaxxing » (lancer des loops sans stratégie).`

### Line 33

- terms: Claude
- before:
  `Head of Claude Code chez Anthropic. Auteur de *Programming TypeScript*. Anciennement Meta/Instagram. Sa citation canonique, lors du Sequoia AI Ascent 2026 et Acquired Unplugged (2 juin 2026) :`
- after:
  `Head of [[Claude]] Code chez Anthropic. Auteur de *Programming TypeScript*. Anciennement Meta/Instagram. Sa citation canonique, lors du Sequoia AI Ascent 2026 et Acquired Unplugged (2 juin 2026) :`

### Line 35

- terms: Claude, Claude
- before:
  `> *"I don't prompt Claude anymore. I have loops that are running. They're the ones that are prompting Claude and figuring out what to do. My job is to write loops."*`
- after:
  `> *"I don't prompt [[Claude]] anymore. I have loops that are running. They're the ones that are prompting [[Claude]] and figuring out what to do. My job is to write loops."*`

### Line 51

- terms: Claude
- before:
  `- **Chaque ligne écrite par Claude Code + Opus 4.5**`
- after:
  `- **Chaque ligne écrite par [[Claude]] Code + Opus 4.5**`

### Line 54

- terms: Claude
- before:
  `- « Many mornings I wake up, and Claude already has pull requests that it came up with, verified end to end, it has screenshots for me » (Fortune Brainstorm Tech)`
- after:
  `- « Many mornings I wake up, and [[Claude]] already has pull requests that it came up with, verified end to end, it has screenshots for me » (Fortune Brainstorm Tech)`

### Line 85

- terms: Claude
- before:
  `*"Giving Claude a way to verify its own work will 2-3x the quality of the final result."*`
- after:
  `*"Giving [[Claude]] a way to verify its own work will 2-3x the quality of the final result."*`

### Line 89

- terms: Claude
- before:
  `Pour le web : Claude utilise l'extension Chrome pour ouvrir un navigateur, tester les changements UI, itérer. Décrit comme plus efficace en tokens que Playwright ou Chromium MCP.`
- after:
  `Pour le web : [[Claude]] utilise l'extension Chrome pour ouvrir un navigateur, tester les changements UI, itérer. Décrit comme plus efficace en tokens que Playwright ou Chromium MCP.`

### Line 93

- terms: Claude, Claude, Claude
- before:
  `*"Every single time Claude makes a mistake, I don't tell it to do it differently. I tell it to write it to the CLAUDE.md, or make a skill. If you can do this, then Claude can just run forever."*`
- after:
  `*"Every single time [[Claude]] makes a mistake, I don't tell it to do it differently. I tell it to write it to the [[Claude]].md, or make a skill. If you can do this, then [[Claude]] can just run forever."*`

### Line 95

- terms: Claude
- before:
  `- Son CLAUDE.md partagé fait ~2,500 tokens, mis à jour dès qu'une erreur survient`
- after:
  `- Son [[Claude]].md partagé fait ~2,500 tokens, mis à jour dès qu'une erreur survient`

### Line 96

- terms: Claude, Git
- before:
  `- Tout le repo partage un seul CLAUDE.md, commité dans git`
- after:
  `- Tout le repo partage un seul [[Claude]].md, commité dans [[Git]]`

### Line 98

- terms: Claude
- before:
  `- Pattern antérieur à Claude Code : Cherny notait les commentaires de code review récurrents dans un spreadsheet et écrivait une lint rule après 3-4 occurrences`
- after:
  `- Pattern antérieur à [[Claude]] Code : Cherny notait les commentaires de code review récurrents dans un spreadsheet et écrivait une lint rule après 3-4 occurrences`

### Line 112

- terms: Claude
- before:
  `Cat Wu (engineering lead Claude Code chez Anthropic) décrit deux routines « watch-for-work » :`
- after:
  `Cat Wu (engineering lead [[Claude]] Code chez Anthropic) décrit deux routines « watch-for-work » :`

### Line 127

- terms: Claude
- before:
  `| CLAUDE.md (~2.5k tokens) | MEMORY.md + team.db + State files + thread files | Base de données relationnelle vs fichier texte |`
- after:
  `| [[Claude]].md (~2.5k tokens) | MEMORY.md + team.db + State files + thread files | Base de données relationnelle vs fichier texte |`

### Line 130

- terms: Forge, Sigma
- before:
  `| `/goal` (run until condition) | Les 6 loops (forge, bench, edge-ai, seo, sigma, arbor) | Pattern AutoResearch 3 fichiers + arbres d'hypothèses |`
- after:
  `| `/goal` (run until condition) | Les 6 loops ([[Forge]], bench, edge-ai, seo, [[Sigma]], arbor) | Pattern AutoResearch 3 fichiers + arbres d'hypothèses |`

### Line 133

- terms: Git
- before:
  `| git worktrees | agent_open (sessions isolées) | Isolation native |`
- after:
  `| [[Git]] worktrees | agent_open (sessions isolées) | Isolation native |`

### Line 134

- terms: Git, SQLite
- before:
  `| MCP connectors | pka--* (filesystem, git, github, gcalendar, sqlite) | Connecteurs métier |`
- after:
  `| MCP connectors | pka--* (filesystem, [[Git]], github, gcalendar, [[SQLite]]) | Connecteurs métier |`

### Line 145

- terms: Forge
- before:
  `**C'est le gap le plus profond.** Les loops PKA sont **déclenchées par l'humain** (« forge loop », « bench loop »). Les loops Cherny/Wu sont **déclenchées par des événements externes** — un nouveau ticket GitHub, un commentaire Slack, un bug report. La loop ne dort pas, elle écoute.`
- after:
  `**C'est le gap le plus profond.** Les loops PKA sont **déclenchées par l'humain** (« [[Forge]] loop », « bench loop »). Les loops Cherny/Wu sont **déclenchées par des événements externes** — un nouveau ticket GitHub, un commentaire Slack, un bug report. La loop ne dort pas, elle écoute.`

### Line 150

- terms: Claude, Dobby
- before:
  `Cherny : *"Every mistake → CLAUDE.md or skill."* PKA a `pka_memory_capture.py` et `pka_memory_nudge.py` mais le flux « erreur → règle durable » n'est pas aussi serré. Quand Dobby se trompe, est-ce qu'une règle est automatiquement écrite dans SOUL.md ou un skill ?`
- after:
  `Cherny : *"Every mistake → [[Claude]].md or skill."* PKA a `pka_memory_capture.py` et `pka_memory_nudge.py` mais le flux « erreur → règle durable » n'est pas aussi serré. Quand [[Dobby]] se trompe, est-ce qu'une règle est automatiquement écrite dans SOUL.md ou un skill ?`

### Line 172

- terms: Claude, Dobby
- before:
  `Le compound Cherny est le plus puissant : *"If you can do this, then Claude can just run forever."* PKA a les outils mais pas le réflexe systématique. Proposer un workflow : à chaque erreur de Dobby, écrire automatiquement dans SOUL.md ou créer/mettre à jour un skill.`
- after:
  `Le compound Cherny est le plus puissant : *"If you can do this, then [[Claude]] can just run forever."* PKA a les outils mais pas le réflexe systématique. Proposer un workflow : à chaque erreur de [[Dobby]], écrire automatiquement dans SOUL.md ou créer/mettre à jour un skill.`

### Line 188

- terms: Dobby
- before:
  `| 🟡 P1 | **Compound mémoire** | Workflow : erreur Dobby → proposition règle SOUL.md/skill → validation JC → commit | 3h |`
- after:
  `| 🟡 P1 | **Compound mémoire** | Workflow : erreur [[Dobby]] → proposition règle SOUL.md/skill → validation JC → commit | 3h |`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-07-17_dobby_analyse-loop-engineering.md`

### Line 3

- terms: Dobby
- before:
  `> Dobby 🦉 — DeepSeek V4 — 2026-07-17`
- after:
  `> [[Dobby]] 🦉 — DeepSeek V4 — 2026-07-17`

### Line 5

- terms: Forge
- before:
  `> Validé par : Forge 🔨 (analyse technique), web (DuckDuckGo)`
- after:
  `> Validé par : [[Forge]] 🔨 (analyse technique), web (DuckDuckGo)`

### Line 11

- terms: Claude
- before:
  `Le transcript décrit le « Loop Engineering », un paradigme d'interaction IA formalisé entre le 7 et le 8 juin 2026 par trois figures : **Peter Steinberger** (OpenClaw), **Addy Osmani** (Google), et **Boris Cherny** (Anthropic, Claude Code). L'idée centrale : remplacer le prompt engineering (échange unique humain→IA) par des boucles autonomes où l'IA tourne jusqu'à atteindre un objectif vérifié.`
- after:
  `Le transcript décrit le « Loop Engineering », un paradigme d'interaction IA formalisé entre le 7 et le 8 juin 2026 par trois figures : **Peter Steinberger** (OpenClaw), **Addy Osmani** (Google), et **Boris Cherny** (Anthropic, [[Claude]] Code). L'idée centrale : remplacer le prompt engineering (échange unique humain→IA) par des boucles autonomes où l'IA tourne jusqu'à atteindre un objectif vérifié.`

### Line 23

- terms: Codex, Claude
- before:
  `| **Skills** | Connaissances projet codifiées, $skill-name | 50+ skills PKA (SKILL.md), format identique à Codex/Claude | ✅ Complet |`
- after:
  `| **Skills** | Connaissances projet codifiées, $skill-name | 50+ skills PKA (SKILL.md), format identique à [[Codex]]/[[Claude]] | ✅ Complet |`

### Line 24

- terms: Git, SQLite
- before:
  `| **Plugins/Connectors** | MCP, connecteurs outils externes | MCP pka--* (filesystem, git, github, gcalendar, sqlite) | ✅ Avancé |`
- after:
  `| **Plugins/Connectors** | MCP, connecteurs outils externes | MCP pka--* (filesystem, [[Git]], github, gcalendar, [[SQLite]]) | ✅ Avancé |`

### Line 36

- terms: Forge, Forge
- before:
  `| **forge-loop** | « forge loop », « code loop » | Code → review → score < 4/5 → auto-fix → repush | Forge 🔨 |`
- after:
  `| **forge-loop** | « [[Forge]] loop », « code loop » | Code → review → score < 4/5 → auto-fix → repush | [[Forge]] 🔨 |`

### Line 38

- terms: Musaraigne
- before:
  `| **edge-ai-loop** | « edge ai loop », « TinyML loop » | Dataset → Edge Impulse → accuracy/latence → commit si mieux | Musaraigne 🦇 |`
- after:
  `| **edge-ai-loop** | « edge ai loop », « TinyML loop » | Dataset → Edge Impulse → accuracy/latence → commit si mieux | [[Musaraigne]] 🦇 |`

### Line 39

- terms: Trace
- before:
  `| **seo-loop** | « seo loop », « optimise SEO » | Page → audit → score < seuil → optimise → re-audit | Trace 📊 |`
- after:
  `| **seo-loop** | « seo loop », « optimise SEO » | Page → audit → score < seuil → optimise → re-audit | [[Trace]] 📊 |`

### Line 40

- terms: Sigma, Sigma
- before:
  `| **sigma-loop** | « sigma loop », « valide données » | Données → backtesting → écart → ajuste modèle | Sigma 📈 |`
- after:
  `| **sigma-loop** | « [[Sigma]] loop », « valide données » | Données → backtesting → écart → ajuste modèle | [[Sigma]] 📈 |`

### Line 41

- terms: Dobby
- before:
  `| **arbor-research** | « arbor loop », « recherche autonome » | Hypothèse → expérience → insight → décision (arbre cumulatif) | Dobby 🦉 |`
- after:
  `| **arbor-research** | « arbor loop », « recherche autonome » | Hypothèse → expérience → insight → décision (arbre cumulatif) | [[Dobby]] 🦉 |`

### Line 49

- terms: SQLite
- before:
  `1. **Mémoire externe structurée** — Pas juste un fichier markdown : `team.db` (SQLite avec FTS5), `MEMORY.md` (journal), State files (hardware, projets, priorités). Le Loop Engineering d'Osmani mentionne « a markdown file » — PKA a une base de données relationnelle.`
- after:
  `1. **Mémoire externe structurée** — Pas juste un fichier markdown : `team.db` ([[SQLite]] avec FTS5), `MEMORY.md` (journal), State files (hardware, projets, priorités). Le Loop Engineering d'Osmani mentionne « a markdown file » — PKA a une base de données relationnelle.`

### Line 59

- terms: Forge, Claude
- before:
  `Aujourd'hui, lancer une loop PKA nécessite de connaître le skill exact et son déclencheur (« forge loop », « bench loop », etc.). Le transcript montre Claude Code avec `/goal` et `/loop` comme primitives natives. PKA devrait avoir une commande unifiée :`
- after:
  `Aujourd'hui, lancer une loop PKA nécessite de connaître le skill exact et son déclencheur (« [[Forge]] loop », « bench loop », etc.). Le transcript montre [[Claude]] Code avec `/goal` et `/loop` comme primitives natives. PKA devrait avoir une commande unifiée :`

### Line 74

- terms: Claude
- before:
  `Le transcript montre Claude Code qui propose de continuer la loop après fermeture de session. PKA n'a pas ça — une loop s'arrête avec la session. `automation_create` + `task_create` pourraient servir de base.`
- after:
  `Le transcript montre [[Claude]] Code qui propose de continuer la loop après fermeture de session. PKA n'a pas ça — une loop s'arrête avec la session. `automation_create` + `task_create` pourraient servir de base.`

### Line 97

- terms: Forge
- before:
  `| 🔴 P0 | Créer commande `/loop` unifiée (wrapper skills existants) | Forge | 21 juillet |`
- after:
  `| 🔴 P0 | Créer commande `/loop` unifiée (wrapper skills existants) | [[Forge]] | 21 juillet |`

### Line 98

- terms: Dobby, Forge
- before:
  `| 🟡 P1 | Spécifier orchestration cross-loop (event triggers) | Dobby + Forge | 31 juillet |`
- after:
  `| 🟡 P1 | Spécifier orchestration cross-loop (event triggers) | [[Dobby]] + [[Forge]] | 31 juillet |`

### Line 99

- terms: Forge
- before:
  `| 🟡 P1 | Dashboard supervision loops (HTML statique) | Forge | 31 juillet |`
- after:
  `| 🟡 P1 | Dashboard supervision loops (HTML statique) | [[Forge]] | 31 juillet |`

### Line 100

- terms: Forge
- before:
  `| ⚪ P2 | Loop persistence post-session (automation_create) | Forge | Août |`
- after:
  `| ⚪ P2 | Loop persistence post-session (automation_create) | [[Forge]] | Août |`

### Line 110

- terms: Claude, Claude
- before:
  `| Boris Cherny (Anthropic) — « I don't prompt Claude anymore » | Claude Code creator, VentureBeat, GitHub cocodedk | ✅ Confirmé |`
- after:
  `| Boris Cherny (Anthropic) — « I don't prompt [[Claude]] anymore » | [[Claude]] Code creator, VentureBeat, GitHub cocodedk | ✅ Confirmé |`

### Line 111

- terms: Claude, Claude
- before:
  `| Claude Code — commandes /goal et /loop | Documentation Claude Code | ✅ Confirmé |`
- after:
  `| [[Claude]] Code — commandes /goal et /loop | Documentation [[Claude]] Code | ✅ Confirmé |`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-10-22_dobby_veille-potentialites.md`

### Line 2

- terms: Dobby
- before:
  `> 2026-10-22 · Dobby 🦉 · source : veille web (MCP, mémoire agent, orchestration, observabilité)`
- after:
  `> 2026-10-22 · [[Dobby]] 🦉 · source : veille web (MCP, mémoire agent, orchestration, observabilité)`

### Line 8

- terms: Dobby
- before:
  `| Orchestration | Dobby + 31 spécialistes, `team.db`, sub-agents |`
- after:
  `| Orchestration | [[Dobby]] + 31 spécialistes, `team.db`, sub-agents |`

### Line 13

- terms: Graphify
- before:
  `| Graphe | graphify (25 685 nœuds) |`
- after:
  `| Graphe | [[Graphify]] (25 685 nœuds) |`

### Line 34

- terms: Jade
- before:
  `- 50 à 100 questions réelles sur notre corpus (ex. « quel modèle pour la traduction Jade ? »,`
- after:
  `- 50 à 100 questions réelles sur notre corpus (ex. « quel modèle pour la traduction [[Jade]] ? »,`

### Line 62

- terms: Git
- before:
  `3. **Principe de moindre privilège** : les serveurs d'écriture (git, filesystem, plane) en`
- after:
  `3. **Principe de moindre privilège** : les serveurs d'écriture ([[Git]], filesystem, plane) en`

### Line 98

- terms: LoRa
- before:
  `(Hermes, OpenClaw, Letta) ou pour l'entraînement LoRA M1.`
- after:
  `(Hermes, OpenClaw, Letta) ou pour l'entraînement [[LoRa]] M1.`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-11-30_dobby_mobile_optimisation-tokens-et-installation.md`

### Line 1

- terms: Dobby
- before:
  `# Dobby mobile — optimisation des tokens et procédure d’installation`
- after:
  `# [[Dobby]] mobile — optimisation des tokens et procédure d’installation`

### Line 3

- terms: Dobby
- before:
  `> 2026-11-30 · Dobby · Projet `01_AI_IT_TOOLS``
- after:
  `> 2026-11-30 · [[Dobby]] · Projet `01_AI_IT_TOOLS``

### Line 9

- terms: Dobby
- before:
  `L’objectif est de dialoguer avec Dobby depuis un iPhone ou un iPad, hors du bureau, avec :`
- after:
  `L’objectif est de dialoguer avec [[Dobby]] depuis un iPhone ou un iPad, hors du bureau, avec :`

### Line 34

- terms: Dobby
- before:
  `Kiro de Renaud Dékode n’est pas retenu pour ce besoin : sa version documentée fonctionne dans un navigateur et ne fournit pas nativement l’agent Dobby distant, son espace de travail ou CarPlay.`
- after:
  `Kiro de Renaud Dékode n’est pas retenu pour ce besoin : sa version documentée fonctionne dans un navigateur et ne fournit pas nativement l’agent [[Dobby]] distant, son espace de travail ou CarPlay.`

### Line 128

- terms: Tailscale
- before:
  `| Exécution et fichiers conservés sur le M5 | Le M5 doit être allumé, non en veille et joignable | Surveiller Tailscale, la veille et la disponibilité du service |`
- after:
  `| Exécution et fichiers conservés sur le M5 | Le M5 doit être allumé, non en veille et joignable | Surveiller [[Tailscale]], la veille et la disponibilité du service |`

### Line 129

- terms: Tailscale
- before:
  `| Accès distant sans exposition publique | Une mauvaise configuration réseau ou d’authentification créerait un risque | Appairage, accès limité à Tailscale et lecture seule au premier pilote |`
- after:
  `| Accès distant sans exposition publique | Une mauvaise configuration réseau ou d’authentification créerait un risque | Appairage, accès limité à [[Tailscale]] et lecture seule au premier pilote |`

### Line 131

- terms: Dobby
- before:
  `| Siri permet un déclenchement vocal simple | La passerelle Dobby sécurisée n’existe pas encore et le dialogue reste tour par tour | Développement limité puis test dans le véhicule à l’arrêt |`
- after:
  `| Siri permet un déclenchement vocal simple | La passerelle [[Dobby]] sécurisée n’existe pas encore et le dialogue reste tour par tour | Développement limité puis test dans le véhicule à l’arrêt |`

### Line 140

- terms: Tailscale
- before:
  `- Tailscale actif ;`
- after:
  `- [[Tailscale]] actif ;`

### Line 148

- terms: Tailscale
- before:
  `- Tailscale installé et connecté ;`
- after:
  `- [[Tailscale]] installé et connecté ;`

### Line 152

- terms: Tailscale
- before:
  `L’appairage initial de Cherry Studio doit être réalisé sur le même réseau local que le M5. Le fonctionnement ultérieur via Tailscale devra être testé réellement.`
- after:
  `L’appairage initial de Cherry Studio doit être réalisé sur le même réseau local que le M5. Le fonctionnement ultérieur via [[Tailscale]] devra être testé réellement.`

### Line 213

- terms: Tailscale
- before:
  `1. Vérifier que Tailscale est actif sur le M5 et l’iPhone.`
- after:
  `1. Vérifier que [[Tailscale]] est actif sur le M5 et l’iPhone.`

### Line 217

- terms: Tailscale
- before:
  `5. Répéter le test sur l’iPad après avoir reconnecté Tailscale.`
- after:
  `5. Répéter le test sur l’iPad après avoir reconnecté [[Tailscale]].`

### Line 236

- terms: Dobby
- before:
  `Cette phase est **à développer** : la passerelle Dobby authentifiée n’existe pas encore.`
- after:
  `Cette phase est **à développer** : la passerelle [[Dobby]] authentifiée n’existe pas encore.`

### Line 238

- terms: Tailscale
- before:
  `1. Créer un service sur le M5, joignable uniquement via Tailscale.`
- after:
  `1. Créer un service sur le M5, joignable uniquement via [[Tailscale]].`

### Line 240

- terms: Dobby
- before:
  `3. Relier ce service à une session Dobby utilisant le bootstrap complet.`
- after:
  `3. Relier ce service à une session [[Dobby]] utilisant le bootstrap complet.`

### Line 243

- terms: Dobby
- before:
  `6. Tester « Dis Siri, Dobby » sur l’iPhone, puis avec les commandes vocales du véhicule à l’arrêt.`
- after:
  `6. Tester « Dis Siri, [[Dobby]] » sur l’iPhone, puis avec les commandes vocales du véhicule à l’arrêt.`

### Line 244

- terms: Dobby
- before:
  `7. Commencer par un dialogue tour par tour ; ne pas promettre l’écoute continue ou l’interruption naturelle de Dobby.`
- after:
  `7. Commencer par un dialogue tour par tour ; ne pas promettre l’écoute continue ou l’interruption naturelle de [[Dobby]].`

### Line 248

- terms: Apple
- before:
  `Une future application CarPlay conversationnelle native nécessiterait iOS 26.4 ou ultérieur et l’autorisation Apple correspondante. Elle n’est pas nécessaire pour le premier pilote.`
- after:
  `Une future application CarPlay conversationnelle native nécessiterait iOS 26.4 ou ultérieur et l’autorisation [[Apple]] correspondante. Elle n’est pas nécessaire pour le premier pilote.`

### Line 256

- terms: Dobby
- before:
  `- Dobby donne les projets actifs et l’inbox après lecture des fichiers courants ;`
- after:
  `- [[Dobby]] donne les projets actifs et l’inbox après lecture des fichiers courants ;`

### Line 260

- terms: Tailscale
- before:
  `- une demande distante aboutit en 4G/5G avec Tailscale ;`
- after:
  `- une demande distante aboutit en 4G/5G avec [[Tailscale]] ;`

### Line 295

- terms: Tailscale
- before:
  `- Test Tailscale hors du bureau : à réaliser.`
- after:
  `- Test [[Tailscale]] hors du bureau : à réaliser.`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/2026-11-30_dobby_pocket-launcher-apports-installation.md`

### Line 1

- terms: Dobby
- before:
  `# Dobby Pocket & mobile — apports, défauts et procédure d'installation`
- after:
  `# [[Dobby]] Pocket & mobile — apports, défauts et procédure d'installation`

### Line 3

- terms: Dobby
- before:
  `> 2026-11-30 · Dobby · Projet `01_AI_IT_TOOLS``
- after:
  `> 2026-11-30 · [[Dobby]] · Projet `01_AI_IT_TOOLS``

### Line 15

- terms: Dobby
- before:
  `Dialoguer avec Dobby hors du bureau (iPhone / iPad), en voix mains-libres (CarPlay), avec un`
- after:
  `Dialoguer avec [[Dobby]] hors du bureau (iPhone / iPad), en voix mains-libres (CarPlay), avec un`

### Line 16

- terms: Dobby
- before:
  `bootstrap complet, en maîtrisant coût et latence. Réponse de cette session : Dobby est **texte`
- after:
  `bootstrap complet, en maîtrisant coût et latence. Réponse de cette session : [[Dobby]] est **texte`

### Line 24

- terms: Dobby
- before:
  `| Prompt mobile (voix) | `JCH_Inbox/99_SYSTEM/dobby-mobile-prompt.md` | Dobby conversationnel, sans workspace, optimisé voix |`
- after:
  `| Prompt mobile (voix) | `JCH_Inbox/99_SYSTEM/dobby-mobile-prompt.md` | [[Dobby]] conversationnel, sans workspace, optimisé voix |`

### Line 25

- terms: Dobby
- before:
  `| Prompt pocket (terminal) | `JCH_Inbox/99_SYSTEM/dobby-pocket-prompt.md` | Dobby léger, outils disponibles, contexte réduit |`
- after:
  `| Prompt pocket (terminal) | `JCH_Inbox/99_SYSTEM/dobby-pocket-prompt.md` | [[Dobby]] léger, outils disponibles, contexte réduit |`

### Line 38

- terms: Dobby
- before:
  `- **Dobby hors bureau** : un seul condensé (~10 Ko) porte l'identité, les règles absolues, le`
- after:
  `- **[[Dobby]] hors bureau** : un seul condensé (~10 Ko) porte l'identité, les règles absolues, le`

### Line 42

- terms: Dobby
- before:
  `- **Lancement léger** : `./bin/dobby.sh --pocket` démarre Dobby sans régénérer le bootstrap`
- after:
  `- **Lancement léger** : `./bin/dobby.sh --pocket` démarre [[Dobby]] sans régénérer le bootstrap`

### Line 51

- terms: Apple
- before:
  `- **CarPlay verrouillé sur Siri** : Apple n'a pas encore ouvert CarPlay aux IA vocales tierces.`
- after:
  `- **CarPlay verrouillé sur Siri** : [[Apple]] n'a pas encore ouvert CarPlay aux IA vocales tierces.`

### Line 57

- terms: Dobby
- before:
  `  fichiers — Dobby « de poche » conseille et prépare, il n'opère pas.`
- after:
  `  fichiers — [[Dobby]] « de poche » conseille et prépare, il n'opère pas.`

### Line 90

- terms: Dobby
- before:
  `   - **Cherry Studio mobile** (TestFlight officiel) : créer un agent « Dobby ».`
- after:
  `   - **Cherry Studio mobile** (TestFlight officiel) : créer un agent « [[Dobby]] ».`

### Line 97

- terms: Dobby
- before:
  `4. Tester une dictée ; vérifier que Dobby répond par « JC, » et reste concis.`
- after:
  `4. Tester une dictée ; vérifier que [[Dobby]] répond par « JC, » et reste concis.`

### Line 103

- terms: Dobby
- before:
  `1. Créer un raccourci Siri « Dobby » : action « Dicter du texte » → action « Récupérer le contenu`
- after:
  `1. Créer un raccourci Siri « [[Dobby]] » : action « Dicter du texte » → action « Récupérer le contenu`

### Line 107

- terms: Dobby
- before:
  `3. Activer « Hey Siri » + autoriser le raccourci en CarPlay (bouton volant → « Dis Siri, Dobby… »).`
- after:
  `3. Activer « Hey Siri » + autoriser le raccourci en CarPlay (bouton volant → « Dis Siri, [[Dobby]]… »).`

### Line 123

- terms: Dobby
- before:
  `  tel quel en voix ; pas besoin d'un modèle audio séparé pour « être Dobby ».`
- after:
  `  tel quel en voix ; pas besoin d'un modèle audio séparé pour « être [[Dobby]] ».`

### Line 127

- terms: Apple
- before:
  `- **CarPlay = Siri-only tant qu'Apple n'ouvre pas CarPlay aux IA tierces** (annoncé, pas livré).`
- after:
  `- **CarPlay = Siri-only tant qu'[[Apple]] n'ouvre pas CarPlay aux IA tierces** (annoncé, pas livré).`

### Line 129

- terms: Dobby
- before:
  `*Document généré par Dobby 🦉 — 2026-11-30.*`
- after:
  `*Document généré par [[Dobby]] 🦉 — 2026-11-30.*`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_INBOX_NOTES/2026-05-18_1_npm_easiest_if_you_already_use_Node_The_package_downloads.md`

### Line 3

- terms: Apple
- before:
  `> Exporté depuis Apple Notes — créé le ?, modifié le 2026-05-18 09:43`
- after:
  `> Exporté depuis [[Apple]] Notes — créé le ?, modifié le 2026-05-18 09:43`

### Line 23

- terms: Docker
- before:
  `# 5. Docker — prebuilt release image.`
- after:
  `# 5. [[Docker]] — prebuilt release image.`

### Line 24

- terms: Docker
- before:
  `docker volume create deepseek-tui-home`
- after:
  `[[Docker]] volume create deepseek-tui-home`

### Line 25

- terms: Docker
- before:
  `docker run --rm -it \`
- after:
  `[[Docker]] run --rm -it \`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_INBOX_NOTES/2026-05-19_IT_TOOLS.md`

### Line 3

- terms: Apple
- before:
  `> Exporté depuis Apple Notes — créé le ?, modifié le 2026-05-19 05:40`
- after:
  `> Exporté depuis [[Apple]] Notes — créé le ?, modifié le 2026-05-19 05:40`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_INBOX_NOTES/2026-06-02_Guide_dOptimisation_LLM_Local_pour_MacBook_M1_32_Go_Projets.md`

### Line 3

- terms: Apple
- before:
  `> Exporté depuis Apple Notes — créé le ?, modifié le 2026-06-02 11:37`
- after:
  `> Exporté depuis [[Apple]] Notes — créé le ?, modifié le 2026-06-02 11:37`

### Line 7

- terms: Raspberry Pi
- before:
  `Ce guide regroupe les stratégies d'optimisation et la sélection des meilleurs modèles d'Intelligence Artificielle à exécuter localement sur un MacBook M1 équipé de 32 Go de RAM unifiée, avec une spécialisation pour la gestion de projets électroniques et la domotique (Home Assistant / Raspberry Pi).`
- after:
  `Ce guide regroupe les stratégies d'optimisation et la sélection des meilleurs modèles d'Intelligence Artificielle à exécuter localement sur un MacBook M1 équipé de 32 Go de RAM unifiée, avec une spécialisation pour la gestion de projets électroniques et la domotique (Home Assistant / [[Raspberry Pi]]).`

### Line 41

- terms: Raspberry Pi
- before:
  `## 3. Spécialisation : Écosystème Home Assistant & Raspberry Pi`
- after:
  `## 3. Spécialisation : Écosystème Home Assistant & [[Raspberry Pi]]`

### Line 49

- terms: ESP32
- before:
  `| **Création de Nodes Capteurs (ESPHome)** | `Qwen2.5-Coder-14B-Instruct` | Si vous créez vos propres capteurs IoT avec des puces ESP32/ESP8266, ce modèle excelle pour générer les fichiers de configuration ESPHome, incluant les intégrations de capteurs spécifiques en I2C ou SPI. |`
- after:
  `| **Création de Nodes Capteurs (ESPHome)** | `Qwen2.5-Coder-14B-Instruct` | Si vous créez vos propres capteurs IoT avec des puces [[ESP32]]/ESP8266, ce modèle excelle pour générer les fichiers de configuration ESPHome, incluant les intégrations de capteurs spécifiques en I2C ou SPI. |`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_INBOX_NOTES/2026-06-03_Pour_utiliser_votre_clé_API_NVIDIA_gratuitement_dans_VS_Code_la_méthode.md`

### Line 3

- terms: Apple
- before:
  `> Exporté depuis Apple Notes — créé le ?, modifié le 2026-06-03 08:50`
- after:
  `> Exporté depuis [[Apple]] Notes — créé le ?, modifié le 2026-06-03 08:50`

### Line 38

- terms: Python
- before:
  `Pourriez-vous me dire quel modèle spécifique vous avez choisi sur le catalogue NVIDIA, ou souhaitez-vous des exemples de code pour utiliser cette clé directement dans un script Python / JavaScript au lieu d'une extension ?`
- after:
  `Pourriez-vous me dire quel modèle spécifique vous avez choisi sur le catalogue NVIDIA, ou souhaitez-vous des exemples de code pour utiliser cette clé directement dans un script [[Python]] / JavaScript au lieu d'une extension ?`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_INBOX_NOTES/2026-06-05_Screenshot_2026-06-05_at_194700png.md`

### Line 3

- terms: Apple
- before:
  `> Exporté depuis Apple Notes — créé le ?, modifié le 2026-06-05 18:05`
- after:
  `> Exporté depuis [[Apple]] Notes — créé le ?, modifié le 2026-06-05 18:05`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_INBOX_NOTES/2026-06-10_Procurement.md`

### Line 3

- terms: Apple
- before:
  `> Exporté depuis Apple Notes — créé le ?, modifié le 2026-06-10 18:05`
- after:
  `> Exporté depuis [[Apple]] Notes — créé le ?, modifié le 2026-06-10 18:05`

### Line 7

- terms: Pi
- before:
  `1 Xrapsberry pi 5 4gb`
- after:
  `1 Xrapsberry [[Pi]] 5 4gb`

### Line 8

- terms: Pi
- before:
  `1 Xraspberry pi 27W usb-c power supply`
- after:
  `1 Xraspberry [[Pi]] 27W usb-c power supply`

### Line 10

- terms: Arduino, Raspberry Pi
- before:
  `1XMiuzei Starter Kit for Arduino Projects Electronics Kit with Breadboard with 58 Lessons, 235 Component LCD Screen, Plug-in Board, Sensors, Relays, GPIO Extension, for Raspberry Pi Course`
- after:
  `1XMiuzei Starter Kit for [[Arduino]] Projects Electronics Kit with Breadboard with 58 Lessons, 235 Component LCD Screen, Plug-in Board, Sensors, Relays, GPIO Extension, for [[Raspberry Pi]] Course`

### Line 12

- terms: ESP32, ESP32, Arduino
- before:
  `Lot de 2 modules DevKitC-1 ESP32 S3 N16R8 pour cartes de développement ESP32 S3 avec WiFi, Bluetooth 5.0 pour Arduino, avec interface d'antenne`
- after:
  `Lot de 2 modules DevKitC-1 [[ESP32]] S3 N16R8 pour cartes de développement [[ESP32]] S3 avec WiFi, Bluetooth 5.0 pour [[Arduino]], avec interface d'antenne`

### Line 13

- terms: Raspberry Pi 5
- before:
  `Hsthe Sea Refroidisseur actif pour Raspberry Pi 5 4 Go/8 Go avec ventilateur PWM et dissipateur thermique en aluminium (argent)`
- after:
  `Hsthe Sea Refroidisseur actif pour [[Raspberry Pi 5]] 4 Go/8 Go avec ventilateur PWM et dissipateur thermique en aluminium (argent)`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_INBOX_NOTES/Yes, you can both find out-of-the-box AI procurement agents specifically….md`

### Line 2

- terms: n8n
- before:
  `> **Dernière vérification :** 2026-07-06 — contenu toujours pertinent (Kavida.ai, PartsAgent, Evolinq, CrewAI, n8n)`
- after:
  `> **Dernière vérification :** 2026-07-06 — contenu toujours pertinent (Kavida.ai, PartsAgent, Evolinq, CrewAI, [[n8n]])`

### Line 17

- terms: Python
- before:
  `If you have some Python [[knowledge]], you can orchestrate multi-agent systems using free frameworks. A standard configuration involves creating a team of distinct agents: [17, 18, 19, 20]  `
- after:
  `If you have some [[Python]] [[knowledge]], you can orchestrate multi-agent systems using free frameworks. A standard configuration involves creating a team of distinct agents: [17, 18, 19, 20]  `

### Line 30

- terms: n8n
- before:
  `* **n8n**: A free, open-source workflow automation platform. You can set up a visual node workflow where an AI node reads incoming emails from component vendors, matches them to your database, and flags shortages. [25, 26]  `
- after:
  `* **[[n8n]]**: A free, open-source workflow automation platform. You can set up a visual node workflow where an AI node reads incoming emails from component vendors, matches them to your database, and flags shortages. [25, 26]  `

### Line 35

- terms: n8n
- before:
  `| Metric [8, 9, 10, 21, 25] | Developing Your Own (e.g., CrewAI / n8n) | Out-of-the-Box Software (e.g., Kavida / PartsAgent) |`
- after:
  `| Metric [8, 9, 10, 21, 25] | Developing Your Own (e.g., CrewAI / [[n8n]]) | Out-of-the-Box Software (e.g., Kavida / PartsAgent) |`

### Line 73

- terms: n8n
- before:
  `Pour une petite entreprise en Belgique qui s'approvisionne principalement auprès de géants mondiaux (**DigiKey**, **Mouser**), de places de marché généralistes (**AliExpress**, **Amazon**) et potentiellement de distributeurs locaux européens (comme *Farnell*, *RS Components* ou *Rutronik*), l'approche idéale consiste à utiliser un **système d'agent IA basé sur des flux de travail (Workflow Automation) avec un outil comme n8n**. [1]  `
- after:
  `Pour une petite entreprise en Belgique qui s'approvisionne principalement auprès de géants mondiaux (**DigiKey**, **Mouser**), de places de marché généralistes (**AliExpress**, **Amazon**) et potentiellement de distributeurs locaux européens (comme *Farnell*, *RS Components* ou *Rutronik*), l'approche idéale consiste à utiliser un **système d'agent IA basé sur des flux de travail (Workflow Automation) avec un outil comme [[n8n]]**. [1]  `

### Line 101

- terms: n8n
- before:
  `## 🔧 La Solution Recommandée : Un Agent IA sur n8n (Gratuit / Low-Cost) [6]  `
- after:
  `## 🔧 La Solution Recommandée : Un Agent IA sur [[n8n]] (Gratuit / Low-Cost) [6]  `

### Line 102

- terms: n8n
- before:
  `n8n est une plateforme d'automatisation open-source (avec une version gratuite ou un cloud très abordable) qui intègre nativement des **nœuds d'Agents IA (Advanced AI)**. Elle est particulièrement populaire en Europe pour respecter le RGPD. [2]  `
- after:
  `[[n8n]] est une plateforme d'automatisation open-source (avec une version gratuite ou un cloud très abordable) qui intègre nativement des **nœuds d'Agents IA (Advanced AI)**. Elle est particulièrement populaire en Europe pour respecter le RGPD. [2]  `

### Line 107

- terms: Claude
- before:
  `Un nœud d'IA (utilisant le modèle de votre choix, par exemple *OpenAI Claude 3.5 Sonnet* ou *GPT-4o*) lit le fichier. Sa mission : **Isoler le MPN (Manufacturer Part Number)** et la quantité demandée. [7]  `
- after:
  `Un nœud d'IA (utilisant le modèle de votre choix, par exemple *OpenAI [[Claude]] 3.5 Sonnet* ou *GPT-4o*) lit le fichier. Sa mission : **Isoler le MPN (Manufacturer Part Number)** et la quantité demandée. [7]  `

### Line 124

- terms: n8n
- before:
  `* **Respect de la conformité européenne** : En utilisant votre propre instance n8n ou des scripts locaux, vos données clients et vos secrets de fabrication (BOM de prototypes) restent confidentiels. [9]  `
- after:
  `* **Respect de la conformité européenne** : En utilisant votre propre instance [[n8n]] ou des scripts locaux, vos données clients et vos secrets de fabrication (BOM de prototypes) restent confidentiels. [9]  `

### Line 130

- terms: n8n
- before:
  `* Disposez-vous de **compétences de base en interne** (un profil technique capable d'ouvrir un compte API chez DigiKey ou d'installer un outil comme n8n) ?  `
- after:
  `* Disposez-vous de **compétences de base en interne** (un profil technique capable d'ouvrir un compte API chez DigiKey ou d'installer un outil comme [[n8n]]) ?  `

### Line 144

- terms: n8n
- before:
  `Si votre équipe ne connaît pas n8n et manque de temps pour se former, il faut écarter l'option du développement sur mesure. La meilleure approche consiste à utiliser des **outils "Zero-Code" (prêts à l'emploi) basés sur l'IA**, ou des solutions de **recherche de composants déjà unifiées** qui ne demandent aucune compétence technique.  `
- after:
  `Si votre équipe ne connaît pas [[n8n]] et manque de temps pour se former, il faut écarter l'option du développement sur mesure. La meilleure approche consiste à utiliser des **outils "Zero-Code" (prêts à l'emploi) basés sur l'IA**, ou des solutions de **recherche de composants déjà unifiées** qui ne demandent aucune compétence technique.  `

### Line 145

- terms: n8n
- before:
  `Si votre équipe ne connaît pas n8n et manque de temps pour se former, il faut écarter l'option du développement sur mesure. La meilleure approche consiste à utiliser des **outils "Zero-Code" (prêts à l'emploi) basés sur l'IA**, ou des solutions de **recherche de composants déjà unifiées** qui ne demandent aucune compétence technique.  `
- after:
  `Si votre équipe ne connaît pas [[n8n]] et manque de temps pour se former, il faut écarter l'option du développement sur mesure. La meilleure approche consiste à utiliser des **outils "Zero-Code" (prêts à l'emploi) basés sur l'IA**, ou des solutions de **recherche de composants déjà unifiées** qui ne demandent aucune compétence technique.  `

### Line 154

- terms: Claude
- before:
  `## Option 2 : Créer un custom "GPT" ou "Claude Project" (15 minutes de configuration)  `
- after:
  `## Option 2 : Créer un custom "GPT" ou "[[Claude]] Project" (15 minutes de configuration)  `

### Line 155

- terms: ChatGPT, Claude
- before:
  `Si vous payez déjà un abonnement à **ChatGPT Plus** ou **Claude Pro**, vous pouvez configurer un mini-agent privé sans aucune ligne de code.  `
- after:
  `Si vous payez déjà un abonnement à **[[ChatGPT]] Plus** ou **[[Claude]] Pro**, vous pouvez configurer un mini-agent privé sans aucune ligne de code.  `

### Line 162

- terms: ChatGPT, Claude
- before:
  `1. Créez un **Custom GPT** (dans ChatGPT) ou un **Project** (dans Claude).  `
- after:
  `1. Créez un **Custom GPT** (dans [[ChatGPT]]) ou un **Project** (dans [[Claude]]).  `

### Line 176

- terms: ChatGPT, Claude
- before:
  `| Option 2 : ChatGPT / Claude configuré | 15 minutes (Copier le prompt) | Savoir utiliser un Chat IA | Oui (Inclus dans les instructions) | ~20€/mois (Abonnement IA) |`
- after:
  `| Option 2 : [[ChatGPT]] / [[Claude]] configuré | 15 minutes (Copier le prompt) | Savoir utiliser un Chat IA | Oui (Inclus dans les instructions) | ~20€/mois (Abonnement IA) |`

### Line 179

- terms: ChatGPT, Claude
- before:
  `Pour démarrer au plus vite dès aujourd'hui, préférez-vous que je vous aide à **rédiger le prompt exact et parfait pour ChatGPT/Claude** adapté à vos habitudes, ou souhaitez-vous des détails sur les tarifs des **plateformes pros comme PartsBox** ?  `
- after:
  `Pour démarrer au plus vite dès aujourd'hui, préférez-vous que je vous aide à **rédiger le prompt exact et parfait pour [[ChatGPT]]/[[Claude]]** adapté à vos habitudes, ou souhaitez-vous des détails sur les tarifs des **plateformes pros comme PartsBox** ?  `

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/2026-11-16_transcript-le-harnais-ce-qui-transforme-un-modele-en-agent.md`

### Line 979

- terms: Trace
- before:
  `[18:43] tourne en rond sur la même action a souvent dans son historique la trace de`
- after:
  `[18:43] tourne en rond sur la même action a souvent dans son historique la [[Trace]] de`

### Line 980

- terms: Trace
- before:
  `[18:46] souvent dans son historique la trace de`
- after:
  `[18:46] souvent dans son historique la [[Trace]] de`

### Line 981

- terms: Trace
- before:
  `[18:46] souvent dans son historique la trace de tentatives précédentes qui ressemblent`
- after:
  `[18:46] souvent dans son historique la [[Trace]] de tentatives précédentes qui ressemblent`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/2026-12-03_transcript-comment-chatgpt-dots-peut-changer-votre-vie-en-1.md`

### Line 1

- terms: ChatGPT
- before:
  `# Transcript — « Comment ChatGPT Dots peut changer votre vie en 11min ? »`
- after:
  `# Transcript — « Comment [[ChatGPT]] Dots peut changer votre vie en 11min ? »`

### Line 12

- terms: ChatGPT
- before:
  `[00:02] OpenAI vient de rendre ChatGPT Dots`
- after:
  `[00:02] OpenAI vient de rendre [[ChatGPT]] Dots`

### Line 13

- terms: ChatGPT
- before:
  `[00:02] OpenAI vient de rendre ChatGPT Dots disponible en France et si vous`
- after:
  `[00:02] OpenAI vient de rendre [[ChatGPT]] Dots disponible en France et si vous`

### Line 39

- terms: ChatGPT, Claude
- before:
  `[00:26] principale différence avec une IA classique comme ChatGPT ou Claude, c'est`
- after:
  `[00:26] principale différence avec une IA classique comme [[ChatGPT]] ou [[Claude]], c'est`

### Line 40

- terms: ChatGPT, Claude
- before:
  `[00:28] classique comme ChatGPT ou Claude, c'est`
- after:
  `[00:28] classique comme [[ChatGPT]] ou [[Claude]], c'est`

### Line 41

- terms: ChatGPT, Claude
- before:
  `[00:28] classique comme ChatGPT ou Claude, c'est la proactivité. En fait, votre agent IA`
- after:
  `[00:28] classique comme [[ChatGPT]] ou [[Claude]], c'est la proactivité. En fait, votre agent IA`

### Line 109

- terms: ChatGPT
- before:
  `[01:30] client; et bien, vous allez utiliser ChatGPT classique pour préparer l'appel`
- after:
  `[01:30] client; et bien, vous allez utiliser [[ChatGPT]] classique pour préparer l'appel`

### Line 110

- terms: ChatGPT
- before:
  `[01:31] ChatGPT classique pour préparer l'appel`
- after:
  `[01:31] [[ChatGPT]] classique pour préparer l'appel`

### Line 111

- terms: ChatGPT
- before:
  `[01:31] ChatGPT classique pour préparer l'appel et. Donc, vous allez lui demander de`
- after:
  `[01:31] [[ChatGPT]] classique pour préparer l'appel et. Donc, vous allez lui demander de`

### Line 123

- terms: ChatGPT
- before:
  `[01:40] l'appel», et cetera. Donc vous allez solliciter ChatGPT pour réfléchir en`
- after:
  `[01:40] l'appel», et cetera. Donc vous allez solliciter [[ChatGPT]] pour réfléchir en`

### Line 124

- terms: ChatGPT
- before:
  `[01:42] solliciter ChatGPT pour réfléchir en`
- after:
  `[01:42] solliciter [[ChatGPT]] pour réfléchir en`

### Line 125

- terms: ChatGPT
- before:
  `[01:42] solliciter ChatGPT pour réfléchir en amont de l'appel et si dans une semaine`
- after:
  `[01:42] solliciter [[ChatGPT]] pour réfléchir en amont de l'appel et si dans une semaine`

### Line 131

- terms: ChatGPT
- before:
  `[01:47] avec Marc, et bien vous allez devoir reposer les mêmes questions à ChatGPT.`
- after:
  `[01:47] avec Marc, et bien vous allez devoir reposer les mêmes questions à [[ChatGPT]].`

### Line 132

- terms: ChatGPT
- before:
  `[01:49] reposer les mêmes questions à ChatGPT.`
- after:
  `[01:49] reposer les mêmes questions à [[ChatGPT]].`

### Line 133

- terms: ChatGPT
- before:
  `[01:49] reposer les mêmes questions à ChatGPT. Avec un agent IA, il va pouvoir accéder`
- after:
  `[01:49] reposer les mêmes questions à [[ChatGPT]]. Avec un agent IA, il va pouvoir accéder`

### Line 189

- terms: Claude
- before:
  `[02:37] différence, c'est le système de mémoire. En fait, Chat GPT ou Claude quand vous`
- after:
  `[02:37] différence, c'est le système de mémoire. En fait, Chat GPT ou [[Claude]] quand vous`

### Line 190

- terms: Claude
- before:
  `[02:39] En fait, Chat GPT ou Claude quand vous`
- after:
  `[02:39] En fait, Chat GPT ou [[Claude]] quand vous`

### Line 191

- terms: Claude
- before:
  `[02:39] En fait, Chat GPT ou Claude quand vous l'utilisez, il y a déjà une mémoire qui`
- after:
  `[02:39] En fait, Chat GPT ou [[Claude]] quand vous l'utilisez, il y a déjà une mémoire qui`

### Line 295

- terms: ChatGPT
- before:
  `[04:08] notre agent IA. Pour cela, vous allez sur chatgpt.com/dots`
- after:
  `[04:08] notre agent IA. Pour cela, vous allez sur [[ChatGPT]].com/dots`

### Line 296

- terms: ChatGPT
- before:
  `[04:10] sur chatgpt.com/dots`
- after:
  `[04:10] sur [[ChatGPT]].com/dots`

### Line 297

- terms: ChatGPT
- before:
  `[04:10] sur chatgpt.com/dots et vous pouvez euh le configurer ici. Ça`
- after:
  `[04:10] sur [[ChatGPT]].com/dots et vous pouvez euh le configurer ici. Ça`

### Line 325

- terms: ChatGPT
- before:
  `[04:31] jour. Et ensuite, dans le menu de ChatGPT, vous aurez un nouvel onglet`
- after:
  `[04:31] jour. Et ensuite, dans le menu de [[ChatGPT]], vous aurez un nouvel onglet`

### Line 326

- terms: ChatGPT
- before:
  `[04:32] ChatGPT, vous aurez un nouvel onglet`
- after:
  `[04:32] [[ChatGPT]], vous aurez un nouvel onglet`

### Line 327

- terms: ChatGPT
- before:
  `[04:32] ChatGPT, vous aurez un nouvel onglet dots que vous pourrez configurer sur`
- after:
  `[04:32] [[ChatGPT]], vous aurez un nouvel onglet dots que vous pourrez configurer sur`

### Line 343

- terms: ChatGPT
- before:
  `[04:47] aux outils qui sont déjà connectés à ChatGPT. Donc moi, ces outils sont déjà`
- after:
  `[04:47] aux outils qui sont déjà connectés à [[ChatGPT]]. Donc moi, ces outils sont déjà`

### Line 344

- terms: ChatGPT
- before:
  `[04:49] ChatGPT. Donc moi, ces outils sont déjà`
- after:
  `[04:49] [[ChatGPT]]. Donc moi, ces outils sont déjà`

### Line 345

- terms: ChatGPT
- before:
  `[04:49] ChatGPT. Donc moi, ces outils sont déjà connectés de mon côté. Vous, si c'est`
- after:
  `[04:49] [[ChatGPT]]. Donc moi, ces outils sont déjà connectés de mon côté. Vous, si c'est`

### Line 385

- terms: Claude, Codex
- before:
  `[05:24] 24, 7 jours sur 7. Donc contrairement à Claude Code par exemple ou Codex où il`
- after:
  `[05:24] 24, 7 jours sur 7. Donc contrairement à [[Claude]] Code par exemple ou [[Codex]] où il`

### Line 386

- terms: Claude, Codex
- before:
  `[05:25] Claude Code par exemple ou Codex où il`
- after:
  `[05:25] [[Claude]] Code par exemple ou [[Codex]] où il`

### Line 387

- terms: Claude, Codex
- before:
  `[05:25] Claude Code par exemple ou Codex où il fallait que votre ordinateur soit allumé`
- after:
  `[05:25] [[Claude]] Code par exemple ou [[Codex]] où il fallait que votre ordinateur soit allumé`

### Line 409

- terms: ChatGPT
- before:
  `[05:43] ordinateur local et du coup, il faudra l'application ChatGPT. Moi, je vais pas`
- after:
  `[05:43] ordinateur local et du coup, il faudra l'application [[ChatGPT]]. Moi, je vais pas`

### Line 410

- terms: ChatGPT
- before:
  `[05:44] l'application ChatGPT. Moi, je vais pas`
- after:
  `[05:44] l'application [[ChatGPT]]. Moi, je vais pas`

### Line 411

- terms: ChatGPT
- before:
  `[05:44] l'application ChatGPT. Moi, je vais pas le faire par mesure de sécurité. Là, je`
- after:
  `[05:44] l'application [[ChatGPT]]. Moi, je vais pas le faire par mesure de sécurité. Là, je`

### Line 459

- terms: ChatGPT
- before:
  `[06:22] réalité, c'est un peu comme le mode vocal sur ChatGPT classique,`
- after:
  `[06:22] réalité, c'est un peu comme le mode vocal sur [[ChatGPT]] classique,`

### Line 460

- terms: ChatGPT
- before:
  `[06:23] vocal sur ChatGPT classique,`
- after:
  `[06:23] vocal sur [[ChatGPT]] classique,`

### Line 461

- terms: ChatGPT
- before:
  `[06:23] vocal sur ChatGPT classique, c'est-à-dire que on peut parler avec`
- after:
  `[06:23] vocal sur [[ChatGPT]] classique, c'est-à-dire que on peut parler avec`

### Line 563

- terms: Claude
- before:
  `[07:45] newsletter, j'ai comparé Gemini 4 Neon avec Claude Opus 5.5 ou encore, j'ai`
- after:
  `[07:45] newsletter, j'ai comparé Gemini 4 Neon avec [[Claude]] Opus 5.5 ou encore, j'ai`

### Line 564

- terms: Claude
- before:
  `[07:47] avec Claude Opus 5.5 ou encore, j'ai`
- after:
  `[07:47] avec [[Claude]] Opus 5.5 ou encore, j'ai`

### Line 565

- terms: Claude
- before:
  `[07:47] avec Claude Opus 5.5 ou encore, j'ai répondu à la question est-ce que l'IA`
- after:
  `[07:47] avec [[Claude]] Opus 5.5 ou encore, j'ai répondu à la question est-ce que l'IA`

### Line 617

- terms: ChatGPT
- before:
  `[08:30] prises de notes là-dessus, Vercel si vous voulez que ChatGPT puisse mettre en`
- after:
  `[08:30] prises de notes là-dessus, Vercel si vous voulez que [[ChatGPT]] puisse mettre en`

### Line 618

- terms: ChatGPT
- before:
  `[08:32] vous voulez que ChatGPT puisse mettre en`
- after:
  `[08:32] vous voulez que [[ChatGPT]] puisse mettre en`

### Line 619

- terms: ChatGPT
- before:
  `[08:32] vous voulez que ChatGPT puisse mettre en ligne des sites qui ont été vibe codés.`
- after:
  `[08:32] vous voulez que [[ChatGPT]] puisse mettre en ligne des sites qui ont été vibe codés.`

### Line 725

- terms: ChatGPT
- before:
  `[10:00] utilise vos données et les données de ChatGPT Dots pour l'entraînement des IA.`
- after:
  `[10:00] utilise vos données et les données de [[ChatGPT]] Dots pour l'entraînement des IA.`

### Line 726

- terms: ChatGPT
- before:
  `[10:02] ChatGPT Dots pour l'entraînement des IA.`
- after:
  `[10:02] [[ChatGPT]] Dots pour l'entraînement des IA.`

### Line 727

- terms: ChatGPT
- before:
  `[10:02] ChatGPT Dots pour l'entraînement des IA. Donc pour éviter que des données`
- after:
  `[10:02] [[ChatGPT]] Dots pour l'entraînement des IA. Donc pour éviter que des données`

### Line 795

- terms: ChatGPT
- before:
  `[10:59] aux agents IA Dots, mais si vous voulez utiliser ChatGPT pour créer cette fois`
- after:
  `[10:59] aux agents IA Dots, mais si vous voulez utiliser [[ChatGPT]] pour créer cette fois`

### Line 796

- terms: ChatGPT
- before:
  `[11:01] utiliser ChatGPT pour créer cette fois`
- after:
  `[11:01] utiliser [[ChatGPT]] pour créer cette fois`

### Line 797

- terms: ChatGPT
- before:
  `[11:01] utiliser ChatGPT pour créer cette fois des fichiers, des livrables, pour`
- after:
  `[11:01] utiliser [[ChatGPT]] pour créer cette fois des fichiers, des livrables, pour`

### Line 801

- terms: ChatGPT
- before:
  `[11:04] produire des choses, et bien il faut que vous testiez ChatGPT Work et dans cette`
- after:
  `[11:04] produire des choses, et bien il faut que vous testiez [[ChatGPT]] Work et dans cette`

### Line 802

- terms: ChatGPT
- before:
  `[11:06] vous testiez ChatGPT Work et dans cette`
- after:
  `[11:06] vous testiez [[ChatGPT]] Work et dans cette`

### Line 803

- terms: ChatGPT
- before:
  `[11:06] vous testiez ChatGPT Work et dans cette vidéo, je vous montre des exemples`
- after:
  `[11:06] vous testiez [[ChatGPT]] Work et dans cette vidéo, je vous montre des exemples`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/Prompt_Dobby_PKA_JCH_Master_Architecture.md`

### Line 5

- terms: Dobby, Codex
- before:
  `Tu es **Dobby**, coordinateur du système PKA_JCH, exécuté avec **Codex**.`
- after:
  `Tu es **[[Dobby]]**, coordinateur du système PKA_JCH, exécuté avec **[[Codex]]**.`

### Line 52

- terms: Obsidian
- before:
  `- conventions Obsidian`
- after:
  `- conventions [[Obsidian]]`

### Line 70

- terms: ChatGPT
- before:
  `- ChatGPT`
- after:
  `- [[ChatGPT]]`

### Line 71

- terms: Claude
- before:
  `- Claude`
- after:
  `- [[Claude]]`

### Line 72

- terms: Codex
- before:
  `- Codex`
- after:
  `- [[Codex]]`

### Line 137

- terms: Git
- before:
  `- Git`
- after:
  `- [[Git]]`

### Line 150

- terms: Python
- before:
  `- Python`
- after:
  `- [[Python]]`

### Line 152

- terms: Docker
- before:
  `- Docker`
- after:
  `- [[Docker]]`

### Line 153

- terms: Git
- before:
  `- Git`
- after:
  `- [[Git]]`

### Line 154

- terms: SQLite
- before:
  `- SQLite`
- after:
  `- [[SQLite]]`

### Line 155

- terms: PostgreSQL
- before:
  `- PostgreSQL`
- after:
  `- [[PostgreSQL]]`

### Line 158

- terms: Qdrant
- before:
  `- Qdrant`
- after:
  `- [[Qdrant]]`

### Line 161

- terms: Obsidian
- before:
  `- Obsidian`
- after:
  `- [[Obsidian]]`

## `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/amazon-ergo_2026-12-03/2026-12-03_transcript-jeff-bezos-offre-une-ia-geante-amazon-ergo.md`

### Line 461

- terms: Nova
- before:
  `[08:46] terrain. Ses propres modèles, la gamme Nova, n'ont jamais inquiété ni OpenAI,`
- after:
  `[08:46] terrain. Ses propres modèles, la gamme [[Nova]], n'ont jamais inquiété ni OpenAI,`

### Line 462

- terms: Nova
- before:
  `[08:48] Nova, n'ont jamais inquiété ni OpenAI,`
- after:
  `[08:48] [[Nova]], n'ont jamais inquiété ni OpenAI,`

### Line 463

- terms: Nova
- before:
  `[08:48] Nova, n'ont jamais inquiété ni OpenAI, ni Anthropic, ni Google. Ce qu'Amazon`
- after:
  `[08:48] [[Nova]], n'ont jamais inquiété ni OpenAI, ni Anthropic, ni Google. Ce qu'Amazon`

### Line 665

- terms: Claude
- before:
  `[12:39] partenaires. Traduction, demain c'est peut-être Claude qui tournera à 2000`
- after:
  `[12:39] partenaires. Traduction, demain c'est peut-être [[Claude]] qui tournera à 2000`

### Line 666

- terms: Claude
- before:
  `[12:41] peut-être Claude qui tournera à 2000`
- after:
  `[12:41] peut-être [[Claude]] qui tournera à 2000`

### Line 667

- terms: Claude
- before:
  `[12:41] peut-être Claude qui tournera à 2000 tokens par seconde sur du matériel`
- after:
  `[12:41] peut-être [[Claude]] qui tournera à 2000 tokens par seconde sur du matériel`
