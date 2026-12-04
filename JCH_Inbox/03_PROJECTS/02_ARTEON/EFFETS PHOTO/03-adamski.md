# 03 — Effet Adamski

> **Catégorie** : editing + prise de vue · **Niveau** : intermédiaire
> **Logiciels** : Photoshop (ou équivalent : Affinity Photo, GIMP) — outil de flou directionnel et masque de fusion
> **Deux variantes** : (1) **in-camera** — ICM + exposition longue fusionnées, l'origine du nom (Josh Adamski) ; (2) **post-prod** — flou directionnel appliqué en retouche. Cette fiche décrit la post-prod ; la variante in-camera est détaillée plus bas.

---

## Principe
Effet de retouche consistant à conserver le sujet principal parfaitement net tout en appliquant un flou directionnel — horizontal ou vertical — sur l'ensemble de l'arrière-plan. Le nom renvoie à une esthétique de portrait épurée popularisée en retouche numérique, où le mouvement suggéré de l'arrière-plan isole le sujet.

## Variante in-camera (ICM + fusion) — l'origine du nom

La version « de terrain » de l'effet, popularisée par le photographe *fine art* **Josh Adamski** (l'effet porte son nom ; le CEO de Markins en revendique parfois la paternité). Le flou n'est pas créé en retouche mais **à la prise de vue**, par mouvement volontaire de l'appareil (*Intentional Camera Movement*, ICM) pendant une pose longue, puis fusionné avec une image nette du sujet.

**Principe** : deux prises de la même composition, fusionnées ensuite.
1. Un shot **rapide** → sujet net, gelé (le « yurt », le personnage, l'arbre…).
2. Même cadre, un shot **ICM** : pose longue pendant laquelle on déplace l'appareil → l'arrière-plan devient une traînée abstraite.
3. **Fusion** des deux → sujet net sur fond flou/abstrait. « Le fond devient une matière, le sujet reste lisible. »

**Recette terrain relevée (Arty Lee, Mongolie — 2026)** :
| Paramètre | Shot ICM | Shot propre |
|---|---|---|
| ISO | 100 | 100 |
| Ouverture | F11 | F11 |
| Filtre | ND 6 stops | aucun |
| Vitesse | ~3-4 s (mouvement continu) | ~30 s (ou 1/50 s pour un paysage figé) |
| Mise au point | sujet | horizon / sujet |

**Usage** : idéal par vent fort ou lumière ingrate — le mouvement transforme le handicap en matière. Convient au paysage, à l'architecture isolée, aux silhouettes. Même garde-fou que la post-prod : réserver à l'illustration / l'ambiance, pas au documentaire.

## Rendu / esthétique
- Arrière-plan strié, étiré dans une seule direction, comme un filé de mouvement contrôlé.
- Séparation nette entre la netteté absolue du sujet et l'abstraction de l'arrière-plan.
- Ambiance minimaliste : les détails parasites disparaissent au profit des masses et des couleurs.
- Aspect « studio » ou « affiche », avec une forte lisibilité du sujet central.
- Directions opposées (horizontal / vertical) donnent des lectures différentes : horizontal = vitesse et travelling, vertical = verticalité et graphisme.

## Sujets adaptés
- Portraits et sujets isolés sur fond simple ou peu encombré.
- Objets, produits, natures mortes sur fond dégagé.
- Architecture et silhouettes découpées sur ciel ou mur uni.
- Sujets où la texture de l'arrière-plan est secondaire (le fond devient une matière, pas une information).
- À éviter : scènes où l'arrière-plan porte du sens (contexte documentaire, foule, paysage narratif).

## Procédure
1. Dupliquer le calque de l'image de base (garder l'original intact pour revenir en arrière).
2. Détourer le sujet principal sur le calque du dessus (sélection, masque de fusion) pour l'isoler proprement, bords légèrement adoucis.
3. Sur le calque d'arrière-plan, appliquer un flou directionnel (*Flou directionnel* / *Motion Blur*) avec un angle correspondant à la direction choisie (0° ou 90°, ou l'angle réel de la scène).
4. Régler la distance du flou par tâtonnement : assez pour épurer, pas assez pour créer des traînées artificielles ; vérifier en zoom 100 %.
5. Fusionner visuellement le sujet et le fond : vérifier que la transition des bords reste crédible (le contour du sujet ne doit pas être « collé »).
6. Optionnel : ajouter un très léger flou directionnel sur le sujet lui-même, uniquement sur les zones périphériques, pour éviter l'effet de découpe au cutter.
7. Finaliser : contraste, colorimétrie, vignettage léger pour recentrer le regard ; exporter en conservant une version avec calques.

## Récap des réglages clés
| Paramètre | Valeur |
|---|---|
| Direction du flou | horizontale (0°) ou verticale (90°), alignée sur la logique de la scène |
| Distance / intensité du flou | à doser visuellement, de léger à marqué selon la taille du tirage |
| Type de flou | flou directionnel (*Motion Blur*) — pas de flou gaussien |
| Mode de fusion | Normal sur le calque de flou ; possibilité d'atténuer via opacité du calque |
| Sélection du sujet | masque de fusion, contour adouci de 1 à 2 px selon la résolution |
| Netteté du sujet | maximale, aucun flou résiduel sur les zones importantes (yeux, visage, logo) |

## Application photo animalière (PKA)
- Isoler un animal net sur un fond de végétation homogène (roseaux, herbes, forêt) et le flouter horizontalement pour suggérer la fuite ou le passage rapide, sans avoir à réussir un vrai filé en boîtier.
- Sur un sujet fixe mais sur fond encombré (branches, broussaille), le flou vertical transforme le fouillis en texture verticale et recentre l'attention sur l'animal — utile pour la ligne éditoriale WildLens qui privilégie des images lisibles.
- Créer une série cohérente pour un reportage : même direction de flou sur toutes les images d'un même portfolio, pour un fil graphique identifiable.
- Attention éditoriale : réserver l'effet à l'illustration / l'ambiance, et le signaler en légende si le rendu n'est pas celui de la prise de vue — la crédibilité documentaire animalière se joue sur la transparence.

## Source
- Liste d'effets relevée par Gemini — 2026-12-01.
- Variante in-camera : transcript Arty Lee Photography « This Technique Saved My Photography in Mongolia » (08:56) — analyse Dobby 2026-12-04, `TEAM_Inbox/2026-12-04_dobby_analyse-transcript-arteylee-adamski.md`.
