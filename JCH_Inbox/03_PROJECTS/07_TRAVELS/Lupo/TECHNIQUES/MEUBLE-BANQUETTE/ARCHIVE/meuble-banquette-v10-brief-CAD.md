# MEUBLE BANQUETTE LUPO — v10 — BRIEF CAD

> **Statut : DESIGN FINAL v10** ✅ — succède au v9 (goulotte U), **archivé le 2026-12-04**.
> Dobby 🦉 — 2026-12-04 · cornières U (jour 11) + VHB 4941/AP115, montant 200 mm, assise HPL compact 10 mm.
> Fichier destiné à être injecté dans un outil CAD (code-CAD ou text-to-CAD).
> Fournisseur panneaux : **plaqueplastique.be** (HPL compact + Alupanel, découpe au demi-mm).

---

## 0. Résumé exécutif

3 caissons juxtaposés en ossature **profilé aluminium 2020 (20×20 mm, rainure T-slot 6 mm)**.
Assise = 3 planches **HPL compact 10 mm** coulissantes sur **cornières U** collées au **VHB**.
Panneaux de fermeture = **Alupanel 3 mm**. Charge assise **80 kg**. Coulisse **double sens 300 mm**.

---

## 1. Dimensions globales

| Paramètre | Valeur |
|-----------|--------|
| Largeur totale (3 caissons) | **910 mm** |
| Profondeur | **550 mm** |
| Hauteur hors tout visée | **257 mm** (dispo mesurée : 260 mm → marge 3 mm) |
| Charge assise | 80 kg ponctuel |
| Coulisse | 300 mm double sens (avant / arrière) |

### Caissons (extérieur)

| Caisson | Largeur | Profondeur | Hauteur |
|---------|---------|------------|---------|
| A | **340 mm** | 550 mm | 257 mm |
| B | **285 mm** | 550 mm | 257 mm |
| C | **285 mm** | 550 mm | 257 mm |

*Contrôle : 340 + 285 + 285 = 910 mm ✓*

---

## 2. Ossature — profilé 2020 (20×20, rainure 6 mm)

Par caisson :

| Pièce | Longueur | Qté | Total / caisson |
|-------|----------|-----|-----------------|
| Rail profondeur (haut + bas) | **550 mm** | 4 | 2 200 mm |
| Rail largeur A (haut + bas) | **300 mm** | 4 | 1 200 mm |
| Rail largeur B/C (haut + bas) | **245 mm** | 4 | 980 mm |
| Montant vertical | **200 mm** | 4 | 800 mm |

- Rail largeur = largeur caisson − 2×20 mm (buté entre les rails profondeur).
- Montant = hauteur − rail bas (20) − rail haut (20) − VHB (1,1) − cornière (16) = 257 − 57,1 ≈ **200 mm**.
- Fixation montants : **équerres L 5 mm d'épaisseur** (1 cm au total par caisson).

### Pile de hauteur (bas → haut)

```
rail bas 20 mm → montant 200 mm → rail haut 20 mm → VHB 1,1 mm → cornière U 16 mm (planche 10 mm affleurante dedans)
= 257,1 mm
```

---

## 3. Cornières U (rails de coulisse)

| Paramètre | Valeur |
|-----------|--------|
| Profil | U aluminium |
| **Jour (ouverture intérieure)** | **11 mm** ✅ (retenu — planche 10 mm + 1 mm de jeu) |
| Épaisseur branches | **2,5 mm** ×2 |
| Hauteur totale | **16 mm** |
| Longueur | 550 mm (×2 par caisson) |
| Position | **SUR le dessus** des 2 rails profondeur hauts (planche coulisse AU-DESSUS du cadre) |
| Fixation | **VHB 3M 4941 (1,1 mm) continu + promoteur AP115** (aucune vis → aucune tête dans le jour) |

> ⚠️ Leçon v8→v9 : monter le guidage AU-DESSUS du cadre, sinon les rails largeur avant/arrière bloquent la coulisse.

### Coupe de la cornière (vue de face)

```
rail profondeur 2020 (20 mm)
┌─────────────────────────────┐
│  VHB (sous la branche basse)│
│  ┌── branche haute (2,5) ──┐│
│  │      jour 11-12 mm      ││  ← chant de la planche (10 mm) glisse ici
│  └── branche basse (2,5) ──┘│
└─────────────────────────────┘
```

---

## 4. Assise — HPL compact 10 mm (gris soie)

| Planche | Dimensions |
|---------|------------|
| A | **340 × 550 mm** |
| B | **285 × 550 mm** |
| C | **285 × 550 mm** |

- Portée entre cornières : **330 mm** (A) / **275 mm** (B/C) → 10 mm validé (flèche ≤ 1,3 mm sous 80 kg).
- Angles arrondis R5-R10.

---

## 5. Panneaux de fermeture — Alupanel 3 mm (gris RAL 7016 ou 9006)

| Panneau | Qté | Dimensions (mm) | Note |
|---------|-----|-----------------|------|
| Fond caisson A | 1 | 300 × 510 | inséré rainure 6 mm |
| Fond caisson B/C | 2 | 245 × 510 | inséré rainure 6 mm |
| Flanc (côté) | 6 | 510 × 202 | inséré rainure 6 mm |
| Volet A | 2 | 300 × 202 | charnière piano arête basse |
| Volet B/C | 4 | 245 × 202 | charnière piano arête basse |

> ⚠️ Dimensions intérieures à confirmer au proto (largeur intérieure = 300/245 mm si rails 2020 latéraux de 20 mm ; = 330/275 mm si seules les équerres 5 mm font obstacle).

---

## 6. Fixation (récapitulatif)

1. **Cornières → rails profondeur** : VHB 3M **4941** (1,1 mm) continu sur 550 mm + **promoteur AP115** sur les surfaces. Marge ×47 sur les 80 kg (collage 110 cm² / cornière). + 2-3 vis latérales de secours (anti-pelage, tête hors du jour).
2. **Montants → rails** : équerres L alu 5 mm, vissées (T-nut M5 dans la rainure 6 mm).
3. **Volets** : charnière piano arête basse + loquet à bascule en haut.
4. **Solidarisation des 3 caissons** : chevilles Ø8 + loquets.

---

## 7. Matériaux & fournisseur

| Matériau | Usage | Fournisseur |
|----------|-------|-------------|
| HPL compact 10 mm, gris soie | Assise (3 planches) | plaqueplastique.be |
| Alupanel 3 mm, gris RAL | Fond + flancs + volets | plaqueplastique.be |
| Profilé 2020 (20×20) + T-nuts M5 | Ossature | quincaillerie alu |
| Cornière U alu (jour 11, branche 2,5) | Rails coulisse | fournisseur profilé |
| VHB 3M 4941 (1,1 mm) + AP115 | Fixation cornières | quincaillerie |
| Équerres L alu 5 mm + vis M5 | Fixation montants | quincaillerie |

---

## 8. Points à valider au prototype

1. **Hauteur de joue de la cornière** pour l'anti-bascule (jour décidé : 11 mm).
2. **Largeur intérieure exacte** (300/245 vs 330/275) → cotes fond/flancs/volets.
3. **Anti-bascule en sortie 300 mm** (jeu 0,5-1 mm + glisseurs UHMW/nylon).
4. **Dilatation HPL** : ~0,6-1 mm sur 550 mm (−10 °C à +50 °C) → jeu intégré dans le jour.
5. **Hauteur réelle de la cornière** (affleurement de la planche à 257 mm, ±2 mm).

---

## 9. Notes CAD

- Référentiel : **intérieur** du caisson (cotes utiles), sauf assise (cote extérieure).
- Rainure 6 mm sur les 4 faces du profilé 2020.
- La planche (10 mm) ne doit pas être vissée ni clampée → coulisse libre (dilatation).
- Toutes les cotes sont en **mm**.
