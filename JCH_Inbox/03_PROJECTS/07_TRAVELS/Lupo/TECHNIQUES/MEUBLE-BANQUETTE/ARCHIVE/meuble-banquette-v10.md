# Meuble banquette — v10 Profilés aluminium (cornières U + VHB)

> **Statut : DESIGN FINAL v10** ✅ — succède au v9 (goulotte U), archivé le 2026-12-04.
> **Changement clé :** l'assise coulisse dans des **cornières U collées au VHB** (plus de goulotte vissée → aucune tête de vis dans le jour) ; les équerres sont des **3 voies insérées en rainure**.
> **Empreinte :** 91 × 55 cm · **Hauteur hors tout : 25,7 cm** (contrainte mesurée : 26 cm → marge 3 mm).
> **Matériau :** ossature **profilé 2020 (20×20, rainure 6 mm)** + **cornière U (jour 11, branche 2,5)** + panneaux **Alupanel 3 mm** + assise **HPL compact 10 mm**.
> **Charge :** assise **80 kg** ponctuel (portée par le cadre) · assise sortie **~20 kg** (portée par les cornières).

---

## 1. Évolutions depuis le v9

| | v9 (goulotte U vissée) | **v10 (cornière U + VHB)** |
|---|---|---|
| Mécanisme de coulisse | 2 goulottes U 13-14 mm vissées | **2 cornières U (jour 11) collées** |
| Fixation du rail | vis par le dessus (tête dans le jour) | **VHB 4941 + AP115** (aucune tête) |
| Équerres | 3 voies iMetrx | **3 voies JiGiU (kit Amazon)** |
| Assise | HPL compact 12 mm | **HPL compact 10 mm** |
| Panneaux | Dibond 3 mm | **Alupanel 3 mm** |
| Empreinte | 92 × 54 cm | **91 × 55 cm** |
| Montant | 204 mm | **200 mm** |
| Profondeur | 540 mm | **550 mm** |

**Pourquoi c'est mieux :** plus aucune vis dans le chemin de coulisse (le VHB remplace le vissage), une cornière plus simple et moins chère que la goulotte, et des panneaux Alupanel légers au lieu du Dibond.

---

## 2. Architecture — par caisson

```
        ┌────────── ASSISE (HPL 10, coulisse 300 mm double sens) ──────────┐
        │  glisse dans 2 CORNIÈRES U collées (VHB) sur le dessus des rails │
   4 MONTANTS (200)                              panneaux fixes (fond + côtés)
        │                                                                   │
        └────────── VOLET AVANT + VOLET ARRIÈRE (rabattables 90°) ──────────┘
```

- **Caisson** = 12 arêtes 2020 assemblées par **équerres 3 voies** aux 8 sommets.
- **Cadre bas** (Z 0–20) + **cadre haut** (Z 221–241) : 2 rectangles identiques, rails au même niveau.
- **Montants** : 200 mm, entre les cadres bas et haut.
- **Assise** : HPL 10 mm, glisse dans **2 cornières U collées** sur le dessus des 2 rails profondeur hauts. **Elle coulisse AU-DESSUS des rails largeur** (elle les franchit — correction du bug v8→v9).
- **Panneaux fixes** : fond + 2 côtés (Alupanel 3) insérés en rainure.
- **Volets avant/arrière** : Alupanel 3, 2 charnières 4 cm sur l'arête basse, loquet en haut.

---

## 3. Dimensions

### Modules (extérieur)

| Module | Extérieur (L × P × H) | Utile intérieur (L × P × H) |
|--------|----------------------|-----------------------------|
| **A** | 340 × 550 × 257 mm | **300 × 510 × 202 mm** |
| **B / C** | 285 × 550 × 257 mm | **245 × 510 × 202 mm** |

### Arêtes du caisson (2020)

| Élément | Longueur | Qté / caisson |
|---------|----------|---------------|
| Rail profondeur (haut/bas, passant) | 550 mm | 4 |
| Rail largeur (haut/bas, buté) | 300 (A) / 245 (B/C) | 4 |
| Montant vertical | **200 mm** (257 − 20 − 20 − 1,1 − 16) | 4 |

### Assise — HPL compact 10 mm

| Module | Panneau |
|--------|---------|
| A | **340 × 550 mm** |
| B / C | **285 × 550 mm** |

### Volets (Alupanel 3 mm)

| Module | Volet avant/arrière |
|--------|---------------------|
| A | **300 × 202 mm** ×2 |
| B / C | **245 × 202 mm** ×4 |

---

## 4. Liste de coupes profilés — TOTAUX (2020)

| Pièce | Longueur | Qté | Total |
|-------|----------|-----|-------|
| Rail profondeur (haut + bas) | 550 mm | 12 | 6 600 mm |
| Rail largeur A (haut + bas) | 300 mm | 4 | 1 200 mm |
| Rail largeur B/C (haut + bas) | 245 mm | 8 | 1 960 mm |
| Montant vertical | 200 mm | 12 | 2 400 mm |
| **TOTAL** | | **36 pièces** | **12 160 mm ≈ 12,16 m** |

> Coupe droite à la scie à métaux, aucun onglet. Barres standard de 2 m : **7 barres** (14 m, ~13 % de chute).

---

## 5. Panneaux

| Panneau | Qté | Dimensions (mm) | Matière |
|---------|-----|-----------------|---------|
| Fond caisson A | 1 | 300 × 510 | Alupanel 3 |
| Fond caisson B/C | 2 | 245 × 510 | Alupanel 3 |
| Côté caisson | 6 | 510 × 202 | Alupanel 3 |
| Volet A | 2 | 300 × 202 | Alupanel 3 |
| Volet B/C | 4 | 245 × 202 | Alupanel 3 |
| **Assise A** | 1 | 340 × 550 | **HPL compact 10** |
| **Assise B/C** | 2 | 285 × 550 | **HPL compact 10** |

> Cotes panneaux = cotes **intérieures** (bords engagés en rainure). Assise = cote **extérieure**.

---

## 6. Quincaillerie (BOM)

| # | Élément | Qté | Spécification |
|---|---------|-----|---------------|
| 1 | Équerres 3 voies (JiGiU) | 24 | 8 coins × 3 caissons, M5 |
| 2 | Cornière U alu | 6 × 550 mm | jour 11, branches 2,5 |
| 3 | VHB 3M 4941 (1,1 mm) | 1 rouleau | continu 3,3 m |
| 4 | Promoteur AP115 | 1 flacon | primaire alu |
| 5 | T-nuts M5 | ~48 | rainure 6 mm |
| 6 | Vis M5 | ~60 | équerres + vis latérales secours |
| 7 | Glisseurs UHMW / nylon | 12 bandes | anti-grippage |
| 8 | Charnière 4 cm | 12 | 2 par volet |
| 9 | Loquet à bascule | 6 | 1 par volet |
| 10 | Chevilles Ø8 + loquets | 4 + 2 | solidarisation caissons |

**Total estimatif : ~200-340 €** — complet dans `meuble-banquette-v10-bom.md`.

---

## 7. Montage (résumé)

Voir `meuble-banquette-v10-procedure.md` (5 phases). Points clés :
1. **Couper** 36 profilés (550 / 300 / 245 / 200).
2. **Assembler** les 2 cadres (bas + haut) + 4 montants → équerres 3 voies, équerrage avant serrage.
3. **Insérer** fond + côtés en rainure.
4. **Coller** les 2 cornières (IPA → AP115 → VHB continu → pression ≥15 psi → **72 h avant charge**) + vis de secours latérales.
5. **Glisser** l'assise + glisseurs UHMW. Sortie 300 mm double sens.
6. **Volets** : 2 charnières 4 cm + loquet.
7. **Solidariser** A + B + C.

---

## 8. Caractéristiques à connaître

- **Coulisse double sens** : 300 mm vers l'allée OU l'extérieur, au-dessus des rails largeur.
- **Charge** : assise fermée → 80 kg portés par le cadre ; assise sortie → cornières portent ~20 kg.
- **Fixation sans vis** : VHB 4941 + AP115, aucune tête dans le jour ; 2-3 vis latérales de secours (anti-pelage).
- **Dilatation** : HPL ~0,6-1 mm sur 550 mm → jeu intégré dans le jour (11 mm pour planche 10 mm).
- **Humidité** : alu + Alupanel + HPL = insensible (condensation van).

---

## 9. Points résolus / en attente

1. **Coulisse bloquée par les rails largeur (v8→v9)** → cornières montées AU-DESSUS du cadre. ✅
2. **Tête de vis dans le jour** → VHB + AP115 (aucune vis). ✅
3. **Épaisseur du VHB dans la pile** → montant ramené à 200 mm. ✅
4. **Équerres** → 3 voies insérées en rainure (pas d'ajout extérieur, largeur intérieure 300/245). ✅
5. **Couleur Alupanel** → au choix de JC, ne bloque pas la commande. ✅
6. **Proto** → caisson A seul d'abord (valider pose VHB + coulisse + hauteur de joue anti-bascule).

---

*Design v10 figé le 2026-12-04 — cornières U collées VHB, montant 200 mm, assise HPL compact 10 mm, équerres 3 voies. Succède au v9 (goulotte U vissée), archivé.*
