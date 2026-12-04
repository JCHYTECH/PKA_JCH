---
date: 2026-12-05
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-05 — EPSON ET-8550 — impression débloquée + file CUPS réalignée

## Session — 00:07 — EPSON ET-8550 — impression débloquée + file CUPS réalignée

### Contexte
- Modèle : deepseek-v4-pro
- Projet : TRAVELS

### Résumé
Impression V10.md débloquée : la file CUPS du Mac (EPSON_ET_8550_Series_3) pointait sur l'ancienne IP 192.168.129.200 alors que l'EPSON est en IP fixe 192.168.128.143 depuis le 03/12. File réalignée → impression OK (5 pages). Règle durable ajoutée à plan-reseau-ip-statiques.md : réaligner la file CUPS après tout changement d'IP (commit 8c66ff7).

### Actions
- Diagnostiqué la file CUPS bloquée (Connecting to printer / offline).
- Réaligné EPSON_ET_8550_Series_3 → ipp://192.168.128.143/ipp/print.
- Imprimé meuble-banquette-v10.md (5 pages, OK).
- Ajouté la note CUPS au plan réseau (2 endroits) + commit 8c66ff7.

### Décisions
- Power Off Timer = OFF + Sleep Timer = 60 min → EPSON toujours prête (réveil auto depuis la veille, jamais hors tension).
- Règle durable : réaligner les files CUPS des imprimantes après changement d IP.

### Prochaines étapes
- Rien de bloquant — EPSON opérationnelle en IP fixe 192.168.128.143.
