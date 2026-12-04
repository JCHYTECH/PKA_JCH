---
date: 2026-12-04
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-04 — Roadtrip Moselle rythme libre + réserves + impression A4

## Session — 23:40 — Roadtrip Moselle rythme libre + réserves + impression A4

### Contexte
- Modèle : deepseek-v4-pro
- Projet : 07_TRAVELS

### Résumé
Session centrée sur le roadtrip Moselle (Koblenz → source) : inventaire des zones protégées du tracé (PNR Ballons des Vosges, Moselle sauvage, Haff Réimech, Natura 2000 Mosel) avec priorité photo sur les cabanes d'observation, et spots nuit proches des réserves. Réécriture complète en « rythme libre » (suppression durée/horaire/J1-J4). En parallèle, bin/pka-print corrigé pour forcer l'A4 (papersize + Ghostscript) et défaut papier EPSON passé en A4.

### Actions
- Inventaire zones protégées Moselle (FR/LU/DE) + priorité photo (cabane = spot) dans moselle_koblenz_a_la_source.md
- Spots nuit près des réserves (Haff Réimech→Remerschen Breicherwee, Moselle sauvage→Bayon, Calmont→Bremm)
- Réécriture rythme libre : suppression durées/heures/J1-J4 (.md + ARTEON.html + carte.html)
- bin/pka-print : papersize=a4 + force_a4() (Ghostscript) pour tout PDF en A4
- Défaut papier EPSON ET-8550 en A4 (lpoptions media=A4 sur 3 files) + vérif IPP (media-default = A4)
- PDF executive summary converti en A4

### Décisions
- Roadtrips : philosophie « au fil de la route » — plus de durée départ/arrivée ni entre étapes ; on accélère/ralentit/skippe
- Règle photo : cabane/observatoire = signal fiable de spot photo wildlife (priorité max)
- Impression PKA : A4 systématique (pka-print force l'A4 sur tout PDF entrant)

### Prochaines étapes
- Appliquer éventuellement le « rythme libre » aux autres roadtrips (Japon, Normandie, Baie de Somme…)
- Réserver l'IP de l'EPSON en DHCP (item déjà ouvert en TTD AI_IT_TOOLS)
- Confirmer les GPS des spots nuit (Park4Night/Street View) avant départ
