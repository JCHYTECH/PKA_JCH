---
date: 2026-12-05
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-05 — Banquette v10 plan découpe caisson A + diagnostic Epson AirPrint + chemins cliquables Obsidian

## Session — 11:18 — Banquette v10 plan découpe caisson A + diagnostic Epson AirPrint + chemins cliquables Obsidian

### Contexte
- Modèle : deepseek
- Projet : TRAVELS

### Résumé
Session transverse. (1) Banquette Lupo v10 : plan de découpe du caisson A (le plus large) recalculé avec kerf 3 mm sur barres de 60 cm (10 barres), fichier créé. (2) Diagnostic réseau M5 (filaire + Wi-Fi sains) et impression iPhone vers Epson ET-8550 : cause Epson Smart Panel (désinstallée) + redémarrage, AirPrint rétabli ; format photo non-A4 expliqué (iOS force 4x6, pas de forçage A4 global sur ET-8550) ; reste un iPhone sur 5 GHz qui n'imprime pas (VPN/band steering à investiguer). (3) Obsidian : plugin Advanced URI v2.2.1 installé, règle chemins cliquables passée à openmode=split.

### Actions
Diagnostic réseau M5 (ports, interfaces, route, DNS, latence). Diagnostic Epson ET-8550 via SNMP/IPP (idle, encre 50-61%, file vide). Résolution AirPrint iPhone (Smart Panel désinstallée + redémarrage), consignée dans MEMORY.md. Plan de découpe caisson A avec kerf 3 mm, fichier créé. Installation plugin Advanced URI v2.2.1 + mise à jour SOUL.md et wiki/chemins-cliquables.md.

### Décisions
Kerf pris dans la chute, cotes nominales exactes (550/300/245/200 mm), ne pas couper à 298,5 mm. AirPrint natif iOS, Smart Panel inutile pour imprimer. Chemins cliquables via obsidian://advanced-uri avec openmode=split.

### Prochaines étapes
Résoudre impression iPhone 5 GHz (vérifier VPN, forcer 2,4 GHz ou régler band steering). Produire le proto caisson A. Redémarrer Obsidian et activer Advanced URI.
