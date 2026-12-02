---
date: 2026-12-02
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-02 — Benchmark Nod n8n + désinstallation

## Session — 23:19 — Benchmark Nod n8n + désinstallation

### Contexte
- Modèle : deepseek
- Projet : AI_IT_TOOLS

### Résumé
Analyse transcript Nod (agent personnel open source n8n), benchmark sur M5 via WhatsApp + DeepSeek V4 Pro (5 tests OK : recherche exacte, rappel, mémoire, voix STT/WAV), verdict « n'apporte rien de plus » que Dobby + Cherry Studio → désinstallation complète. Découverte HAOS 18.5 (CVE-2026-98432).

### Actions
Analyse + routage transcript Nod ; installation Nod v0.10.6 sur M5 ; benchmark 5 tests ; désinstallation complète (app + VM + données) ; ajout TTD IOT HAOS 18.5

### Décisions
Nod désinstallé (n'apporte rien de plus que Dobby + Cherry Studio) ; retenir patterns Vault + permission model pour le harnais ; RPi Home/Lupo à mettre à jour HAOS 18.5

### Prochaines étapes
Intégrer Vault/checker au harnais Dobby + decision-gate (P2 Forge/Araignée) ; MAJ HAOS 18.5 RPi (P1 IOT) ; retirer session WhatsApp Nod de l'iPhone (JC) ; poursuivre Cherry Studio + Dobby mobile
