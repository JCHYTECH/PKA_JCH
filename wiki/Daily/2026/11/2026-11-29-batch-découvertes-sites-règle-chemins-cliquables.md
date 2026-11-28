---
date: 2026-11-29
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-11-29 — Batch DÉCOUVERTES SITES + règle chemins cliquables

## Session — 00:08 — Batch DÉCOUVERTES SITES + règle chemins cliquables

### Contexte
- Modèle : deepseek
- Projet : TRAVELS

### Résumé
Tri inbox puis batch DÉCOUVERTES : 120 screenshots Instagram SITES/ (81 nouvelles injectées, 39 déjà traitées) → 71 fiches générées + auto-validées → lupo-planner-import.json (591 spots). Bug analyzer.py corrigé (le modèle émet un bloc thinking → call_claude lisait resp.content[0].text = None, pipeline en panne silencieuse). Convention chemins cliquables vérifiée (test réel obsidian:// + open -R) et gravée en règle SOUL + pense-bête wiki + pointeur USER.

### Actions
Routé Guide_Imprimante_macOS.docx → 06_PHOTO_NATURE/tech/printing/ et note-acces-domotique.md → 11_IOT/ · Injecté 81 screenshots SITES (inject_sites.py) + analyzer.py (SKIP_OVERPASS) → 71 fiches (75 lieux, 4 doublons, 6 skipped) · Corrigé call_claude (bloc thinking) dans analyzer.py + inject_notes.py · Ajouté flag SKIP_OVERPASS à query_overpass (Overpass down) · auto_validate.py (71 fiches) + decouvertes-to-planner.py → 591 spots · Archivé originaux SITES/ → RAW/SITES_ARCHIVES/2026-11-28/ · Créé wiki/chemins-cliquables.md + pointeur USER.md + règle SOUL.md

### Décisions
Règle SOUL (2026-11-29) : ne jamais piloter Terminal via osascript do script pour ouvrir un fichier (ferme la fenêtre Zsh de JC) — utiliser obsidian://, file://, open -R · SKIP_OVERPASS pour contourner l'indisponibilité Overpass (backfill possible via backfill_overpass.py)

### Prochaines étapes
JC : importer lupo-planner-import.json dans Lupo Planner · 3 transcripts Lightroom en attente d'analyse-transcript (david-yarrow, copy-this-editing-style, vignette) · Backfill Overpass (réserves/restos) quand l'API revient · Archiver email_imports ORBAN45 (résolu 24/11)
