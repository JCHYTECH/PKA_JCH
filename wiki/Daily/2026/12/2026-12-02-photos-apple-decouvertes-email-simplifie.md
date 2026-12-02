---
date: 2026-12-02
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-02 — photos-apple-decouvertes-email-simplifie

## Session — 11:02 — photos-apple-decouvertes-email-simplifie

### Contexte
- Modèle : deepseek-v4-pro
- Projet : TRAVELS

### Résumé
Pont Apple Photos (albums SITES/AI KNOW HOW) vers pipeline decouvertes : photos_pull.py corrige, 35 photos tirees, 29 injectees, 17 lieux valides ; collecteur Telegram DECOUVERTES mis en silence. Pipeline email simplifie : archivage fetch/processor/email_imports, gateway repare (routage par alias +dobby+projet, +unsubscribe). Liste adresses Dobby a jour + regle chemin en tete des fichiers.

### Actions
photos_pull.py corrige (casse, dedoublonnage, fallback iCloud) ; pull 35 photos ; inject 29 ; analyzer + auto_validate vers 17 fiches VALIDATED_PLACES ; mute com.pka.decouvertes (.disabled) ; nettoyage inbox (45 doublons supprimes, 12 deplaces) ; archivage gmail_imap_fetch/processor + email_imports + email_routing.json ; gmail_common.py extrait ; gateway repare (import, OUTPUT_ROOT email_triage, +unsubscribe, mark_read_archive) ; +unsubscribe route vers _UNSUBSCRIBE ; liste adresses Dobby + tri alpha + impression ; regle chemin en tete ajoutee a SOUL.md

### Décisions
collecteur Telegram DECOUVERTES en silence reversible (remplace par Apple Photos) ; bot Dobby Telegram conserve ; gateway par alias = source unique, fetch/processor archives ; +unsubscribe vers _UNSUBSCRIBE ; regle durable : chemin d'acces en tete de tout fichier cree

### Prochaines étapes
JC : retirer 2 DNG de l'album SITES ; ajouter 12 captures AI KNOW HOW a l'album ; definir cible des 4 AI KNOW HOW tires ; P0 van 15/12 (revalider lot P1) ; VETALYX mail Chinois + R3 garantie Dixun
