# Log PKA — Opérations système

> Append-only. Format : `## [YYYY-MM-DD] <opération> | <description>`.
> Chaque entrée commence par `## [` — parseable avec `grep "^## \[" log.md`.
> Modèle : Dobby (orchestrateur). Inspiré du pattern LLM Wiki (Karpathy, 2026).

---

## [2026-06-13] architecture | Règle « Vérification avant affirmation » + registre sources

- `AGENTS.md` — nouvelle règle dans Behavioral rules, avec renvoi vers sources-verite.md
- `docs/system/sources-verite.md` — registre complet (projets, données externes, système, wiki, règles)
- `MEMORY.md` — règle « Données chiffrées vérifiées » élargie en « Vérification avant affirmation »
- Protocole en 3 temps : fichier projet → outil externe → dire « non vérifié »

## [2026-06-13] architecture | Formalisation des 3 couches (raw/wiki/schema) selon pattern Karpathy

- `wiki/log.md` — adoption du format structuré `## [DATE] op | description`
- `wiki/index.md` — catalogue auto-maintenu du wiki (Dobby met à jour)
- `AGENTS.md` — section Knowledge architecture ajoutée
- Document source : `wiki/Knowledge/AI-Tools/LLM Wiki — Karpathy pattern.md`

## [2026-06-13] ingest | Document LLM Wiki (Karpathy) — analysé par Corbeau, Sybil, Castor, Furet

- Recommandation : adopter index/log auto-maintenus + 3 couches dans AGENTS.md
- Routé vers `wiki/Knowledge/AI-Tools/LLM Wiki — Karpathy pattern.md`

## [2026-06-13] ingest | Document xcapi (Xeno-Canto) — adopté dans pipeline InsectNet

- Package `xenocanto-api` 0.3.1 installé dans `.venv/`
- Wrapper `bin/xcapi` créé
- Script `scripts/insectnet_xcapi_ingest.py` créé — remplace 3 anciens scripts
- Scripts deprecated : `insectnet_xc_metadata.py`, `insectnet_select_audio_candidates.py`, `insectnet_download_audio.py`
- Document routé vers `INSECTNET/01_SOURCES/2026-06-13_xeno-canto-reference-xcapi-avesecho.md`

## [2026-06-13] query | Xeno-Canto Alpes — 132 espèces d'orthoptères

- Query API v3 : `grp:grasshoppers box:44,5,48,13` → 132 sp., 2 868 enreg.
- Inventaire sauvegardé dans `INSECTNET/02_DATASET/alpine-species-inventory.md`

## [2026-06-13] ingest | PPTX NotebookLM — SOPs WildNexus M-02

- 14 slides, 12 SOPs. Analyse : aide-mémoire visuel, pas un remplacement des SOPs.
- Routé vers `03_WILDNEXUS/05_VISUALS_DASHBOARDS/2026-06-13_NLM_SOP-M02-Metrology_Protocol.pptx`
- PNG exemple SOP-01 : `2026-06-13_NLM_SOP-01_example-slide.png`

## [2026-06-13] recovery | Daily notes 08→12 juin régénérées (gap de 7 jours)

- 5 daily notes reconstruites à partir des retros, sybil-auto, system checks et TEAM_Inbox
- Cause : Dobby n'avait pas fait de `/save` explicite pendant les sessions du 9→12 juin
- 08 juin : machine off (dimanche) — launchd retro non déclenché
- 09 juin : 8 sessions, 1355 éch. — 10 juin : 6 sessions, 1218 éch. — 11 juin : 2 sessions, 1064 éch. — 12 juin : 7 sessions, 1359 éch.
- `com.dobby.retro.plist` : confirmé opérationnel (tourne chaque nuit 23h depuis le 9 juin). Le `Load failed` dans les rétros = pattern terminal capturé, pas le daemon.
- mises à jour : `wiki/index.md` (121→126 daily notes), `wiki/log.md`, `MEMORY.md`

## [2026-06-13] session | Daily note 2026-06-13 — diagnostic + HA Zigbee + architecture IoT

- Gap daily notes 08→12 comblé, diagnostic launchd retro
- Sonoff AirGuard TH (Zigbee) : script `_local/install-zigbee-ha.sh` + guide `docs/manuels/sonoff-zigbee-ha-guide.md`
- Décision architecture IoT : 3 HA locaux (Belgique M5, Italie RPi, Van RPi) avec supervision iPhone/Tailscale
- Fichiers : 7 daily notes (08→13), 1 script, 1 guide, index, log, MEMORY.md

## [2026-06-13] query | Topo InsectNet — état V0.1

- 5 espèces, pipeline data à 60%, gap ML (pas de classifieur entraîné)
- Revue QC humaine bloquante pour l'entraînement baseline

---

2026-06-05 20:15 — Save : daily note 2026-06-05 mise à jour (SSH M5 réparé — VNC iPad BVNC Pro — M5 ARD bloquant — RPi écran noir headless)

2026-06-05 10:10 — Save : daily note 2026-06-05 créée (Thunderbolt M1↔M5 opérationnel — backup auto 4h — règle multi-terminal propagée tous modèles)

2026-06-03 22:45 — Save : daily note 2026-06-03 créée (sécurité API — centralisation api_keys — rotation clé NVIDIA Continue — DOBBY_CLAUDE_KEY à régénérer)

2026-06-02 23:15 — Save : daily note 2026-06-02 mise à jour — session 2 PKA_DECOUVERTES (collector bot Telegram opérationnel — analyzer Claude Vision — fiches Obsidian générées — launchd com.pka.decouvertes actif)

2026-06-02 19:55 — Save : daily note 2026-06-02 créée (BirdNET-Pi install complète — EventNet déployé — orage détecté 0.221 — RPi PKAJCH opérationnel)

2026-05-29 23:30 — Save : daily note 2026-05-29 mise à jour (Camping Scout v2 — Flask mobile — GPS Plan B — guide dummies — skill #33)

2026-05-17 — Save (session 2) : [[Atlas]] #27 onboardé — document fondateur WildNexus v0.1 assemblé (15 sections, 9 NN, 14 OBJ, 6 WP, 4 jalons) — wildnexus-founding-document-v0.1.md créé
2026-05-17 — Save : daily note créée (WildNexus agents — camera-imaging créé — hardware-physical fusion — PM leader harmonisé — cross-refs tous agents — dashboard statique wildnexus-dashboard.html)

2026-05-15 — Save : daily note créée (skills.sh ecosystem — find-skills — SEO pack [[Trace]] — figma [[Vega]] — code-review-pro [[Forge]] — audit SKILL.md — Trail of Bits durcissement settings.json — insecure-defaults — supply-chain-risk-auditor)

2026-05-14 (2) — Save : session 2 ajoutée à la daily (NUANCES deck 20 slides — correction [[Jade]] — diagnostic PPTX — directive versionnage fichiers)

2026-05-14 — Save : daily note créée (skill /modele — benchmarks Anthropic — mémoire transversale MEMORY.md — model tagging — memory_log DB — compliance check — MEMORY-ARCHITECTURE.md)

2026-05-10 09:50 — Save : daily note 2026-05-10 créée (bot Telegram [[Dobby]] opérationnel — chihuahua — vault transfert — 4 profils enrichis — dashboards corrigés)

2026-05-09 — Save : daily note 2026-05-09 créée (audit structure + ADAPTER-PROMPT + wiki SOPs/WS/GL + convention journal YYYY/MM/ + clé API révoquée + .[[Claude]] nettoyé)

2026-05-03 — Save : daily note 2026-05-03 créée (session 13) — DIM3 mail Alsteens livré — [[Pie]] #24 onboardée — email_digest labels !PKA/ + spam fix — Facebook Marketplace : Meta AI native recommandé
2026-05-03 — Save : daily note 2026-05-02 mise à jour (session 12) — todo-jch.html (22 tâches) + hub.html créés — coordonnées JCHYTECH corrigées (Jean-Claude)
2026-05-03 — Save : daily note 2026-05-02 mise à jour (session 11) — pdf_report.py + filter_ethics.py livrés — [[Vega]] enrichie — analyse juridique complète — 5 docs légaux créés — JCHYTECH BCE/TVA intégrés
2026-05-02 — Save : daily note 2026-05-02 mise à jour (session 9) — 6 décisions ARTEON actées — nom L'Instant Lu — prix €1,90 — architecture charte graphique créée (sitemap + palette + typo + 3 identités)
2026-05-02 — Save : daily note 2026-05-02 créée (session 8) — CR3 supporté (exiftool v13.55) — bug température XMP corrigé (WhiteBalance=Custom) — temp_level -5/+5 dans PDF — pipeline RAW validé ✓

2026-05-02 — Save : daily note 2026-05-01 mise à jour (sessions 6+7) — Plugin [[Argus]] v1 livré et validé — Opus 4.7 activé — virtual copy SDK abandonné — workflow Cmd+' stabilisé.

2026-05-01 — Save : daily note créée (
2026-05-01 17:30 — Save : daily note mise à jour (session 2). Audit architecture + 3 actions correctives — skill /ingest créé + testé — 333 contacts [[Apple]] importés — email digest : anti-spam + routing + analyse [[Claude]] Haiku intégrée.
2026-05-01 — Save : daily note mise à jour (session 3). Digest email envoyé à Yahoo — scope gmail.send + réauthentification — digest_history.md créé — connexion jchytech.be reportée.
2026-05-01 — Save : daily note mise à jour (session 4). Skill photo-analyse-wildlife installé — pdf_report.py créé — PHOTO/ structuré — analyse rouge-gorge (82/100) — [[Argus]] #23 recruté — plugin LR étudié.

2026-05-10 11:15 — Save : daily note mise à jour (session 2). TTS [[Nova]] intégré dans bot Telegram — vocal uniquement activé — procédure launchd établie.
2026-05-10 11:45 — Save : daily note mise à jour (session 3). CarPlay + AirPods configurés — TTS_ENABLED=false par défaut — Siri lit les réponses [[Dobby]] automatiquement.
2026-05-10 21:00 — Save : daily note créée (session principale). Tâches #10 et #21 complétées — bot Telegram TTS activé — seing privé VETALYX/DIAHO v1 bilingue FR/ZH finalisé — conversions DOCX pandoc.

2026-05-11 — Save : daily note 2026-05-11 créée (Hermes Agent analysé — skill memory system opérationnel — multi-model routing [[Dobby]].sh — fichiers-pointeurs AGENTS/GEMINI/GEMMA/QWEN — interface web [[Forge]]+[[Vega]] à venir)

2026-05-11 11:45 — Save : daily note 2026-05-11 mise à jour session 2 (ARTEON Phase 0 52 photos analysées — argus_batch.py — bypass-ethics — coût 10$ — pattern portfolio — [[Chouette]] #25 recrutée — fiches setup R10+90D)
2026-05-11 — Save : daily note 2026-05-11 mise à jour session 3 ([[Héron]]+[[Chouette]] opérationnels — EXIF backfill 58 photos — ARTEON réorganisé — Gemini+DeepSeek+[[Codex]] configurés — [[Dobby]].sh 7 modèles)

2026-05-11 13:25 — Save [[Codex]] : Session [[Codex]] (tableau de board) — 

2026-05-14 13:04 — Save [[Codex]] : pka-system-improvement-codex (Mise en place du socle transversal d'amélioration PKA: audit système dédié, enrichissement skills, source canonique des pointeurs multi-outils, hook PreToolUse léger, couche ins...) — 

2026-05-23 21:32 — Save : daily note 2026-05-23 créée (WildNexus WP02 — shortlist achat v0.1 + prix vérifiés + encombrement v0.2 — Hammond 1554CAGY recommandé — règle BOM Excel mémorisée)

2026-05-24 10:09 — Save [[Codex]] [model=[[Codex]] ; project=WILDNEXUS] : birdnet-rpi-connexion-tailnet (Session centrée sur BirdNET-Pi sur [[Raspberry Pi]] : accès Tools, modèle [[BirdNET]] installé, accès Safari iPhone, IPs locales et [[Tailscale]], besoin d'URL stable, et consignes d'alimen...) — 

2026-05-24 19:54 — Save [[Codex]] [model=[[Codex]] ; project=WILDNEXUS] : insectnet-qc-segmentation (InsectNet V0.1 a franchi l'etape QC audio et segmentation: 100 fichiers sources verifies avec ffprobe et 559 segments WAV mono 48 kHz de 3 secondes generes sans erreur.) — 

2026-05-24 20:04 — Save [[Codex]] [model=[[Codex]] ; project=WILDNEXUS] : insectnet-spectrograms-contact-sheets (InsectNet V0.1 a genere 559 spectrogrammes PNG 1024x512 depuis les segments audio et 5 planches de controle par espece.) — 

2026-05-24 20:07 — Save [[Codex]] [model=[[Codex]] ; project=WILDNEXUS] : insectnet-visual-spectrogram-review (Revue visuelle des 5 planches de spectrogrammes InsectNet V0.1 effectuee: Gryllus, Tettigonia et Roeseliana sont les meilleurs candidats core; Leptophyes et Pholidoptera restent...) — 

2026-05-24 20:17 — Save [[Codex]] [model=[[Codex]] ; project=WILDNEXUS] : insectnet-segment-qc-grouped-split (InsectNet V0.1 dispose maintenant d'un segment_qc.csv prudent et d'un train-test-split.csv groupe par recording_id, avec 559 segments, 434 train, 125 test et zero fuite detectee.) — 

2026-05-24 21:34 — Save [[Codex]] [model=[[Codex]] ; project=WILDNEXUS] : insectnet-qc-review-app (Creation d'une application HTML autonome de revue QC InsectNet pour inspecter spectrogrammes et audio, marquer keep/reject/review, puis exporter un CSV mis a jour.) — 

2026-05-24 21:54 — Save [[Codex]] [model=[[Codex]] ; project=WILDNEXUS] : insectnet-auto-qc-prefilter (Ajout d'un prefiltre auto-QC InsectNet base sur les spectrogrammes: 559 segments scores, 494 auto_keep_candidate, 21 auto_reject_candidate, 44 human_review; l'app QC affiche mai...) — 

2026-05-24 21:59 — Save [[Codex]] [model=[[Codex]] ; project=WILDNEXUS] : insectnet-qc-app-auto-filter (Ajout d'un filtre Auto suggestion dans l'application QC InsectNet pour isoler les auto_reject_candidate, auto_keep_candidate, human_review ou les segments sans suggestion.) — 

2026-05-25 09:28 — Save [[Codex]] [model=[[Codex]] CLI / GPT-5 ; project=WILDNEXUS] : InsectNet audio-band preview (Ajout d'un tag audio non-humain dans l'auto-QC et d'un mode de pré-écoute ralentie dans l'app QC.) — 

2026-05-25 09:34 — Save [[Codex]] [model=[[Codex]] CLI / GPT-5 ; project=WILDNEXUS] : InsectNet Leptophyes dedicated view (Création d'une vue QC dédiée à Leptophyes punctatissima, filtrée et triée pour la revue rapide des enregistrements difficiles à entendre.) — 

2026-05-25 09:46 — Save [[Codex]] [model=[[Codex]] CLI / GPT-5 ; project=WILDNEXUS] : InsectNet species audio threshold (Ajout d'un registre audio par espece dans l'auto-QC avec seuil median a 28 kHz. Aucune des 5 especes V0.1 ne depasse le seuil; elles restent toutes dans la liste audible.) — 

2026-05-25 09:53 — Save [[Codex]] [model=[[Codex]] CLI / GPT-5 ; project=WILDNEXUS] : Bioacoustics skill created (Création de la skill bioacoustics-qc-playbook pour pérenniser le workflow QC InsectNet/bioacoustique. L'agent dédié est différé; le mapping WildNexus existant reste le point d'a...) — 

2026-05-25 09:55 — Save [[Codex]] [model=[[Codex]] CLI / GPT-5 ; project=PKA] : Skills transversales (Ajout dans MEMORY.md d'une règle generale: les skills [[Codex]] sont des capacites de runtime transversales a tous les modeles charges par l'environnement, et non des proprietes d'u...) — 

2026-05-25 09:57 — Save [[Codex]] [model=[[Codex]] CLI / GPT-5 ; project=PKA] : Skills inventory cross-runtime (Inventaire des skills locales: dossier AI_IT_TOOLS/internal-agent-governance/skills, plusieurs SKILL.md WildNexus, et bundle .[[Claude]]/claude-video. Aucun skill trouve sous .gemini.) — 

2026-05-25 10:00 — Save [[Codex]] [model=[[Codex]] CLI / GPT-5 ; project=PKA] : Skills common index (Creation of a shared PKA guideline for skill inventory and runtime mapping across [[Codex]], [[Claude]], and other local skill stores. The index records where skills live, which runtime...) — 

2026-05-25 10:49 — Save [[Codex]] [model=Gemini 2.0 Pro ; project=WILDNEXUS / ARTEON] : Diagnostic [[BirdNET]] et Consolidation Skills (Réparation de la base [[BirdNET]] sur le RPi, création de SOP-005 pour le terrain, et mise en place de deux nouvelles skills consolidées (Brand Identity et WildNexus Governance). Ma...) — 

2026-05-25 11:07 — Save [[Codex]] [model=[[Codex]] ; project=[[01_AI_IT_TOOLS]]] : vs-code-speech-timeout (Updated VS Code Speech to avoid auto-submit on pause during voice dictation.) — 

2026-05-25 11:09 — Save [[Codex]] [model=[[Codex]] ; project=[[01_AI_IT_TOOLS]]] : vs-code-mcp-loop-guardrails (Disabled VS Code MCP discovery, autostart, and apps after voice auto-submit fix did not stop the activation loop.) — 

2026-05-25 11:11 — Save [[Codex]] [model=[[Codex]] ; project=[[01_AI_IT_TOOLS]]] : vs-code-disable-ai-features (Disabled VS Code built-in AI features after voice and MCP guardrails did not stop the activation loop.) — 

2026-05-25 20:08 — Save [[Codex]] [model=deepseek ; project=WILDNEXUS] : 25-5-2026 Deep (Session WildNexus — ingestion INBOX ([[BirdNET]] + Pep Ventosa), rapport série/parallèle WP02, collecte datasheets + RoHS, indexation file_index. INBOX vidé.) — 
2026-05-26 00:35 — Save [[Dobby]] [model=claude-sonnet-4-6 ; project=WILDNEXUS+procurement] : Agent procurement semi-autonome ([[Forge]]/[[Python]]) — BOM parser, Mouser Search API (réelle), LLM reasoner, bom_writer, report_writer, cart_client. 19 tests pass. Debug Cart API : endpoint /items/insert + gestion 302 (IP whitelist RPi requise). Commits sur main.

2026-05-26 12:11 — Save [[Codex]] [model=codex-gpt-5 ; project=PKA_JCH] : obsidian-plugins-pka (Installation prudente du premier lot de plugins [[Obsidian]] pour le vault PKA_JCH : Dataview, Templater, QuickAdd, Linter et [[Obsidian]] [[Git]].) — `wiki/Daily/2026/05/2026-05-26-obsidian-plugins-pka.md`

2026-05-26 12:20 — Save [[Codex]] [model=codex-gpt-5 ; project=PKA_JCH] : sop-obsidian-vscode (Ajout de la procedure de travail PKA_JCH pour utiliser [[Obsidian]] et VS Code sans collision de fichiers.) — `wiki/Daily/2026/05/2026-05-26-sop-obsidian-vscode.md`

2026-05-26 12:28 — Save [[Codex]] [model=codex-gpt-5 ; project=PKA_JCH] : obsidian-graph-project-view (Modification de la vue Graphe [[Obsidian]] pour que la lecture globale soit centree sur les projets et l'organisation du vault plutot que sur les agents.) — `wiki/Daily/2026/05/2026-05-26-obsidian-graph-project-view.md`

2026-05-26 12:37 — Save [[Codex]] [model=codex-gpt-5 ; project=PKA_JCH] : obsidian-graph-projects-only (Ajustement de la vue Graphe [[Obsidian]] pour n'afficher que les projets actifs PKA_JCH.) — `wiki/Daily/2026/05/2026-05-26-obsidian-graph-projects-only.md`

2026-05-26 13:25 — Save [[Codex]] [model=codex-gpt-5 ; project=PKA_JCH] : session-obsidian-graph-vscode (Session de configuration [[Obsidian]] du vault PKA_JCH : installation du noyau de plugins, procedure de travail [[Obsidian]]/VS Code, puis recentrage de la vue Graphe sur les projets un...) — `wiki/Daily/2026/05/2026-05-26-session-obsidian-graph-vscode.md`

2026-05-26 13:28 — Save [[Codex]] [model=codex-gpt-5 ; project=WILDNEXUS] : wildnexus-mf833u1-reception (JCH a reçu le modem USB LTE MF833U1 pour WildNexus. L'élément est cadré comme outil de banc/Base Nexus/backhaul terrain, sans modification du scope Satellite Lite P0.) — `wiki/Daily/2026/05/2026-05-26-wildnexus-mf833u1-reception.md`

2026-05-26 13:29 — Save [[Codex]] [model=codex-gpt-5 ; project=WILDNEXUS] : wildnexus-mf833u1-birdnet-mobile (Correction du cadrage du modem MF833U1 : il sera utilise avec [[Raspberry Pi]] + BirdNET-Go en configuration mobile.) — `wiki/Daily/2026/05/2026-05-26-wildnexus-mf833u1-birdnet-mobile.md`

2026-05-26 13:45 — Save : daily note mise à jour (session DigiKey MyLists API + OAuth2), index vérifié, skill #7 indexé, mémoire project_digikey_integration.md créée

2026-05-26 16:58 — Save [[Codex]] [model=codex-gpt-5 ; project=PKA_JCH] : ergonomie-intervention-dobby (JCH a demandé d'inscrire une règle de comportement : proposer plus tôt la solution finale élégante et facile d'usage, prendre la main sur les commandes terminal raisonnables, et...) — `wiki/Daily/2026/05/2026-05-26-ergonomie-intervention-dobby.md`

2026-05-28 09:19 — Save [model=claude-sonnet-4-6 ; project=VETALYX] : daily note créée (2026-05-28), index vérifié — session VETALYX Dossier DIXUN : reformatage rapport final, HTML interactif, évaluation technico-scientifique kits DIXUN ([[Vasco]] + [[Clio]] + [[Dobby]])
2026-05-28 20:09 — Save [model=claude-sonnet-4-6 ; project=PKA_JCH] : daily note créée (2026-05-28), index mis à jour — session PKA vault maintenance : wikilink_patcher + file_placement_checker + git_nightly_commit + launchd 02:00 installé (29 tests, 9 commits)
2026-05-28 21:51 — Save [model=claude-sonnet-4-6 ; project=PKA_JCH] : daily note mise à jour (2026-05-28), index vérifié — fix VS Code .env Read Only
2026-05-28 21:51 — Save [model=claude-sonnet-4-6 ; project=PKA_JCH] : daily note mise à jour (2026-05-28), index vérifié — fix VS Code .env Read Only

2026-05-29 00:18 — Save [[Codex]] [model=claude-sonnet-4-6 ; project=[[01_AI_IT_TOOLS]]] : hermisation-phase-3-4a (Phase 3 clôturée (Local_Infrastructure_Setup.md). Phase 4a lancée : skills 10 entrées, memory_log actif, knowledge 19 entrées, /save branché sur memory_log.) — `wiki/Daily/2026/05/2026-05-29-hermisation-phase-3-4a.md`

2026-05-29 01:45 — Save Codex [model=claude-sonnet-4-6 ; project=01_AI_IT_TOOLS] : hermisation-complete (Hermisation PKA_JCH complète. 5 phases + 3 pilotes livrés. Infrastructure opérationnelle : memory_log, skills, knowledge, audit log dashboard, wikilinks vault appliqués (356 sur...) — `wiki/Daily/2026/05/2026-05-29-hermisation-complete.md`

2026-05-29 01:55 — Save : daily note 2026-05-29.md créée, index mis à jour — session hermisation complète (5 phases + 3 pilotes + réorganisation vault)

2026-05-29 09:08 — Save Codex [model=deepseek ; project=Diagnostic et correction des conflits WAL SQLite entre jchavaux et caddy sur le RPi BirdNET-Pi. Fixes appliqués : User=caddy, HOME=/home/jchavaux, UMask=0002, ExecStartPre checks, CONFIDENCE 0.6, Wi-Fi autoconnect OFF, coordonnées GPS corrigées. BirdSongs/ passé en jchavaux:caddy setgid. Détections stables sans erreurs.] : -e RPI BirdNET mobile — stabilisation DB et config (Actions : - Override systemd birdnet_analysis.service (User=caddy + Environment=HOME + ExecStartPre) - chown -R jchavaux:caddy /home/jchavaux/BirdSongs/ - CONFIDENCE 0.25 → 0.6...) — `wiki/Daily/2026/05/2026-05-29-e-rpi-birdnet-mobile-stabilisation-db-et-config.md`

2026-05-29 09:53 — Save Codex [model=deepseek ; project=Analyse 1615 detections sur 5 jours. Export CSV, nettoyage faux positifs, calcul sunrise/sunset Esneux, agregation horaire, rapport HTML SVG fond sombre avec bandes jour/nuit.] : RPI BirdNET — analyse donnees, exports, rapports (Actions: export BirdDB.txt, filtrage, calcul solaire, rapport detections_luminosite.html, troubleshooting web ajoute dans connexion RPI.md) — `wiki/Daily/2026/05/2026-05-29-rpi-birdnet-analyse-donnees-exports-rapports.md`

2026-05-29 10:59 — Save : daily note 2026-05-29-skills-mcp-session.md créée — skills 11→32, MCP x3 configurés (sqlite/filesystem/plane), token Plane validé

2026-05-29 12:24 — Save Codex [model=deepseek ; project=RPi : stabilisation conflit WAL SQLite (User=caddy), confidence 0.6, export 1615 detections, rapport SVG luminosite, GitHub Pages normandie.html live.] : Session multi-projets — RPi BirdNET + Vanlife Normandie + recrutement Cigogne (Vanlife : recrutement Cigogne #29, fiche Normandie 7 jours avec Chausey, template ARTEON responsive iPhone, routine agent documentee (8 etapes + web), mode emploi novice pour An...) — `wiki/Daily/2026/05/2026-05-29-session-multi-projets-rpi-birdnet-vanlife-normandie-recrutem.md`

2026-05-30 11:34 — Save Codex [model=deepseek ; project=WILDNEXUS] : session-deepseek-wildnexus-google-birdnet (Session DeepSeek TUI v0.8.39. Diagnostic erreur Google OAuth 403 (JCH-PKA en mode Testing). Changement langue BirdNET-Pi DATABASE_LANG en→fr sur le RPi tkajch + regénération lab...) — `wiki/Daily/2026/05/2026-05-30-session-deepseek-wildnexus-google-birdnet.md`

2026-05-30 12:11 — Save Codex [model=deepseek ; project=WILDNEXUS] : session-deepseek-eventnet-wildnexus (Session DeepSeek TUI v0.8.39. Installation d'EventNET sur le RPi BirdNET-Pi : YAMNet TFLite en parallèle pour détection acoustique météo (orage, pluie, vent, tonnerre). Service...) — `wiki/Daily/2026/05/2026-05-30-session-deepseek-eventnet-wildnexus.md`

2026-05-30 15:27 — Save Codex [model=deepseek ; project=AI_IT_TOOLS] : session-deepseek-homeassistant-mac (Session DeepSeek TUI v0.8.39. Installation Home Assistant Container Docker sur Mac M5. Accès distant via Tailscale confirmé (100.108.55.44:8123). Documentation dans MEMORY.md.) — `wiki/Daily/2026/05/2026-05-30-session-deepseek-homeassistant-mac.md`

2026-05-30 16:47 — Save Codex [model=deepseek ; project=WILDNEXUS] : session-deepseek-rpi-ups-wildnexus (Session DeepSeek TUI v0.8.39. Diagnostic RPi BirdNET-Pi inaccessible suite orage (SSH timeout). Recommandation UPS Waveshare HAT (B) + accus 18650 pour protection futures coupures.) — `wiki/Daily/2026/05/2026-05-30-session-deepseek-rpi-ups-wildnexus.md`

2026-05-30 22:39 — Save Codex [model=deepseek ; project=07_TRAVELS,03_WILDNEXUS] : session-deepseek-travels-restruct-insectnet-ssd (Restructuration 07_TRAVELS: création IOT VAN, déplacement fichiers, nettoyage batch avec scan références. Délestage INSECTNET 1.7 GB vers SSD BIGMAMA via symlinks. Leçon SSD: NT...) — `wiki/Daily/2026/05/2026-05-30-session-deepseek-travels-restruct-insectnet-ssd.md`

2026-05-30 22:55 — Save Codex [model=deepseek ; project=PKA_SYSTEM] : session-deepseek-dropbox-sync (Copie complète du vault vers Dropbox (ditto 2.8 GB). Correction permissions post-sudo (chown). Exclusions Obsidian pour INSECTNET (audio/segments/spectrograms). Décision: Dropbo...) — `wiki/Daily/2026/05/2026-05-30-session-deepseek-dropbox-sync.md`

2026-05-30 23:07 — Save Codex [model=deepseek ; project=PKA_SYSTEM] : session-deepseek-zshrc-prompts (Ajout alias shell: tka (Dropbox vault), tkal (local vault). Raccourci prompt: jch. Explication sandbox aux utilisateurs.) — `wiki/Daily/2026/05/2026-05-30-session-deepseek-zshrc-prompts.md`

2026-05-31 11:55 — Save Codex [model=deepseek ; project=pack chine] : VETALYX — Pack Chine + réorg structure (Réorganisation structure VETALYX, renommage DIATECH→Vetalyx (23 fichiers), Pack Chine finalisé (4 documents bilingues FR/ZH en DOCX), convention nommage [FF-]Nom_Auteur_AAAA-MM-JJ) — `INDEX.md`

2026-05-31 15:21 — Save Codex [model=deepseek ; project=deepseek] : VETALYX — Pack Chine + Legal Europeen (Session marathon VETALYX) — `wiki/Daily/2026/05/2026-05-31-vetalyx-pack-chine-legal-europeen.md`

2026-05-31 18:19 — Save Codex [model=deepseek ; project=deepseek] : Session — VETALYX + Vanlife IOT + myPKA (08_VETALYX Pack Chine DIAHO (4 DOCX + HTML bilingue), Pacte V3 + Statuts SRL v2 (droit belge), convention nommage FF-/FFH-/VAL-, palette ARTEON, reorg structure, task system ado...) — `wiki/Daily/2026/05/2026-05-31-session-vetalyx-vanlife-iot-mypka.md`

2026-06-01 22:11 — Save Codex [model=codex ; project=WILDNEXUS] : Session Codex — WildLens weekly + UPS RPi (Session Dobby/Codex du 2026-06-01. Mise à jour de la tâche hebdomadaire Photography Insights / WildLens : plus d'email, sortie Markdown chaque samedi avec ligne FILENAME et dépô...) — `wiki/Daily/2026/06/2026-06-01-session-codex-wildlens-weekly-ups-rpi.md`

2026-06-01 22:55 — Save Codex [model=codex ; project=WILDNEXUS] : Achat capteur lux Aqara T1 (JCH a validé l'achat d'un capteur Aqara Light Sensor T1 / GZCGQ11LM via AliExpress, environ 20 euros, pour mesurer la luminosité réelle en lux comme variable complémentaire leve...) — `wiki/Daily/2026/06/2026-06-01-achat-capteur-lux-aqara-t1.md`

2026-06-01 22:57 — Save Codex [model=codex ; project=WILDNEXUS] : Achat UPS Raspberry Pi Geekworm (JCH a confirmé l'achat d'un UPS Raspberry Pi Geekworm pour protéger le RPi BirdNET/WildNexus après coupure de courant et plantage SD. Prix communiqués : UPS Geekworm 42 euros, c...) — `wiki/Daily/2026/06/2026-06-01-achat-ups-raspberry-pi-geekworm.md`

2026-06-02 20:29 — Save Codex [model=GPT-5 ; project=AI_IT_TOOLS] : m1-llm-acces-remote-ollama (Session centrée sur l'accès distant au Mac M1 dédié LLM locaux et la documentation des connexions machines.) — `wiki/Daily/2026/06/2026-06-02-m1-llm-acces-remote-ollama.md`

2026-06-03 00:59 — Save Codex [model=deepseek ; project=PKA] : Session 2026-06-03 (Onboarding Graphify, enrichissement analyzer DECOUVERTES, téléchargements Qwen M1) — `wiki/Daily/2026/06/2026-06-03-session-2026-06-03.md`

2026-06-03 13:23 — Save Codex [model=deepseek ; project=PKA] : Session 2026-06-03 (suite) (Refonte rapport DECOUVERTES design Baie de Somme, cascade auto qwen3.5→claude, backup vault→M1, installation qwen3/qwen3.5/qwen2.5-coder sur M1, règle 'Dobby exécute' gravée dan...) — `wiki/Daily/2026/06/2026-06-03-session-2026-06-03-suite.md`

2026-06-03 13:59 — Save Codex [model=Session de suivi de l'onboarding de Graphify par Corbeau (génération de 52 notes pour WildNexus) et assistance pour la configuration de l'extension Continue (config.ts) dans VS Code avec l'API NVIDIA. ; project=Corbeau a reçu le mandat d'extraire le projet Vetalyx. Continue (VS Code) a été configuré en TypeScript pour l'API NVIDIA.] : Integration Graphify et Setup NVIDIA (Dobby) — `wiki/Daily/2026/06/2026-06-03-integration-graphify-et-setup-nvidia.md`

2026-06-03 23:18 — Save Codex [model=codex ; project=AI_IT_TOOLS] : Correction clé DeepSeek TUI (Diagnostic de deepseek-tui après erreur de clé API invalide. La clé exportée dans ~/.zshrc était obsolète, tandis qu'une clé valide existait déjà dans ~/.config/pka-jch/api_keys.) — `wiki/Daily/2026/06/2026-06-03-correction-clé-deepseek-tui.md`

2026-06-04 12:57 — Save Claude [model=claude-sonnet-4-6 ; project=AI_IT_TOOLS] : Intégration Qwen API via OpenRouter (QWEN.md, .qwen/settings.json, patch generate_tool_pointers.py, test API OK) — `wiki/Daily/2026-06-04.md`

2026-06-04 23:11 — Save Codex [model=codex ; project=AI_IT_TOOLS] : Cloture session Qwen Dobby launchers (Session de configuration des lanceurs IA PKA. DeepSeek TUI a ete resynchronise avec sa cle, Qwen 3.7 Plus/Max via OpenRouter ont ete valides, Continue VS Code a ete corrige pour...) — `wiki/Daily/2026/06/2026-06-04-cloture-session-qwen-dobby-launchers.md`
2026-06-07 00:05 — Save Claude [model=claude-sonnet-4-6 ; projects=Vetalyx,WildNexus,Photo_Nature,Photo_AI_Jury,Travels,IOT,Future_Invest] : Session NotebookLM Knowledge Harvest (DEC-001/002 Vetalyx, ADR-006/010 WildNexus, profil investisseur Future Invest, grille scoring backtesting, protocole HITL, claims matrix FR, spec métaphore Photo AI Jury, limitation GBIF, check-out autonomie van) — `wiki/Daily/2026/06/2026-06-07-session-notebooklm-knowledge-harvest.md`

2026-06-07 18:12 — Save Codex [model=Codex CLI / GPT-5 ; project=01_AI_IT_TOOLS] : debug-plane-onboarding-redirect (Diagnostic et correction Plane self-hosted v1.3.1 : après login, redirection erronée vers Create your workspace malgré workspace pka-jch existant. Cause racine identifiée : prof...) — `wiki/Daily/2026/06/2026-06-07-debug-plane-onboarding-redirect.md`

2026-06-15 20:45 — Save Claude [model=claude-sonnet-4-6 ; project=11_IOT] : zigbee-sonoff-ha-docker (Intégration Sonoff ZBDongle-P V2 dans HA Docker macOS. Cause racine : socat défaillant sur macOS + baud rate 57600 au lieu de 115200. Firmware EFR32MG21/EZSP confirmé par probe ASH RSTACK. Bridge Python pyserial pérennisé via launchd com.pka.zigbee-bridge. ZHA opérationnel.) — `wiki/Daily/2026/06/2026-06-15-zigbee-sonoff-ha-docker.md`

2026-06-17 23:52 — Save Codex [model=deepseek-tui ; project=PKA] : forge-loop + 6 loop skills + loop watcher (Session d'amelioration du systeme PKA avec integration des patterns Grep Loop et AutoResearch.) — `wiki/Daily/2026/06/2026-06-17-forge-loop-6-loop-skills-loop-watcher.md`

2026-06-19 09:12 — Save Codex [model=deepseek ; project=AI_IT_TOOLS] : amelioration-systeme-hermes-pka (Analyse approfondie de l'architecture Hermes Agent (NousResearch, 197k★) et transposition vers PKA-JCH. Livrables : split SOUL.md/USER.md/MEMORY.md, Memory Nudge (pka_memory_nud...) — `wiki/Daily/2026/06/2026-06-19-amelioration-systeme-hermes-pka.md`

2026-06-19 12:40 — Save Codex [model=deepseek ; project=AI_IT_TOOLS] : session-principale-architecture-acoustique (Session principale du 19 juin 2026. Refonte architecture mémoire (SOUL/USER/MEMORY), pipeline acoustique complet (10 enregistrements → 1441 segments → 3 espèces → manifold 4D),...) — `wiki/Daily/2026/06/2026-06-19-session-principale-architecture-acoustique.md`
2026-06-19 23:30 — Save [model=claude-sonnet-4-6 ; project=WILDNEXUS] : sshfs-mount-m1 (Diagnostic montage SMB M1→Tailscale. Abandon SMB (hash NT absent). Installation sshfs-mac + réécriture script SSHFS. Bloqué sur approbation extension macFUSE.) — `wiki/Daily/2026-06-19.md`

2026-06-20 08:27 — Save Codex [model=deepseek-tui ; project=AI_IT_TOOLS] : finalisation-session-2026-06-19 (Finalisation de la session du 19/06 : Memory Nudge et Honcho PKA pivotes synchrone, pka-save execute, checklist actions P0 verifiee, MEMORY.md mis a jour. Session couvrait : spl...) — `wiki/Daily/2026/06/2026-06-20-finalisation-session-2026-06-19.md`

2026-06-20 09:30 — Save [model=claude-sonnet-4-6 ; project=AI_IT_TOOLS] : macfuse-diagnostic (Diagnostic MacFUSE : 4 zombies mount_macfuse tués, montage SSHFS stale démonté, script m1-datasets-mount.sh corrigé. Reboot M5 recommandé pour kext 5.2.0.) — `wiki/Daily/2026-06-20.md`

2026-06-22 00:47 — Save [model=claude-sonnet-4-6 ; project=AI_IT_TOOLS] : cloudflare-bypass-mcp-playwright (Validation boucle Kimi–DeepSeek–Kimi. FlareSolverr live. Playwright MCP câblé sur Claude Code + Kimi. ~/.claude.json et ~/.kimi-code/mcp.json mis à jour.) — `wiki/Daily/2026/06/2026-06-22.md`

2026-06-22 15:06 — Save [model=claude-sonnet-4-6 ; project=AI_IT_TOOLS] : audit-equipe-pka (Week 1 actions exécutées. Audit 32 agents PKA : fusions Ariane→Forge + Fourmi→Araignée, création Mésange #33 bioacoustique. 31 membres actifs. Graphify rebuild 25397 nodes. Skills #38-40. Organigramme v22.) — `wiki/Daily/2026/06/2026-06-22.md`

2026-06-23 10:17 — Save [model=claude-sonnet-4-6 ; project=PKA_SYSTEM] : refonte-protocole-memoire-dobby (Skill pka-session-start aligné sur bootstrap. 7 améliorations bootstrap : decisions-actives.md créé, type Config ajouté, glob procurement dynamique, check_state_freshness.py opérationnel, règle mid-session, 6 fichiers State manquants ajoutés.) — `wiki/Daily/2026/06/2026-06-23.md`

2026-06-23 10:26 — Save [model=claude-sonnet-4-6 ; project=PKA_SYSTEM] : check-state-freshness-v2 (Script amélioré : WARNING/CRITICAL, --json, matrice-modeles + registre-achats ajoutés.) — `wiki/Daily/2026/06/2026-06-23.md`
2026-07-09 21:13 — Save Codex [model=claude-sonnet-5 ; project=IOT_VAN] : Traitement inbox YOLO + Postmortem/Solution boot NVMe (Mode yolo activé sur demande JC. Inbox 00_INBOX vidée (6 fichiers routés/archivés/supprimés). Lecture du postmortem échec boot HA OS sur NVMe (RPi5+X1205) — proposition de solut...) — `wiki/Daily/2026/07/2026-07-09-traitement-inbox-yolo-postmortem-solution-boot-nvme.md`

2026-07-19 23:02 — Save Codex [model=claude-sonnet-5 ; project=IOT] : MQTT Discovery générique multi-instances (Lupo + Esneux) (Résolution du blocage capteurs MQTT sur Lupo (mqtt:/broker: YAML obsolete). Architecture MQTT Discovery générique adoptée pour toutes les instances HA. Extension immédiate testé...) — `wiki/Daily/2026/07/2026-07-19-mqtt-discovery-générique-multi-instances-lupo-esneux.md`

2026-11-03 14:41 — Save Codex [model=deepseek ; project=TRAVELS] : boite-velo-pliant-ado-lupo (Conception boîte de rangement vélo pliant ADO Air 20 Ultra (Lupo) - plan v1 écrit, dimensions figées, attente maquette.) — `wiki/Daily/2026/11/2026-11-03-boite-velo-pliant-ado-lupo.md`

2026-11-03 15:32 — Save Codex [model=deepseek ; project=AI_IT_TOOLS] : renouvellement-lanceur-llm-hub (Renouvellement du lanceur LLM et du hub JCH : dobby.sh reecrit (6 modeles), openrouter_chat.py cree, deepseek_chat.py supprime, 6 lanceurs .command recrees, dashboards et dashbo...) — `wiki/Daily/2026/11/2026-11-03-renouvellement-lanceur-llm-hub.md`

2026-11-03 15:41 — Save Codex [model=deepseek ; project=AI_IT_TOOLS] : consolidation-routing-automatique (Consolidation du routing automatique : slugs Anthropic mis a jour (sonnet-5-5, haiku-5-5, opus-5-5) dans 13 scripts, model_config.json cree (etait manquant, model_client.py lisa...) — `wiki/Daily/2026/11/2026-11-03-consolidation-routing-automatique.md`

2026-11-03 16:04 — Save Codex [model=deepseek ; project=WILDNEXUS] : wildnexus-processus-montage-simplification (WildNexus P0 : processus de montage prototype cree + simplification BOM (14 fichiers archives) + dates fichiers d'etat rafraichies.) — `wiki/Daily/2026/11/2026-11-03-wildnexus-processus-montage-simplification.md`

2026-11-03 16:58 — Save Codex [model=deepseek ; project=AI_IT_TOOLS] : notebooklm-export-routing (Export NotebookLM (Gemini Notebook) vers PKA : 32 fichiers telecharges via notebooklm-py, routes vers 6 projets.) — `wiki/Daily/2026/11/2026-11-03-notebooklm-export-routing.md`

2026-11-03 17:20 — Save Codex [model=deepseek ; project=WILDNEXUS] : wildnexus-p0-engineering-nettoyage (Nettoyage 03_P0_ENGINEERING : 163 fichiers archives (wokwi/build 158, v0.1, mesures PPK2), 158 actifs restants.) — `wiki/Daily/2026/11/2026-11-03-wildnexus-p0-engineering-nettoyage.md`

2026-11-05 10:18 — Save Codex [model=kimi-code ; project=01_AI_IT_TOOLS] : validation-dobby-grok-et-save-kimi (Validation du noyau Dobby local avec Grok 4.7 via Codex CLI et OpenRouter, analyse du chantier Instagram/WildLens et création du rituel /save pour Kimi raccordé à la mémoire PKA.) — `wiki/Daily/2026/11/2026-11-05-validation-dobby-grok-et-save-kimi.md`

2026-11-05 23:57 — Save Codex [model=kimi-code ; project=11_IOT] : stabilisation-zigbee-rpi-et-revue-multiprojet (Stabilisation du Zigbee RPi après changement de port USB, validation d’AirGuard Serre, Lupo toujours sans mesure fraîche et revue documentaire WildNexus/multiprojet sans réactiv...) — `wiki/Daily/2026/11/2026-11-05-stabilisation-zigbee-rpi-et-revue-multiprojet.md`

2026-11-06 14:08 — Save Codex [model=kimi-code ; project=PHOTO_AI_JURY] : MCP Home Assistant et Lightroom testes (Trois transcripts YouTube convertis en chantier concret : MCP Home Assistant Lupo en lecture seule testé avec Kimi et DeepSeek, supervision AirGuard et premier instantané Time M...) — `wiki/Daily/2026/11/2026-11-06-mcp-home-assistant-et-lightroom-testes.md`

2026-11-06 15:45 — Save Dobby [model=deepseek-v4 ; project=11_IOT+07_TRAVELS] : airguard-lupo-reappairage-et-meuble-banquette-v7 (AirGuard Lupo ré-appairé à distance (LQI 56→255, mesures fraîches) et meuble-banquette refondu en aluminium T-slot v7 (sans tiroir, volets rabattables, table coulissante double sens) ; revue WildNexus P0 à jour ; Epson ET-8550 passé en recto seul.) — `wiki/Daily/2026/11/2026-11-06-airguard-lupo-reappairage-et-meuble-banquette-v7.md`

2026-11-06 20:39 — Save Dobby [model=deepseek-v4 ; project=11_IOT+01_AI_IT_TOOLS] : serre-m5-et-incorporation-veille-superagent (Second ZBDongle-E sur M5 temporaire + AirGuard Serre ré-appairé Lupo→M5 ; valve+LuxSerre périmés. Veille DeepSeek SuperAgent : 4 idées incorporées — mémoire par topic, routage léger/lourd, limite projets, batching gateway. Transcripts routés.) — `wiki/Daily/2026/11/2026-11-06-serre-m5-et-incorporation-veille-superagent.md`

2026-11-07 12:26 — Save Codex [model=deepseek-v4-pro ; project=01_AI_IT_TOOLS] : Veille DeepSeek V4 et evolution du systeme PKA (Session multi-projets. (1) Analyse transcript TV privacy (Samsung/ACR/Clean Your TV) puis integration complete : routing vers 01_AI_IT_TOOLS, 6 connaissances capturees dans team...) — `wiki/Daily/2026/11/2026-11-07-veille-deepseek-v4-et-evolution-du-systeme-pka.md`

2026-11-09 23:55 — Save Codex [model=deepseek-v4-pro ; project=11_IOT] : Résurrection du Karotz (miniil OS + OpenKarotz) (Karotz (lapin Violet) ressuscité : WiFi WPA/TKIP sur RUT240 dédié, flash miniil Karotz OS, correctif serveur web (inetd), installation OpenKarotz. LED verte, interface web opéra...) — `wiki/Daily/2026/11/2026-11-09-résurrection-du-karotz-miniil-os-openkarotz.md`

2026-11-10 00:11 — Save Codex [model=deepseek-v4-pro ; project=IOT] : Cozmo compagnon IA + corrections WildNexus (caméra et graphe) (Analyse du Cozmo en compagnon IA local (hôte SDK M5 + cerveau Ollama M1 gemma3:27b vision + Tailscale + RUT240) ; création du fichier de travail cozmo-reborn et backport de 2 le...) — `wiki/Daily/2026/11/2026-11-10-cozmo-compagnon-ia-corrections-wildnexus-caméra-et-graphe.md`

2026-11-10 23:06 — Save Codex [model=deepseek-v4-pro ; project=11_IOT] : Surveillance box Proximus + RPi Lupo et Home (Session IOT. Routage des achats Lupo (suspension VB Air, douche interieure) vers 07_TRAVELS et analyse du transcript MCP Home Assistant. Surveillance ping box Proximus (15 min,...) — `wiki/Daily/2026/11/2026-11-10-surveillance-box-proximus-rpi-lupo-et-home.md`
2026-11-11 15:34 — Save Dobby [model=deepseek-v4 ; project=08_VETALYX] : statuts-vetalyx-traduction-fr-cn (Traduction EN→FR des statuts + audit Renard coherence FR-EN + bilingue FR-CN + corrections date/premier-exercice/Diaho/BCE/exemplaires + docx finaux + archive.) — wiki/Daily/2026-11-11.md

2026-11-11 16:00 — Save Codex [model=deepseek-v4-pro ; project=11_IOT] : RPi Home ressuscité + Z2M réinstallé + serre_temp_hum re-appairé (RPi Home (JC home) remis en service : HA Core fonctionne sur le port 80 (pas 8123, d'où le faux diagnostic de plantage du 07/11), SSH debug permanent activé (clé USB CONFIG), mo...) — `wiki/Daily/2026/11/2026-11-11-rpi-home-ressuscité-z2m-réinstallé-serre-temp-hum-re-appairé.md`

2026-11-11 23:17 — Save Dobby [model=deepseek-v4 ; project=WILDNEXUS + 11_IOT] : wildnexus-p0-engineering-reprise (Rafraîchi 4 State files + backups .bak ; RPi Lupo vérifié vivant — ping LAN/Tailscale, HA Core 80, SSH 22222 ; vanne_serre/LuxSerre → RPi Home ; sous-tension purgée ; WildNexus P0 repris : SOP-16/17/18 créées, ADR-018 référencé, caveats SOP-08/09/13, statut gelé→repris 13 fichiers ; feuille inventaire ; PDF 19 SOP 81 pages.) — wiki/Daily/2026-11-11.md

2026-11-11 23:34 — Save Codex [model=deepseek-v4-pro ; project=01_AI_IT_TOOLS] : iMac miroir de M5 via noVNC (pont WebSocket) (L'iMac 27 Retina 5K 2017 affiche l'écran du M5 en miroir via un pont noVNC. Constats matériels : l'iMac 2017 n'est pas éligible AirPlay Receiver (Apple supporte iMac 2019+), et...) — `wiki/Daily/2026/11/2026-11-11-imac-miroir-de-m5-via-novnc-pont-websocket.md`

2026-11-12 23:08 — Save Codex [model=deepseek-v4-pro ; project=multi-projets] : Dégel WildNexus DEVICE + Ghost WildLens + SELPHY 12V + cohérence TTD (Séance multi-projets. Dégel du sous-projet WildNexus DEVICE (P0 engineering) au pilotage + checklist inventaire générée et imprimée. ARTEON/WildLens : recréation de Ghost décidé...) — `wiki/Daily/2026/11/2026-11-12-dégel-wildnexus-device-ghost-wildlens-selphy-12v-cohérence-t.md`

2026-11-13 22:55 — Save Codex [model=deepseek-v4-pro ; project=AI_IT_TOOLS] : Bootstrap consolidé, matériel canonique, Ghost récupéré, miroir iCloud (Session transverse : refonte du bootstrap en assembleur partagé (pka_bootstrap.py) + règle OUTIL ; listes canoniques photo-materiel.md et lupo-materiel.md ; nettoyage Docker HA...) — `wiki/Daily/2026/11/2026-11-13-bootstrap-consolidé-matériel-canonique-ghost-récupéré-miroir.md`

2026-11-15 15:45 — Save Codex [model=deepseek-v4-pro ; project=ARTEON] : WildLens self-host Ghost Hostinger et renumérotation éditions (Session centrée sur ARTEON/WildLens. Renumérotation des 4 éditions (archivage du transcript brut 04-18 et du template 06-20, ajout Keywords et tone). Correction du prix Ghost (1...) — `wiki/Daily/2026/11/2026-11-15-wildlens-self-host-ghost-hostinger-et-renumérotation-édition.md`

2026-11-15 23:04 — Save Codex [model=deepseek ; project=ARTEON] : Presets Naturaliste 36 + curseur proportionnel MCP + étude L'Instant Lu (Session ARTEON charnière (photo). L'Instant Lu passé au conseil 6 stances : verdict NO-GO « lancer tel quel », recadrage vers presets + WildLens (badge « Vérifié » gelé). Pack p...) — `wiki/Daily/2026/11/2026-11-15-presets-naturaliste-36-curseur-proportionnel-mcp-étude-l-ins.md`

2026-11-20 12:16 — Save Codex [model=deepseek-v4-pro ; project=02_ARTEON] : WildLens passe en francais + clipper iPad (Deux chantiers menés. (1) ARTEON/WildLens : renumérotation Ghost éclaircie (#4→#1, #1→#3, ancienne #3 supprimée), structure 02_ARTEON nettoyée (editions/final/ + fr/, datés arch...) — `wiki/Daily/2026/11/2026-11-20-wildlens-passe-en-francais-clipper-ipad.md`

2026-11-20 20:57 — Save Codex [model=deepseek-v4-pro ; project=PHOTO_AI_JURY] : Argus enrichi — télémétrie EXIF + recadrage assisté (crop overlays) (Session PHOTO_AI_JURY : enrichissement du pipeline Argus. Analyse de 2 CR3 (fous de Bassan, 76-79/100). Nouveaux modules : exif_raw.py (EXIF enrichie), exif_analysis.py (6 audit...) — `wiki/Daily/2026/11/2026-11-20-argus-enrichi-télémétrie-exif-recadrage-assisté-crop-overlay.md`

2026-11-22 14:14 — Save Codex [model=deepseek ; project=ARTEON] : WildLens — clôture éditoriale #4 + template v2 + rendu PDF Ghost (Session ARTEON/WildLens : réconciliation du template éditorial v2 (4 sections Cadre/Virage/Objectif/Constat), correction du script hebdo (fausse alerte), création de la procédur...) — `wiki/Daily/2026/11/2026-11-22-wildlens-clôture-éditoriale-4-template-v2-rendu-pdf-ghost.md`

2026-11-22 22:09 — Save Codex [model=deepseek-v4-pro ; project=WILDNEXUS] : WildNexus M-02 re-validation SOP-01 à SOP-04 sur M5 (Re-validation des phases A→D du prototype M-02 WildNexus sur le M5, avec la nouvelle chaîne d'outillage (Arduino IDE 2.3.10 + esp32 core 3.3.10, arduino-cli 1.6.0, PPK2 piloté...) — `wiki/Daily/2026/11/2026-11-22-wildnexus-m-02-re-validation-sop-01-a-sop-04-sur-m5.md`

2026-11-23 17:47 — Save Codex [model=deepseek ; project=ARTEON] : voix-jc finalisée éditions #1-#4 + impression EPSON + Hammerspoon (Finalisation de la voix JC sur les 4 éditions WildLens : skill voix-jc créé (SKILL.md + référentiel Miel) avec règle de modestie ; #4 validée ; #1/#2/#3 réécrites en voix JC ; 4...) — `wiki/Daily/2026/11/2026-11-23-voix-jc-finalisée-éditions-1-4-impression-epson-hammerspoon.md`

2026-11-23 23:36 — Save Codex [model=deepseek-v4-pro ; project=01_AI_IT_TOOLS] : Consolidation mail + consentement Graph arteon.be + modèles M1 restaurés (Nettoyage des flux mail OAuth morts (email_digest, gmail_gatekeeper, outlook_gatekeeper, outlook_imap) archivés dans _local/archives/mail-oauth-dead-2026-11-23/ ; réponse Orban4...) — `wiki/Daily/2026/11/2026-11-23-consolidation-mail-consentement-graph-arteon-be-modèles-m1-r.md`

2026-11-25 00:52 — Save Codex [model=deepseek ; project=AI_IT_TOOLS] : Harnais PKA (cartographie + routage consolidé) et WildLens 3 sections (Session dense sur le concept de harnais. (1) WildLens : 4 éditions restructurées en 3 sections (Cadre/Constat/Actualité technique, mots-clés en fin) après panel lecteurs ; ancie...) — `wiki/Daily/2026/11/2026-11-25-harnais-pka-cartographie-routage-consolidé-et-wildlens-3-sec.md`

2026-11-25 23:03 — Save Codex [model=deepseek-v4-pro ; project=AI_IT_TOOLS] : Audit skills 73→50 + reMarkable USB + comparatif modèles M1 (Session du 25/11 : (1) reMarkable sans Connect → script pka-remarkable réécrit en upload USB local, 19 SOP + 16 ADR WildNexus envoyés dans WildNexus/SOP et /ADR. (2) Analyse + r...) — `wiki/Daily/2026/11/2026-11-25-audit-skills-73-50-remarkable-usb-comparatif-modèles-m1.md`

2026-11-29 00:04 — Save Codex [model=deepseek-v4-pro ; project=ARTEON] : Reel WildLens Stillness finalise + gabarit + regle multilingue (Production du premier reel Instagram WildLens « Stillness » (rouge-gorge, 15 s, 1080x1920). DaVinci Resolve juge trop lourd -> montage final par script (Pillow + ffmpeg). Texte...) — `wiki/Daily/2026/11/2026-11-29-reel-wildlens-stillness-finalise-gabarit-regle-multilingue.md`

2026-11-29 00:08 — Save Codex [model=deepseek ; project=TRAVELS] : Batch DÉCOUVERTES SITES + règle chemins cliquables (Tri inbox puis batch DÉCOUVERTES : 120 screenshots Instagram SITES/ (81 nouvelles injectées, 39 déjà traitées) → 71 fiches générées + auto-validées → lupo-planner-import.json (5...) — `wiki/Daily/2026/11/2026-11-29-batch-découvertes-sites-règle-chemins-cliquables.md`

2026-11-30 09:25 — Save Codex [model=kimi-code ; project=AI_IT_TOOLS] : Dobby mobile vocal et optimisation du contexte (Architecture mobile et vocale définie pour Dobby : Cherry Studio comme client iPhone/iPad d’un agent complet sur M5, Siri/Raccourcis pour le pilote CarPlay, accès par Tailscale....) — `wiki/Daily/2026/11/2026-11-30-dobby-mobile-vocal-et-optimisation-du-contexte.md`

2026-11-30 10:05 — Save Codex [model=deepseek ; project=01_AI_IT_TOOLS] : Dobby mobile & pocket (voix, lanceur, régénération) + presets photo (Deux volets. (1) Dobby hors bureau : prompt mobile condensé (voix) + prompt pocket (terminal) + mode --pocket dans bin/dobby.sh + générateur pka_pocket_build.py (snapshot dérivé...) — `wiki/Daily/2026/11/2026-11-30-dobby-mobile-pocket-voix-lanceur-régénération-presets-photo.md`

2026-11-30 21:26 — Save Codex [model=kimi-code ; project=11_IOT] : GRILLPLATS Matter — automatisation préparée et diagnostic appairage (Préparation dans Home Assistant de la commande future des enceintes du bureau selon la sortie audio et l’application au premier plan sur le M5. Matter Server, Thread, Companion...) — `wiki/Daily/2026/11/2026-11-30-grillplats-matter-automatisation-préparée-et-diagnostic-appa.md`

2026-11-30 22:02 — Save Codex [model=deepseek-v4-pro ; project=IOT+VETALYX+TRAVELS] : Inventaire Lupo + VETALYX dette DiaHo + GRILLPLATS pivot Matter (Session multi-projets. TRAVELS : inventaire matériel du van Lupo créé (CSV 40 items techniques + taxonomie 15 familles / 4 axes orthogonaux). VETALYX : analysé le mail de Jacque...) — `wiki/Daily/2026/11/2026-11-30-inventaire-lupo-vetalyx-dette-diaho-grillplats-pivot-matter.md`

2026-12-02 11:02 — Save Codex [model=deepseek-v4-pro ; project=TRAVELS] : photos-apple-decouvertes-email-simplifie (Pont Apple Photos (albums SITES/AI KNOW HOW) vers pipeline decouvertes : photos_pull.py corrige, 35 photos tirees, 29 injectees, 17 lieux valides ; collecteur Telegram DECOUVERT...) — `wiki/Daily/2026/12/2026-12-02-photos-apple-decouvertes-email-simplifie.md`

2026-12-02 23:19 — Save Codex [model=deepseek ; project=AI_IT_TOOLS] : Benchmark Nod n8n + désinstallation (Analyse transcript Nod (agent personnel open source n8n), benchmark sur M5 via WhatsApp + DeepSeek V4 Pro (5 tests OK : recherche exacte, rappel, mémoire, voix STT/WAV), verdict...) — `wiki/Daily/2026/12/2026-12-02-benchmark-nod-n8n-désinstallation.md`

2026-12-02 23:58 — Save Codex [model=deepseek ; project=11_IOT] : Réseau bureau — IP statiques (7/8) + outil pka-net (Diagnostic complet du LAN du bureau (un seul /23 192.168.128.0/23, Internet Box Proximus) révélant une dérive d'IP DHCP après coupures de courant. Création de l'outil bin/pka-ne...) — `wiki/Daily/2026/12/2026-12-02-réseau-bureau-ip-statiques-7-8-outil-pka-net.md`

2026-12-03 23:54 — Save Codex [model=deepseek ; project=ARTEON] : WildLens thème mobile + reels Instagram + trace WILDNEXUS_BAT (Session WildLens/ARTEON + WILDNEXUS : resserrement du thème Ghost mobile (sommaire remonté de 1101→663 px, visible au 1er écran iPhone), gestion des reels Instagram (v3 retenu,...) — `wiki/Daily/2026/12/2026-12-03-wildlens-thème-mobile-reels-instagram-trace-wildnexus-bat.md`

2026-12-04 23:40 — Save Codex [model=deepseek-v4-pro ; project=07_TRAVELS] : Roadtrip Moselle rythme libre + réserves + impression A4 (Session centrée sur le roadtrip Moselle (Koblenz → source) : inventaire des zones protégées du tracé (PNR Ballons des Vosges, Moselle sauvage, Haff Réimech, Natura 2000 Mosel) a...) — `wiki/Daily/2026/12/2026-12-04-roadtrip-moselle-rythme-libre-réserves-impression-a4.md`

2026-12-04 23:52 — Save Codex [model=deepseek-v4-pro ; project=TRAVELS] : Banquette Lupo v10 — design final cornières U + VHB (Finalisation du design v10 du meuble banquette Lupo : 3 caissons 340+285+285 x 550 x 257 mm, cornières U (jour 11) collées VHB 4941 + AP115, assise HPL compact 10 mm, panneaux A...) — `wiki/Daily/2026/12/2026-12-04-banquette-lupo-v10-design-final-cornières-u-vhb.md`

2026-12-05 00:07 — Save Codex [model=deepseek-v4-pro ; project=TRAVELS] : EPSON ET-8550 — impression débloquée + file CUPS réalignée (Impression V10.md débloquée : la file CUPS du Mac (EPSON_ET_8550_Series_3) pointait sur l'ancienne IP 192.168.129.200 alors que l'EPSON est en IP fixe 192.168.128.143 depuis le...) — `wiki/Daily/2026/12/2026-12-05-epson-et-8550-impression-débloquée-file-cups-réalignée.md`

2026-12-05 11:17 — Save Codex [model=deepseek ; project=PHOTO_NATURE] : Veille transcripts — ChatGPT Dots (sécurité) + dénoisage DxO PureRaw (Session veille/analyse : (1) transcript ChatGPT Dots (agents autonomes OpenAI) analysé → ne pas adopter, risque sécurité (mémoire opaque non supprimable, prompt injection, confi...) — `wiki/Daily/2026/12/2026-12-05-veille-transcripts-chatgpt-dots-sécurité-dénoisage-dxo-purer.md`

2026-12-05 11:18 — Save Codex [model=deepseek ; project=TRAVELS] : Banquette v10 plan découpe caisson A + diagnostic Epson AirPrint + chemins cliquables Obsidian (Session transverse. (1) Banquette Lupo v10 : plan de découpe du caisson A (le plus large) recalculé avec kerf 3 mm sur barres de 60 cm (10 barres), fichier créé. (2) Diagnostic...) — `wiki/Daily/2026/12/2026-12-05-banquette-v10-plan-découpe-caisson-a-diagnostic-epson-airpri.md`

2026-12-05 23:32 — Save Codex [model=deepseek-v4-pro ; project=TRAVELS] : Banquette v11 + Roadtrip Moselle v2 (circuit en boucle) (Deux chantiers 07_TRAVELS. (1) Meuble banquette v11 : profondeur 550→575 mm sur les 3 caissons, panneaux fixes option B (cotes intérieures +12 mm, 2×6 mm de rainure), plan caiss...) — `wiki/Daily/2026/12/2026-12-05-banquette-v11-roadtrip-moselle-v2-circuit-en-boucle.md`

2026-12-06 11:59 — Save Codex [model=deepseek-v4-pro ; project=AI_IT_TOOLS] : Veille IA cout/puissance + purge Honcho + cartographie marche (Session de veille IA large spectre : analyse de MiniMax M4 et de ses signaux disruptifs (silicium Huawei Ascend, open-weight chinois, sparse attention), puis elargissement aux 6...) — `wiki/Daily/2026/12/2026-12-06-veille-ia-cout-puissance-purge-honcho-cartographie-marche.md`

2026-12-06 14:24 — Save Codex [model=deepseek-v4-pro ; project=AI_IT_TOOLS] : Harnais engineering 2.0 - veille + revue + audit MCP + scoping (Deuxieme moitie de session centree sur le harnais Dobby : analyse du transcript Harness Engineering 2.0 (Rajistics), revue du harnais (P1/P2/P3), veille harnais hebdo (MCP state...) — `wiki/Daily/2026/12/2026-12-06-harnais-engineering-2-0-veille-revue-audit-mcp-scoping.md`

2026-12-06 17:33 — Save Codex [model=deepseek ; project=01_AI_IT_TOOLS] : QC unifié + remédiation sécurité (purge historique) + veille harnais (Session majeure système : (1) construction de bin/pka-qc, orchestrateur QC unifié (vault/system/mcp/ttd → score 0-100 + journal JSONL de benchmarking) ; (2) veille web 4 sous-ag...) — `wiki/Daily/2026/12/2026-12-06-qc-unifié-remédiation-sécurité-purge-historique-veille-harna.md`

2026-12-06 21:10 — Save Codex [model=deepseek-v4-pro ; project=TRAVELS] : Banquette Lupo v11 — BOM finalisée + sourcing (Finalisation de la BOM du meuble banquette Lupo v11 : cornière U commandée (20×15×20×1,5, 580 mm brut), VHB 3M GPH-110GF (19 mm × 11 m), aimants à pot GTN-20 (Ø20 mm, M4) + cont...) — `wiki/Daily/2026/12/2026-12-06-banquette-lupo-v11-bom-finalisée-sourcing.md`

2026-12-06 22:57 — Save Codex [model=deepseek-v4-pro ; project=TRAVELS] : Ornitho Moselle eBird + garde-fou G5 + revue Instagram/Faune Autour (Compilation ornitho hiver du roadtrip Moselle v2 via API eBird (Koblenz 64 esp., Trier 47 esp. réels datés ; LU/FR quasi vides — réseau Observation International non-eBird, API...) — `wiki/Daily/2026/12/2026-12-06-ornitho-moselle-ebird-garde-fou-g5-revue-instagram-faune-aut.md`

2026-12-07 17:13 — Save Codex [model=deepseek-v4-pro ; project=TRAVELS] : Roadtrip Moselle — Découvertes, carte, réserves, PDF (Enrichissement de la fiche roadtrip Moselle (07_TRAVELS) depuis la base DÉCOUVERTES : bin/pka-roadtrip-enrich (détour routier ≤ 20 km, dédoublonnage GPS), carte Leaflet 5 couche...) — `wiki/Daily/2026/12/2026-12-07-roadtrip-moselle-découvertes-carte-réserves-pdf.md`

2026-12-07 17:16 — Save Codex [model=deepseek ; project=VETALYX] : VETALYX — avis préliminaire ISC au notaire (Session juridique VETALYX : objet social (Art. 5) fourni à JC ; notaire identifié (Maître Olivier Jacques, Herstal) ; email d'avis préliminaire sur le filtrage ISC (accord coop....) — `wiki/Daily/2026/12/2026-12-07-vetalyx-avis-préliminaire-isc-au-notaire.md`

2026-12-07 18:35 — Save Codex [model=deepseek ; project=IOT] : IOT — CAN bus v1.2 + VB FullAir + pédagogie CAN (Session IOT/CAN : SPEC-CAN-BUS v1.2 (~33 candidats, ajout temp huile/catalyseur + Ford-spécifique AdBlue/huile/alternateur/confort/FAP) ; VB FullAir identifié (suspension complè...) — `wiki/Daily/2026/12/2026-12-07-iot-can-bus-v1-2-vb-fullair-pédagogie-can.md`

2026-12-07 19:09 — Save Codex [model=deepseek ; project=IOT] : IOT — recadrage Lupo : Bluetti (alim + recharge), Exosfer/assiette retirés, périmètre 15/12 figé (Passe de recadrage du dossier IOT Lupo (07/12) : Bluetti Elite 100 V2 reçue et alimente le RPi (230 V + alim officielle, alarme HA au lieu d'UPS) et le RUT240 (12 V DC) ; rechar...) — `wiki/Daily/2026/12/2026-12-07-iot-recadrage-lupo-bluetti-alim-recharge-exosfer-assiette-re.md`

2026-12-07 20:11 — Save Codex [model=deepseek ; project=PHOTO] : PHOTO — agrégation 02_PHOTO (capture/jury/edition) + outils pka-move/pka-save (Session : agrégation des 3 projets photo (ARTEON + PHOTO_AI_JURY + PHOTO_NATURE) dans 02_PHOTO/ (capture → jury → édition), portefeuille 10 → 8 projets ; création des outils pka...) — `wiki/Daily/2026/12/2026-12-07-photo-agrégation-02-photo-capture-jury-edition-outils-pka-mo.md`

2026-12-07 23:35 — Save Codex [model=deepseek ; project=WILDNEXUS] : Réorganisation WildNexus + purge Faune Autour + suppression VENTE_OCCASION (Session de remise en ordre PKA. WildNexus réorganisé (ombrelle + sous-projets : WILDMESH promu en dossier frère, INDEX.md ombrelle créé, device corrigé en caméra-piège images+au...) — `wiki/Daily/2026/12/2026-12-07-réorganisation-wildnexus-purge-faune-autour-suppression-vent.md`

2026-12-08 11:35 — Save Codex [model=deepseek ; project=IOT] : WiCAN Pro banc hors véhicule + pigtail OBD + veille DeepSeek SuperAgent (WiCAN Pro en main (hors van) : checklist de banc sans véhicule préparée (alim 12 V pin 16/4-5, USB-C non alimentant, Wi-Fi 2,4 GHz only, MQTT/HA) + pigtail femelle OBD2 référenc...) — `wiki/Daily/2026/12/2026-12-08-wican-pro-banc-hors-véhicule-pigtail-obd-veille-deepseek-sup.md`

2026-12-08 16:49 — Save Codex [model=deepseek ; project=VETALYX] : VETALYX : recherche OEM santé large spectre + rapport PDF + analyse transcript IA + nettoyage git (Recherche stratégique de produits OEM européens (diagnostic + confort santé) pour la réunion VETALYX : 5 annexes sourcées, synthèse, fiche fournisseurs, rapport PDF imprimé. Ver...) — `wiki/Daily/2026/12/2026-12-08-vetalyx-recherche-oem-santé-large-spectre-rapport-pdf-analys.md`
