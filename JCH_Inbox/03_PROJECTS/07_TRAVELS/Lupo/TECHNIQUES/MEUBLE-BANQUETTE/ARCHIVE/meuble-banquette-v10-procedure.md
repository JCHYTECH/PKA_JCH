# Procédure de construction — Meuble banquette v10 (aluminium 2020 · cornières U + VHB)

> Construction par phases. Outillage : scie à métaux, clé Allen, cutter, tournevis, équerre, mètre, lime, rouleau J (ou serre-joint), alcool isopropylique (IPA), chiffon.
> Références : `meuble-banquette-v10-brief-CAD.md` (design) · `meuble-banquette-v10-bom.md` (coupes/BOM) · `meuble-banquette-v10-plan-decoupe.svg` (panneaux) · `meuble-banquette-v10-modele-3d.step` (3D) · vues PNG.

---

## Phase 0 — Préparation (coupes + commandes)

1. **Profilés 2020** : couper les **36 profilés** (scie à métaux, trait droit, aucun onglet) :
   - rails profondeur **550 mm** (passants) — 12 pièces
   - rails largeur **300 mm** (A) / **245 mm** (B/C) (butés) — 4 + 8 pièces
   - montants **200 mm** — 12 pièces
2. **Panneaux** (faire découper chez plaqueplastique.be) :
   - Alupanel 3 mm : fonds (300×510 / 245×510), côtés (510×202), volets (300×202 / 245×202).
   - HPL compact 10 mm gris soie : 3 assises (340×550 / 285×550), angles avant R5–R10.
3. **Cornières U** (jour 11, branches 2,5) : 6 longueurs de **550 mm** (2 par caisson).
4. **Quincaillerie** : 24 équerres 3 voies (2 kits JiGiU), VHB 3M 4941 (1,1 mm), promoteur AP115, T-nuts M5, vis M5, glisseurs UHMW, 12 charnières 4 cm, 6 loquets, chevilles Ø8.

> **Règle de coupe (boucle fermée)** : `340 = 300 + 2×20` · `285 = 245 + 2×20` · `257,1 = 20 + 200 + 20 + 1,1 + 16` · `550 = 510 + 2×20`.

---

## Phase 1 — Ossature (3 cages carrées)

1. **Cadre bas** : 2 rails profondeur (550) + 2 rails largeur (300/245), reliés par **4 équerres 3 voies**. Rails largeur butés contre les rails profondeur.
2. **Cadre haut** : identique (4 rails + 4 équerres 3 voies). **Les 4 rails au même niveau** (Z 221–241).
3. **Montants** : 4 × 200 mm, entre les cadres bas et haut, sur les équerres 3 voies.
4. **Équerrage** : diagonales égales avant serrage à fond.
5. Répéter pour les 2 autres caissons.

> ⚠️ Ne pas trop serrer avant l'équerrage : les équerres se rattrapent dans la rainure 6 mm.

---

## Phase 2 — Panneaux (fond + côtés)

1. **Fond** : Alupanel (300×510 / 245×510) dans les rainures des 4 rails bas.
2. **Côtés** : Alupanel (510×202) dans les rainures des rails haut/bas + montants.
3. **Fixation** : tenus par la rainure ; si jeu, 1–2 vis ponctuelles dans les montants.

---

## Phase 3 — Cornières U + assise (coulisse) — **pose VHB**

1. **Nettoyer** : dessus des 2 rails profondeur hauts + dessous de la branche basse de chaque cornière → **IPA/eau 50:50**, essuyer sec.
2. **Promoteur** : appliquer **AP115** sur les 2 surfaces, laisser sécher (~1 min).
3. **Coller** : VHB **4941** en **continu** sur la branche basse de la cornière (550 mm). Retirer le liner, **aligner avant contact** (pas de repositionnement).
4. **Presser** : **≥15 psi** au rouleau J (ou main ferme) sur toute la longueur.
5. **Vis de secours** (anti-pelage, optionnel mais recommandé) : 2–3 vis M5 **latérales** dans la rainure de côté, tête hors du jour.
6. **Polymériser** : **72 h avant toute charge** (ou accélérer 66 °C / 1 h). **Ne pas s'asseoir avant.**
7. **Assise** : glisser le HPL 10 dans les jours des 2 cornières. Coller les **glisseurs UHMW** sur les bords de l'assise (anti-grippage).
8. **Contrôle** : sortie 300 mm avant ET arrière, à plat, sans gripper. **L'assise coulisse AU-DESSUS des rails largeur** (elle les franchit, ne les percute pas).

---

## Phase 4 — Volets (faces avant/arrière)

1. **Charnières 4 cm** : 2 par volet, sur l'arête basse (réparties aux extrémités).
2. **Loquet à bascule** en haut, contre le rail haut (Z 221–241).
3. **Contrôle** : volet rabattu à plat (90°), sans accrocher.

---

## Phase 5 — Finitions et contrôles

1. **Assise** : 80 kg sur assise fermée → stable (portée 300/245 mm, HPL 10 mm validé).
2. **Coulisse** : assise sortie 300 mm → la cornière porte l'assise seule (~20 kg), pas de coincement ni de bascule.
3. **Volets** : ouverture/fermeture, loquets francs.
4. **Solidarisation** : A + B + C par chevilles Ø8 + loquets.
5. **Conduite** : volets fermés + loquets, assise rentrée.

---

*Procédure v10 — 2026-12-04. Prototype : caisson A seul d'abord (valider la pose VHB + la coulisse avant les 3).*
