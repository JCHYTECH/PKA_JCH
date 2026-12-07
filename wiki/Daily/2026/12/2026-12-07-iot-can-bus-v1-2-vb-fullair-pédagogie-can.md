---
date: 2026-12-07
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-07 — IOT — CAN bus v1.2 + VB FullAir + pédagogie CAN

## Session — 18:35 — IOT — CAN bus v1.2 + VB FullAir + pédagogie CAN

### Contexte
- Modèle : deepseek
- Projet : IOT

### Résumé
Session IOT/CAN : SPEC-CAN-BUS v1.2 (~33 candidats, ajout temp huile/catalyseur + Ford-spécifique AdBlue/huile/alternateur/confort/FAP) ; VB FullAir identifié (suspension complète + auto-nivelant, 9 990 € HT) ; document pédagogique CAN bus créé.

### Actions
1. SPEC-CAN-BUS.md v1.2 (temp huile 0x5C, catalyseur 0x3C/0x3D, §3.3 Ford-spécifique). 2. thread-iot.md propagé (décisions + TTD VB FullAir hors OBD). 3. hardware-state.md : achat suspension VB Air 9 990 € HT ajouté. 4. PEDAGOGIE-CAN-BUS.md créé.

### Décisions
Spec CAN v1.2 : candidats ~27 → ~33, lecture seule, aucune écriture ECU. VB FullAir : paramètres hors OBD (unité ASCU séparée), chemin séparé P2.

### Prochaines étapes
1. Validation locale WiCAN (RUT240 + PIDs) avant le 15/12. 2. VB FullAir : confirmer modèle 2C/4C + interface ASCU si intégration voulue. 3. HA Companion sur iPhone puis iPad.
