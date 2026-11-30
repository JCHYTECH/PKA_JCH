---
date: 2026-11-30
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-11-30 — Inventaire Lupo + VETALYX dette DiaHo + GRILLPLATS pivot Matter

## Session — 22:02 — Inventaire Lupo + VETALYX dette DiaHo + GRILLPLATS pivot Matter

### Contexte
- Modèle : deepseek-v4-pro
- Projet : IOT+VETALYX+TRAVELS

### Résumé
Session multi-projets. TRAVELS : inventaire matériel du van Lupo créé (CSV 40 items techniques + taxonomie 15 familles / 4 axes orthogonaux). VETALYX : analysé le mail de Jacques Noury (29/11) sur la dette DiaHo→Euro Land (société de management de Peiwen) ; brouillon de réponse intégrant la scission facture/VETALYX et l'option désengagement (JC+Alain = 43% de DiaHo). IOT : GRILLPLATS — mode Zigbee caché confirmé non fonctionnel (4 essais, zéro join), pivot vers Matter/Apple Home ; accès SSH (22222) et MQTT (1883, user addons) du RPi Home documentés.

### Actions
- TRAVELS : créé `LUPO/inventaire-materiel.csv` (40 items techniques pré-remplis, BOM UTF-8) + `LUPO/inventaire-materiel-taxonomie.md` (15 familles, 4 axes, zones de localisation).
- VETALYX : lu thread + pacte v4 + statuts v3 ; produit un brouillon de réponse mail (scission + option désengagement) ; sous-agent Renard ouvert mais livrable non reçu (canal faillible).
- IOT : établi l'accès SSH root@192.168.129.57:22222 + MQTT 1883 ; piloté Zigbee2MQTT via MQTT ; confirmé que la GRILLPLATS n'entre pas en mode Zigbee.

### Décisions
- TRAVELS : taxonomie d'inventaire à 4 axes orthogonaux (famille · alimentation · saison · localisation) ; CSV canonique séparateur ';'.
- VETALYX : scission nette facture Euro Land (DiaHo) / constitution VETALYX ; présenter le désengagement pré-signature comme option légitime (Jacques, voire Peiwen) ; JC+Alain portent le règlement auprès de Wu.
- IOT : abandon du mode Zigbee GRILLPLATS (indisponible sur l'exemplaire) ; bascule sur le mode officiel Matter/Thread via Apple Home puis partage multi-admin.

### Prochaines étapes
- IOT (demain) : appairer la GRILLPLATS dans Apple Home (scan QR), puis partage Matter → HA ; si échec, vérifier le réseau Thread de l'Apple TV.
- VETALYX : JC valide le brouillon de mail + confirme le capital DiaHo (détenteurs des 57 %, Jacques actionnaire ?) ; sauvegarder le mail en legal/courriers/.
- TRAVELS : JC remplit localisation + saison + les 8 familles non techniques du CSV.
