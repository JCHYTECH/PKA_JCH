# 07 — Effet Harris Shutter

> **Catégorie** : hybride · **Niveau** : avancé
> **Logiciels** : trépied + boîtier (mode exposition multiple) ou appareil/smartphone avec filtres rouge, vert et bleu ; assemblage dans Photoshop, Affinity Photo ou GIMP (panneau Couches) ; variante applicative dédiée (app « Harris Shutter »)

---

## Principe
Technique imaginée par Robert S. Harris (Kodak) : réaliser **trois expositions successives de la même scène à travers trois filtres — rouge, vert, bleu**, puis recombiner les trois canaux. Les éléments **immobiles** retrouvent leurs vraies couleurs (chaque canal provient de la bonne exposition), tandis que tout ce qui **bouge** apparaît en **traînées arc-en-ciel** décalées.

## Rendu / esthétique
- Décor figé et correctement coloré ; sujet en mouvement décomposé en **rémanences colorées** (rouge, vert, bleu, et teintes intermédiaires là où les poses se chevauchent).
- Lecture temporelle : l'image montre **plusieurs instants superposés** dans un même cadre.
- Fort contraste entre un fond stable et des zones de perturbation colorée — spectaculaire, presque psychédélique.
- Résultat **net**, non flou : les traînées sont des fantômes d'exposition successives, pas du flou de bougé.

## Sujets adaptés
- **Scènes mixtes** : un élément fixe (architecture, mobilier urbain, arbre, rocher) + un élément mobile (passants, vélo, voiture, oiseau, eau, feuillage dans le vent).
- Sujets à mouvement **lisible et répétitif** : ailes d'oiseau, animal qui court, vagues, danse, foule.
- Scènes à fond **immobile et structuré** : sans repère fixe, l'effet perd son point d'ancrage et devient illisible.
- À éviter sous lumière instable ou en contre-jour violent : les trois expositions doivent rester homogènes.

## Procédure
1. **Trépied obligatoire** : les trois expositions doivent être rigoureusement identiques en cadrage. Verrouiller la mise au point et l'exposition en manuel.
2. Choisir une paire **fixe / mobile** claire : le décor ne doit pas bouger d'un pixel, le sujet si.
3. Faire la **pose 1** avec le filtre **rouge**, la **pose 2** avec le filtre **vert**, la **pose 3** avec le filtre **bleu**. Conserver la même durée d'exposition pour les trois : c'est le mouvement qui crée le décalage, pas le temps de pose.
4. Si le boîtier propose le **mode exposition multiple**, les trois poses peuvent être enregistrées sur un seul fichier ; sinon conserver trois fichiers RAW distincts, exposés de manière identique.
5. **Assemblage** dans un logiciel à canaux : créer un nouveau document RVB, puis
   - copier la **couche rouge** de la pose filtrée rouge,
   - copier la **couche verte** de la pose filtrée verte,
   - copier la **couche bleue** de la pose filtrée bleue.
   Chaque couche provient donc d'une exposition différente — c'est là que naît l'effet.
6. Recadrer pour éliminer les bords où les trois poses ne se superposent pas parfaitement (rotation résiduelle, dérive du pied).
7. Corriger la dérive colorimétrique du décor (les filtres déséquilibrent les canaux) par une balance des blancs ou une courbe par canal, en visant les zones immobiles.
8. Variante accessible : une **application dédiée** empile automatiquement trois prises filtrées réalisées au smartphone, selon le même principe — utile pour tester l'idée avant de sortir le trépied.

## Récap des réglages clés
| Paramètre | Valeur |
|---|---|
| Stabilité | Trépied indispensable ; mise au point et exposition verrouillées en manuel |
| Nombre d'expositions | 3 (une par filtre) |
| Filtres | Rouge, vert, bleu (R, G, B) |
| Durée d'exposition | Identique sur les trois poses |
| Assemblage | Couche R ← pose rouge, couche V ← pose verte, couche B ← pose bleue |
| Recadrage | Supprimer les bords non superposables |
| Réglage final | Correction de la dérive colorimétrique sur les zones immobiles |

## Application photo animalière (PKA)
- **Oiseau en vol ou au bain** : le perchoir ou la rive restent parfaitement colorés, tandis que les ailes ou les éclaboussures laissent des traînées arc-en-ciel — une lecture du **geste animalier** en une seule image, très forte pour un portfolio WildLens.
- **Animal au galop ou au saut** : sur un affût fixe en sous-bois, le tapis de feuilles ou la souche reste net et juste en couleur, la course devient une signature colorée.
- **Séquence pédagogique** : présenter l'effet comme une « chronophotographie couleur » dans un article ou un carrousel — expliquer le geste animal par la décomposition du mouvement, en cohérence avec la ligne éditoriale documentaire.

## Source
- Liste d'effets relevée par Gemini — 2026-12-01.
