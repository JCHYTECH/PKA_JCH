# 06 — Effet Orton

> **Catégorie** : editing · **Niveau** : débutant
> **Logiciels** : Photoshop, Affinity Photo ou GIMP (calques + flou gaussien) ; variante prise de vue avec un boîtier à double exposition

---

## Principe
L'effet Orton consiste à superposer deux versions d'une même scène : une image **nette** et une image **très floue et surexposée**. Le nom vient du photographe Michael Orton, qui superposait deux diapositives de la même scène dans un même cache — technique aujourd'hui reproduite numériquement en deux calques.

## Rendu / esthétique
- Lueur douce et diffuse qui enveloppe les hautes lumières, aspect féerique et onirique.
- Contraste général abaissé mais **matière préservée** : les contours restent lisibles grâce au calque net.
- Halos lumineux autour des zones claires (ciel, eau, neige, feuillages traversés par la lumière).
- Sensation de brume ou de rêve, sans le « voile gris » plat d'un simple flou.

## Sujets adaptés
- Paysages avec de la lumière traversante : sous-bois, lisière, bord de mer, champs, brume matinale.
- Scènes à fortes zones claires (ciel dégagé, eau, neige) qui vont générer les halos.
- Sujets graphiques simples (arbre isolé, bâtiment, silhouette) qui supportent un environnement fondu.
- À éviter sur les images à hautes fréquences partout (textures très détaillées, architecture dense) : le flou y perd toute lisibilité.

## Procédure
1. Travailler sur une image **déjà réglée** en développement (exposition, balance des blancs, contraste) : l'effet doit s'appliquer en fin de chaîne.
2. Dupliquer le calque de base (`Ctrl/Cmd + J`) → **calque du haut = version floue**.
3. Sur ce calque, appliquer un **flou gaussien** avec un rayon généreux (typiquement de l'ordre de plusieurs dizaines de pixels sur un fichier plein format ; régler **à l'œil**, jusqu'à ce que toute texture fine disparaisse en nappes de couleur).
4. **Surexposer** ce calque flou (`Images > Réglages > Courbes` ou `Niveaux` : remonter les tons moyens et les hautes lumières) jusqu'à obtenir une version claire et laiteuse.
5. Passer le calque flou en mode de fusion **Éclaircir (Lighten)** ou **Écran (Screen)** — Écran est plus puissant, Éclaircir plus respectueux des couleurs.
6. Ajuster l'**opacité** du calque flou pour doser la lueur : commencer autour de 30–50 %, puis affiner. C'est le seul réglage qui compte vraiment.
7. Si le rendu est trop plat, remonter le **contraste ou la clarté du calque net** (ou l'assombrir légèrement) pour récupérer de la profondeur.
8. Variante *prise de vue* : boîtier en **double exposition** — première pose nette et correctement exposée, seconde pose volontairement **hors mise au point et surexposée**, sur pied pour garder le cadrage strictement identique.
9. Aplatir, puis exporter.

## Récap des réglages clés
| Paramètre | Valeur |
|---|---|
| Calques | 2 : net (bas) + flou surexposé (haut) |
| Rayon de flou gaussien | Généreux — ajuster jusqu'à disparition de la texture fine |
| Exposition du calque flou | Surexposée (tons moyens et hautes lumières relevés) |
| Mode de fusion | Écran (Screen) ou Éclaircir (Lighten) |
| Opacité du calque flou | Point de départ ≈ 30–50 %, à affiner à l'œil |
| Contraste final | Légère remontée sur le calque net si rendu trop plat |
| Variante boîtier | Double exposition : pose 1 nette / pose 2 floue et surexposée |

## Application photo animalière (PKA)
- **Sujet net dans une ambiance féerique** : un chevreuil ou un renard à la lisière, avec l'arrière-plan fondu en lueur dorée — le calque net garde le regard et le pelage lisibles, la lueur installe l'atmosphère WildLens.
- **Brume de sous-bois** : sur les scènes de forêt au petit matin, l'effet renforce les faisceaux de lumière et les halos autour des troncs, sans avoir à attendre un vrai brouillard.
- **Oiseaux sur perchoir** : le sujet à contre-jour se détache sur une canopée transformée en nappe lumineuse — utile pour les visuels d'ouverture de chapitre ou les couvertures.

## Source
- Liste d'effets relevée par Gemini — 2026-12-01.
