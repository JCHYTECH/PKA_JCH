# Analyse transcript — « How to Edit WILDLIFE Photography like DAVID YARROW »

**Nature** : tutoriel YouTube (color grading), EN, 17:46 — auteur « Tone Fuentes ENG », moteur Whisper local (small). **Thèse** : répliquer le style noir & blanc très contrasté de David Yarrow (et William Fortescue) dans Lightroom, via un preset dédié.

**Confirmé** : 0 établi · 3 affirmés par l'auteur · 0 non prouvé.

---

## 1. Comprendre

L'auteur n'est pas photographe animalier (il le dit lui-même — il utilise une photo de son chien). Son objectif est purement de répliquer le **color grading** du style Yarrow/Fortescue, pas la photo. Il construit 2 presets : (1) « contrasté » noir & blanc, (2) « sépia ».

### Points clés

- **Recette du contraste « Yarrow »** : réduire les hautes lumières (garde le détail du ciel), remonter légèrement les ombres (info dans les tons moyens), puis **pousser les extrêmes** — blancs vers +, noirs vers −. Le contraste vient des extrêmes, pas du milieu.
- **À laisser à zéro** : exposition, contraste, balance des blancs (l'auteur les exclut du preset, ce sont des correctifs « terrain »).
- **Tone curve en 2ᵉ couche** : blancs input 235 → output 255 ; noirs input ~+14/15 → output 0.
- **Onglet Présence** : clarté (clarity) ~+65, texture ~+40 — le « punch » dans le pelage.
- **Mise en garde** : en ISO élevé, la clarté amplifie le bruit → dénoiser ensuite, ou ne pas trop pousser.
- **Variante sépia** : teinte brunâtre via courbes RVB (jaune sur la courbe bleue + un soupçon de rouge).
- Presets vendus dans le pack « Edit Act V3 » + déclinés en LUTs.

## 2. Confirmer

Tout est ⚠️ **affirmé par l'auteur** — sa propre méthode, subjective. Le diagnostic du « style Yarrow » est son interprétation visuelle, non corroborée par Yarrow lui-même. Aucun claim factuel vérifiable, donc pas de fact-check web nécessaire.

## 3. Conseiller

- **Routing** : `03_PROJECTS/06_PHOTO_NATURE/99_REFERENCES/david-yarrow-preset_2026-11-27/`.
- **Impact** : 🟡 06_PHOTO_NATURE — inspiration de preset N&B animalier pour le style WildLens (ligne éditoriale « dramatique »).
- **Actions** :
  - P1 — tester la recette (highlights −50, shadows +15, whites +, blacks −15, curve 235/255, clarity +65, texture +40) sur une photo de JC et comparer au rendu WildLens.
  - P2 — éventuellement dériver un preset WildLens « N&B contrasté » (Miel/Lynx).
