# 01 — Effet Pep Ventosa (à partir d'une seule photo)

> **Catégorie** : Editing — fusion de calques · **Niveau** : intermédiaire
> **Logiciels** : Lightroom + Photoshop (ou Affinity, DxO PhotoLab, OnOne — tout logiciel à calques + ajustements de perspective)
> **Durée approx.** : 15–20 min une fois le geste acquis

---

## Principe

L'effet **Pep Ventosa** (du photographe Pep Ventosa, série « In the Round ») donne un rendu **impressionniste** : une atmosphère vaporeuse où les contours se dissolvent et les couleurs se fondent, comme une peinture.

À l'origine, il faut **20 à 30 prises du même sujet** en se décalant légèrement à chaque fois (on tourne autour du sujet). Cette technique le reproduit **à partir d'une seule photo**, en simulant ces micro-décalages de point de vue par des ajustements de perspective — donc applicable à n'importe quelle photo existante de la photothèque.

---

## Rendu / esthétique

- Contours flous, matière fondue, halos de couleurs.
- Un **point focal net** reste possible (on garde le sujet au centre), pendant que la périphérie (feuillage, textures) se décompose en voile impressionniste.
- Plus les décalages sont petits, plus les détails fins se chevauchent → rendu plus « peinture » et moins « flou de bougé ».

---

## Sujets adaptés

- **Idéal** : sujet avec un **point focal central** (tronc d'arbre, arbre isolé, bâtiment, sujet au centre du cadre).
- Les Transform travaillent depuis le **centre** de l'image → garder le sujet au centre pour qu'il reste stable.
- **Ne pas se limiter** : tester sur tout (la vidéo insiste : on ne sait jamais ce qui marche avant d'essayer).

---

## Procédure

### 1. Choisir et préparer l'image de base
- Prendre un raw, le traiter normalement dans Lightroom pour obtenir l'image de base.
- Le point focal (ex. tronc) doit être **au centre** du cadre.

### 2. Créer ~10 copies virtuelles décalées
1. Clic droit sur l'image → **Create Virtual Copy** (copie virtuelle = zéro stockage, essentiel ici).
2. Sur chaque copie, appliquer **une petite transformation** dans le panneau **Transform** :
   - tilt **vertical** (comme si on relevait l'appareil),
   - tilt **horizontal** (gauche/droite),
   - légère **rotation**.
3. **Changer une seule valeur à la fois, très légèrement**, pour que les détails fins se chevauchent au moment de la fusion.
4. Répéter jusqu'à ~10 versions toutes légèrement différentes.
   - Astuce : on peut créer les copies directement depuis le module Développement (clic droit → Create Virtual Copy), sans revenir en Bibliothèque.

### 3. Assembler en calques
- Sélectionner toutes les copies dans la grille Lightroom → clic droit → **Edit In → Open as Layers in Photoshop** (ou équivalent Affinity).
- On obtient un seul fichier, chaque image sur un **calque séparé**, l'original en bas.

### 4. Fusionner par opacité
1. Désactiver tous les calques sauf l'original (en bas). Astuce : **Alt/Option + clic** sur l'œil du calque du bas.
2. Réactiver chaque calque **de bas en haut**, en réduisant son **opacité** pour laisser transparaître l'original :
   - premier calque : **50–60 %** d'opacité,
   - puis **opacité de plus en plus basse** en remontant la pile (les calques du haut s'accumulent et masqueraient ceux du bas).
3. C'est cette superposition qui crée le voile impressionniste.

### 5. Variantes
- **Blend mode** : passer certains calques en **Screen** (éclaircit) pour une atmosphère plus lumineuse.
- **Masques** : ajouter un masque sur un calque, puis **pinceau noir à bord doux** pour masquer des zones (ex. réduire l'effet sur le tronc tout en le gardant à pleine force sur le feuillage).

### 6. Finaliser
- Aplatir en un calque consolidé : **Shift + Cmd + Option + E** (Mac) / **Shift + Ctrl + Alt + E** (Win).
- Bonus : passer le résultat dans **Nik Collection → Analog Efex** (presets analogiques) pour enrichir la matière.

---

## Récap des réglages clés

| Étape | Réglage |
|---|---|
| Décalage | 1 seule valeur Transform à la fois, très léger |
| Nombre de versions | ~10 |
| Opacité 1er calque | 50–60 % |
| Opacité en remontant | décroissante (plus on monte, plus bas) |
| Blend mode optionnel | Screen (éclaircir) |
| Aplatir | Shift+Cmd+Opt+E / Shift+Ctrl+Alt+E |

---

## Application photo animalière (PKA)

- **Sujet centré net + environnement fondu** : un animal au centre (cerf, renard, oiseau sur branche) avec l'habitat qui se dissout en voile → rendu « apparition », très adapté à la ligne éditoriale WildLens.
- **Halos de couleur** sur un plumage ou un pelage : le feuillage d'automne se fond en nappe colorée derrière le sujet.
- Effet de **profondeur rêveuse** pour des visuels d'illustration (cartes, couvertures d'édition) sans perdre la lecture du sujet.

---

## Source

- Vidéo : Robin Whalley (Lenscraft Photography) — « The Pep Ventosa Effect (Using Just One Photo) », 08:20 — https://www.youtube.com/watch?v=iSdt8Jjv_UY
- Transcript : `_sources/2026-11-26_transcript-the-pep-ventosa-effect-using-just-one-photo.md`
- Noms corrigés depuis la transcription Whisper : Pep Ventosa (et non « Pet Ventosa »), DxO PhotoLab (et non « PhotoLamb »), Nik Collection / Analog Efex (et non « Nick lecture / analog effects »).
