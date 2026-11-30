---
date: 2026-11-30
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-11-30 — Dobby mobile & pocket (voix, lanceur, régénération) + presets photo

## Session — 10:05 — Dobby mobile & pocket (voix, lanceur, régénération) + presets photo

### Contexte
- Modèle : deepseek
- Projet : 01_AI_IT_TOOLS

### Résumé
Deux volets. (1) Dobby hors bureau : prompt mobile condensé (voix) + prompt pocket (terminal) + mode --pocket dans bin/dobby.sh + générateur pka_pocket_build.py (snapshot dérivé de etat-projets.md) + doc apports/défauts + impression en ordre inverse. (2) Photo : 3 transcripts analysés et routés dans 06_PHOTO_NATURE ; presets XMP WildLens générés (NB Yarrow Contraste/Sepia, Vignette radiale-M) selon la convention -M d'Argus ; doublon Dramatic-Wildlife retiré. Triage mail remis à jour (10 mails) + LaunchAgent gmail-imap-processor créé.

### Actions
- Créé JCH_Inbox/99_SYSTEM/dobby-mobile-prompt.md (voix) et dobby-pocket-prompt.md (terminal).
- Ajouté le mode --pocket (-k) à bin/dobby.sh : 4e niveau bootstrap (complet > pocket > quick > project).
- Créé scripts/pka_pocket_build.py : régénère la section snapshot des 2 prompts depuis etat-projets.md.
- Corrigé bin/pka-print : outputorder=reverse (pages en ordre inverse) ; imprimé le doc apports/installation.
- Analysé + routé 3 transcripts (Yarrow, Dumbleton x2) vers 06_PHOTO_NATURE/99_REFERENCES/.
- Généré presets XMP WildLens dans 02_ARTEON/presets-naturaliste/ (NB Yarrow Contraste, NB Yarrow Sepia, Vignette radiale-M + masks.yaml + README) ; retiré le doublon Dramatic Wildlife.
- Triage mail : 10 mails routés + LaunchAgent com.dobby.gmail-imap-processor créé et chargé.

### Décisions
- Voix = couche de transport (DeepSeek texte-only) : le prompt système marche tel quel en voix, pas besoin de modèle audio séparé.
- --pocket = 4e mode de bootstrap (complet > pocket > quick > project).
- Snapshot des prompts dérivé de etat-projets.md (un champ = un écrivain), plus de duplication manuelle.
- CarPlay verrouillé sur Siri : le raccourci Siri est la seule voie mains-libres aujourd'hui (à monter).
- Convention presets -M (masques) d'Argus appliquée : Vignette radiale-M + sidecar masks.yaml ; globaux sans suffixe.

### Prochaines étapes
- Monter le raccourci Siri CarPlay (recette documentée, non déployée).
- Déployer dobby-mobile-prompt.md dans Open WebUI (ou Cherry Studio TestFlight) sur iPhone/iPad.
- Optionnel : LaunchAgent quotidien pka-pocket-build.
- Copier les presets vers le dossier Develop Presets de Lightroom (option B).
- PHOTO_AI_JURY : recueillir les choix A/B de JC sur image inédite.
