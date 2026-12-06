# 08 — Effet Droste

> **Catégorie** : hybride · **Niveau** : avancé
> **Logiciels** : Photoshop, Affinity Photo ou GIMP (calques + transformations récursives) ; variante capture in situ avec deux miroirs, un miroir sans fin ou un écran en feedback vidéo

---

## Principe
Mise en abyme visuelle : une image contient une **version plus petite d'elle-même**, elle-même contenant une version plus petite, et ainsi de suite. Le nom vient des boîtes de cacao Droste, dont l'illustration se répétait à l'infini ; le principe rejoint les gravures récursives d'Escher. En pratique, la boucle se construit dans un **miroir, un cadre ou un écran** qui sert de réceptacle à l'image.

## Rendu / esthétique
- Spirale hypnotique : l'œil est entraîné vers un point de fuite intérieur qui semble ne jamais s'arrêter.
- Rendu conceptuel, ludique, parfois surréaliste — proche du trompe-l'œil.
- L'intérêt esthétique repose entièrement sur la **qualité de la jonction** : si le raccord entre la copie réduite et le cadre d'accueil est visible, l'illusion s'effondre.
- Peut être parfaitement géométrique (spirale régulière) ou légèrement décalée pour un rendu plus organique.

## Sujets adaptés
- Images contenant un **cadre naturel ou artificiel** à l'intérieur du champ : miroir, fenêtre, encadrement de porte, écran, objectif, affiche, tableaux dans un musée.
- Compositions **centrées et symétriques**, qui supportent une réduction homothétique propre.
- Décors **graphiques et simples** (architecture, intérieurs, paysages à strates) : la répétition doit rester lisible à petite échelle.
- À éviter sur des images saturées de détails fins ou de visages : la réduction successive les rend illisibles et casse la magie.

## Procédure
1. Choisir — ou fabriquer — une image avec une **zone réceptacle** nette (cadre, miroir, écran, fenêtre) dans laquelle la miniature viendra se loger.
2. Préparer l'image de base, puis **dupliquer le calque** : la copie servira de « niveau suivant » de la boucle.
3. Sur la copie, appliquer une **homothétie** (échelle réduite) + éventuellement une **rotation**, jusqu'à ce qu'elle s'inscrive exactement dans la zone réceptacle. Mémoriser les valeurs de transformation.
4. Transformer le calque réduit en **groupe**, puis dupliquer ce groupe et lui réappliquer **la même transformation** (`Ctrl/Cmd + Maj + T` — « Transformer à nouveau » — répété autant de fois que nécessaire).
5. Empiler ainsi **4 à 8 itérations** (au-delà, les niveaux deviennent trop petits pour être lus à l'écran).
6. **Raccorder** : ajouter un masque de fusion sur chaque niveau et adoucir la jonction (pinceau noir à bord doux, ou dégradé) pour que la miniature se fonde dans le cadre d'accueil.
7. Homogénéiser la lumière : les niveaux successifs s'assombrissent ou se contrastent différemment ; corriger niveau par niveau (courbes, exposition) pour que la spirale reste cohérente.
8. Aplatir, puis exporter.
9. Variante *capture in situ* : deux **miroirs face à face** (ou miroir sans fin) photographiés en incluant le reflet dans le champ ; ou **écran en feedback** — une caméra filme l'écran qui affiche son propre flux, et l'on photographie cette boucle. Trépied, cadrage centré et lumière rasante pour éviter les reflets parasites.

## Récap des réglages clés
| Paramètre | Valeur |
|---|---|
| Zone réceptacle | Cadre, miroir, écran ou fenêtre clairement délimité |
| Échelle de réduction | Point de départ ≈ 50–80 % selon la taille de la zone |
| Rotation par itération | 0° pour une abîme droite ; légère (quelques degrés) pour une spirale |
| Nombre d'itérations | 4 à 8 |
| Méthode | Groupe dupliqué + « Transformer à nouveau » |
| Jonction | Masque de fusion + pinceau noir à bord doux |
| Variante capture | Deux miroirs face à face ou écran en feedback, trépied, cadrage centré |

## Application photo animalière (PKA)
- **L'habitat dans l'habitat** : photographier un animal dans son milieu, puis intégrer cette même image dans un cadre photo posé au sol ou tenu dans le décor — la forêt contient la forêt, l'étang contient l'étang. Visuel conceptuel idéal pour une couverture ou un visuel d'annonce WildLens.
- **Approche par le regard** : cadrer serré sur la pupille d'un grand mammifère ou d'un oiseau et y inscrire le paysage alentour, réduit puis répété — la mise en abyme devient une métaphore du point de vue animal.
- **Miroir d'eau** : un plan d'eau bordé de végétation, recadré de manière à ce que le reflet contienne lui-même une version réduite de la scène, pour un visuel de chapitre « reflets et milieux humides ».

## Source
- Liste d'effets relevée par Gemini — 2026-12-01.
