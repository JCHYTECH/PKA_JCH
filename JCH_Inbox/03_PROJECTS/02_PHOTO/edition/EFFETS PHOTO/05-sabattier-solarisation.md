# 05 — Effet Sabattier (Solarisation)

> **Catégorie** : editing · **Niveau** : intermédiaire
> **Logiciels** : Photoshop (ou Affinity Photo, GIMP) — calques, courbes, flou gaussien, modes de fusion

---

## Principe
Procédé qui inverse partiellement les tons de l'image — les zones sombres deviennent claires et inversement — en créant un contour lumineux surréaliste autour des sujets. Popularisé par Man Ray, il est historiquement né d'un voile lumineux (réexposition) appliqué en cours de développement argentique ; il se reproduit numériquement par inversion et jeu de courbes.

## Rendu / esthétique
- Inversion partielle des valeurs : hautes lumières étranges, ombres claires, gris conservés par plaques.
- Liseré lumineux (contour de Sabattier) qui souligne les frontières entre zones claires et sombres — surtout sur les bords du sujet.
- Aspect métallique, charbonneux, avec des transitions non naturelles et des aplats inattendus.
- Esthétique surréaliste / expérimentale, proche du dessin à l'encre ou du tirage d'art.
- Résultat non déterministe : le charme vient de l'irrégularité, pas de la perfection.

## Sujets adaptés
- Silhouettes et sujets fortement contrastés sur fond clair ou sombre (la solarisation vit des contours).
- Portraits d'art, nus, mains, visages expressifs.
- Objets à formes simples et arêtes nettes (verrerie, sculptures, instruments).
- Graphismes, lettrages, architecture graphique.
- À éviter : images déjà peu contrastées, scènes complexes à faible dynamique — l'effet y produit un résultat boueux.

## Procédure
1. Travailler sur une copie, en niveaux de gris de préférence pour la version classique (la couleur est possible mais moins lisible).
2. Dupliquer l'image sur un calque dédié : c'est ce calque qui recevra l'inversion partielle.
3. Inverser le calque (*Image > Réglages > Inverser* ou Ctrl/Cmd + I).
4. Passer le calque inversé en mode de fusion **Superposition** (ou **Lumière tamisée** pour une version plus douce, **Lumière vive** pour une version plus dure) et ajuster l'opacité globalement.
5. Affiner avec une courbe en S marquée (ou courbes séparées RVB) pour réintroduire du contraste et stabiliser les tons moyens.
6. Renforcer le contour de Sabattier : sur une copie fusionnée, appliquer un flou gaussien léger, inverser, puis fusionner en mode **Lumière tamisée** / **Superposition** avec un masque pour ne garder le liseré que sur les zones utiles.
7. Nettoyer au masque de fusion les zones où l'effet casse la lecture (yeux, détails identifiables), puis finaliser : grain léger, contraste local, vignettage.
8. Exporter en conservant un fichier de travail avec calques nommés pour pouvoir rejouer les réglages sur une autre image.

## Récap des réglages clés
| Paramètre | Valeur |
|---|---|
| Mode de fusion du calque inversé | Superposition (ou Lumière tamisée / Lumière vive selon la dureté voulue) |
| Opacité du calque inversé | à doser, typiquement partielle pour garder une lecture de l'image |
| Courbe de contraste | courbe en S marquée, tons moyens ancrés |
| Flou gaussien (contour lumineux) | léger, adapté à la résolution du fichier |
| Mode de fusion du contour | Lumière tamisée ou Superposition, avec masque de fusion |
| Espace de travail | niveaux de gris pour la version classique ; RVB pour la variante colorée |
| Grain final | léger, pour homogénéiser les aplats |

## Application photo animalière (PKA)
- Traiter en solarisation des images de nuit ou en contre-jour (silhouettes d'animaux, oiseaux sur ciel) : le liseré lumineux détache parfaitement la forme de l'animal et transforme une image techniquement pauvre en visuel graphique fort.
- Utiliser l'effet sur les textures animalières (plumage, écailles, pelage) pour une série « matières » en noir et blanc, très adaptée à un portfolio d'auteur ou à un tirage d'exposition.
- Réserver la solarisation aux images d'illustration et d'ambiance, pas aux images naturalistes à visée documentaire : le rendu n'est pas fidèle et doit être assumé comme une création — le préciser en légende.
- Astuce de série : appliquer exactement les mêmes réglages (calques enregistrés) à plusieurs images pour obtenir un triptyque cohérent, plutôt que de retoucher à l'œil image par image.

## Source
- Liste d'effets relevée par Gemini — 2026-12-01.
