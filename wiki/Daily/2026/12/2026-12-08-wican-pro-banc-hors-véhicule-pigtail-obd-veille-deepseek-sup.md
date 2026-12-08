---
date: 2026-12-08
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-08 — WiCAN Pro banc hors véhicule + pigtail OBD + veille DeepSeek SuperAgent

## Session — 11:35 — WiCAN Pro banc hors véhicule + pigtail OBD + veille DeepSeek SuperAgent

### Contexte
- Modèle : deepseek
- Projet : IOT

### Résumé
WiCAN Pro en main (hors van) : checklist de banc sans véhicule préparée (alim 12 V pin 16/4-5, USB-C non alimentant, Wi-Fi 2,4 GHz only, MQTT/HA) + pigtail femelle OBD2 référencé (~10 € Amazon BE). Veille : Short Nerdy Kings DeepSeek Super Agent analysé (redondant avec 07/11-26/11, écart coût 3,8 vs 3,28 à réconcilier). Compte Amazon : aucune API client, demande Demander mes données faite pour exporter les commandes (suivi team.db #6).

### Actions
Créé iot-van/BENCH-TEST-WICAN.md ; édité iot-van/OPERATIONS-CAN-OBD.md (référence + note préalable) ; créé TEAM_Inbox/2026-12-08_dobby_analyse-transcript-nerdy-kings-deepseek-superagent.md ; routé transcript vers 01_AI_IT_TOOLS/99_REFERENCES/deepseek-superagent_2026-11-09/ ; inséré follow_up team.db #6 (export commandes Amazon) ; mis à jour thread-iot.md.

### Décisions
Pigtail femelle OBD2 16 fils YAODHAOD B0F5G9Z4DM (~10 €) = référence d'achat pour alimenter le WiCAN au banc ; WiCAN Pro non vendu sur Amazon BE (Crowd Supply/Mouser) ; pas de Playwright connecté pour l'historique de commandes — export officiel Demander mes données retenu.

### Prochaines étapes
JC : acheter le pigtail + exécuter le banc (BENCH-TEST-WICAN.md) avant l'intervention van du 10/12 ; déposer le ZIP Amazon des commandes dans 00_INBOX pour ingestion CSV.
