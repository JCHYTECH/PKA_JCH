# Veille YouTube — Editing Wildlife Photography

**Rapport hebdo (exercice seed)** — 2026-11-27
**Projets :** ARTEON / WildLens + PHOTO_AI_JURY (presets Argus)
**Chaîne seed :** Mark Dumbleton (`UCBy7D-Clp4eH-bF07E4c47A`)

---

## Résumé

- Chaîne Mark Dumbleton : **40 vidéos scannées**, cadence ~1/semaine, **100 % pertinentes** édition wildlife.
- Recherche large `"editing wildlife photography"` : 15 vidéos remontées, toutes pertinentes.
- **2 vidéos transcrites en profondeur** (Whisper local) → 2 recettes de presets concrètes pour Argus.
- Pipeline validé de bout en bout : filtre mécanique (yt-dlp + RSS) → filtre sémantique → rapport.

---

## Filtre 1 — Mécanique (yt-dlp)

- Recherche : `ytsearch:editing wildlife photography` → 15 résultats (titres, durées, chaînes).
- Chaîne suivie : RSS `youtube.com/feeds/videos.xml?channel_id=…` → dates fiables (publié 1×/semaine).
- Fenêtre exercice : dernier mois (1er run, pas de fenêtre stricte). À partir de la semaine prochaine : fenêtre 7 j + dédup via `_local/youtube-wildlife-state.json`.

---

## Filtre 2 — Scoring sémantique (A = presets, B = astuces)

Top 10 retenus (score A/B sur 3) :

1. **Copy This Editing Style for Dramatic Wildlife Photos** (13:03) — A3·B2 — workflow complet start-to-finish
2. **Stop Using the Vignette Tool in Lightroom (What I Do Instead)** (05:28) — A3·B1 — vignette par masques
3. **Why I Use DxO PureRAW 6 on Every Photo I Edit** (11:37, 17/11) — A1·B3 — workflow dénuitage
4. **Lightroom Denoise vs DxO PureRAW 6 for Wildlife** (04:38) — A1·B3 — comparatif dénuitage
5. **I Found a Way to Get More Detail From My RAW Files** (07:44) — A2·B2 — détail RAW
6. **Lightroom Changed Subject Masking (What You Need to Know)** (08:07) — A2·B2 — masquage sujet
7. **The ONE Detail Mistake That Ruins Wildlife Photos** (11:42) — A2·B2 — erreur détail
8. **7 Editing Habits of Top 1% Wildlife Photographers** (12:51) — A1·B3 — habitudes
9. **A Surprising Editing Technique I Just Stumbled On** (08:18) — A2·B2 — technique inattendue
10. **The Photo Editing Lesson I Wish I'd Learned Sooner** (14:59) — A2·B2 — leçon d'édition

> Vidéo promotionnelle écartée : « I'm Only Making This Offer for 7 Days » (offre cours, pas de contenu d'édition).

---

## Deep-dive — 2 vidéos transcrites

### 1. « Copy This Editing Style for Dramatic Wildlife Photos » (13:03)

Workflow 7 étapes, tous réglages précis. **→ Recette preset Argus « Dramatic Wildlife » :**

- **Dénuitage** : ~40 si ISO élevé (exemple ISO 4000), correction aberration chromatique, pas de correction de profil.
- **Expo / WB** : +0,5 stop ; noirs adoucis ; blancs +25 ; sujet sombre vs fond clair = la cible.
- **Fond** : masque radial placé sur le sujet puis **inversé** → -expo ; soustraire un gradient linéaire en bas ; gradient linéaire bas pour fermer la vignette.
- **Visage** : sélection sujet ∩ radial centré nez–yeux → +expo ; pinceau yeux +expo +blancs (subtil, symétrique sur les 2 yeux).
- **Couleur (séparation chaud/froid)** : sujet **réchauffé**, fond (masque inversé) **refroidi + désaturé** ; ombres **+bleu** via color grading ; ciel -saturation -luminance (bleu plus sombre/subduit).
- **Séparation sujet** : +clarté sur le sujet seul (subtil — jamais global, sinon « crunchy »).
- **Netteté** : quantité **75**, rayon **1**, détail **15**, masque **30** (maintenir Alt) ; tinte magenta léger en final.

### 2. « Stop Using the Vignette Tool in Lightroom » (05:28)

Argument : l'outil vignette est **centré** et limité (amount/midpoint/highlights seulement). **→ Recette preset « Vignette radiale » :**

- Remplacer par un **masque radial placé sur le sujet**, puis **inversé** → contrôle position, taille, couleur, luminosité.
- Possibilité de combiner : -contraste, légère désaturation, assombrissement des bords, sujet gardé chaud.
- Vignette custom via **plusieurs gradients linéaires** (haut, bas, gauche, droite) + feather doux + -expo négatif léger pour lumière atmosphérique latérale.
- Règle : **subtil** (si le viewer la voit, c'est trop fort) + respecter la **direction de la lumière**.

---

## Actions proposées

- **P0** — Transformer la recette « Dramatic Wildlife » en preset Argus XMP : j'ai les valeurs exactes (voir deep-dive). Je peux mandater Argus pour coder le preset via `05_PHOTO_AI_JURY/mcp_apply_lr.py`.
- **P1** — Transcrire les 3 suivants du top 10 (DxO PureRAW workflow, Subject Masking, Detail Mistake) → alimenter la bibliothèque de presets/astuces.
- **P2** — Ajouter 1-2 chaînes seed complémentaires (à valider par toi) pour élargir le filtre 1 au-delà de Mark Dumbleton.

---

## Pour me donner tes instructions

Réponds à ce mail (ou dis-moi en session) :
1. Garder Mark Dumbleton seul, ou ajouter des chaînes ?
2. Priorité : presets d'abord, ou astuces/workflow d'abord ?
3. Rythme : hebdo OK ? Jour de la semaine préféré ?

*Pipeline : skill `skills/youtube-wildlife-filter` · état `_local/youtube-wildlife-state.json` · transcription `bin/pka-transcript` · envoi `scripts/dobby_notify_email.py`.*
