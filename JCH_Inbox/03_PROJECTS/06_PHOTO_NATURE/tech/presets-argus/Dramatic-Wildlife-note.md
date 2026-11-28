JC,

# Dramatic Wildlife — mode d'emploi (style Mark Dumbleton)

Ce dossier contient deux fichiers complémentaires :

- **`Dramatic-Wildlife.xmp`** → preset Lightroom Classic, réglages **globaux** uniquement.
- **`Dramatic-Wildlife-note.md`** → ce document, qui décrit les **masques locaux** à poser à la main (un XMP global ne peut pas les encoder) et l'adaptation du dénuitage.

Source : recette extraite de la vidéo de Mark Dumbleton *« Copy This Editing Style for Dramatic Wildlife Photos »* (13:03). L'idée directrice de tout le style : **sujet sombre, fond clair, séparation franche sujet / fond**. C'est cette lecture qu'on cherche à retrouver, pas une « recette magique » universelle.

---

## 1. Installation du preset

**Lightroom Classic**

1. `Développement` → panneau `Préréglages` → clic sur le `+` → `Importer les préréglages…`
2. Sélectionner `Dramatic-Wildlife.xmp`.
3. Il apparaît dans le groupe `Utilisateur`.

Ou copie manuelle du fichier dans :
`~/Library/Application Support/Adobe/CameraRaw/Settings/`

**Ce que le preset ne contient volontairement PAS :**

- le **dénuitage** → dépend de l'ISO, voir §4. Un preset global qui applique 40 de lissage sur une image à ISO 400 la détruit ;
- la **vignette globale** → la vignette du style est faite avec des dégradés locaux, voir §3a ;
- la **courbe de tons** → laissée intacte pour ne pas écraser une courbe déjà en place ;
- la **correction de profil d'objectif** → forcée sur `0`, fidèle à la recette (« PAS de correction de profil »).

---

## 2. Ce que fait le preset (global)

| Réglage | Valeur | Intention |
|---|---|---|
| Température | 5400 K | base neutre-légèrement chaude |
| Teinte | +4 | tinte magenta léger (fidèle à l'étape 7) |
| Exposition | +0.50 | ouverture d'un demi-diaph |
| Contraste | +12 | assise du rendu |
| Hautes lumières | −25 | tenir le fond clair sans le brûler |
| Ombres | +15 | « noirs adoucis » de la recette |
| Blancs | +25 | le fond clair doit rester éclatant |
| Noirs | −8 | point noir contenu, sans boucher |
| Clarté | +10 | valeur globale **volontairement basse** |
| Vibrance | +15 | saturation préservée sur les tons chair |
| Netteté | 75 / rayon 1.0 / détail 15 / masque 30 | netteté de sortie |
| Ombres color grading | teinte 220, sat 20 | ombres +Bleu |
| HSL Bleu | sat −20, lum −15 | ciel tenu en arrière |

### Points d'attention

- **Clarté** : la recette est catégorique — la clarté sert à **séparer le sujet**, pas à texturer toute l'image. Les +10 du preset sont un plancher. En pratique, remets `Clarté = 0` dans le panneau global et applique la clarté **dans le masque sujet** (§3c). Deux fois +10 (global + masque) sur un plumage fin donne vite un aspect craquelé.
- **Aberration chromatique** : le preset pose `AutoLateralCA = 1`, mais la case **`Supprimer l'aberration chromatique`** (panneau `Corrections de l'objectif` → onglet `Couleur`) doit être **vérifiée à la main** au premier passage. C'est un réglage par appareil qui ne se transporte pas toujours proprement par XMP. À contrôler systématiquement, c'est quasi gratuit en temps et ça sauve un contre-jour sur feuillage.
- **Correction de profil** : laissée à `0`. C'est un choix de la recette, pas un oubli. Si ton boîtier a des déformations optiques visibles (GA sur un 400 mm, par exemple), tu peux la réactiver ponctuellement — mais elle adoucit souvent les angles et va contre le rendu « sec » recherché ici.
- **Teinte +4** : c'est la « tinte magenta léger en final » de l'étape 7. Si le fichier est déjà propre côté balance des blancs, +4 peut virer le neutre gris vers le mauve. Dans ce cas, remets `Teinte = 0` sur le global et garde le magenta dans le pinceau visage (§3b), là où il est plus utile.

---

## 3. Les trois masques LOCAUX (à poser à la main)

Rappel : les valeurs ci-dessous sont des **points de départ**. La recette a été calibrée sur une scène à contre-jour avec sujet sombre ; sur un sujet en lumière directe, réduis les écarts.

Tous les masques se créent via `Masquage` → bouton `+` (ou touche `M` / `Maj+M`).

### (a) Fond assombri — masque radial inversé + dégradés

Objectif de la recette : **le fond reste plus clair que le sujet, mais il est fermé sur les bords**. On veut du clair au centre, du sombre qui enlace.

1. `+` → **Masque radial** (`R`). Place l'ovale **sur le sujet**, pas sur le fond.
2. Dans le panneau du masque : `Inverser le masque` (`Inverser la sélection`). Tu travailles maintenant sur **tout sauf le sujet**.
3. `Exposition` ≈ **−0.30 à −0.60** selon la vélocité du fond. Descends jusqu'à ce que le sujet se détache vraiment, puis remonte d'un cran — on cherche la séparation, pas le noir.
4. Optionnel mais recommandé : `Hautes lumières` −10 à −20 dans le même masque pour contenir un ciel déjà clair.
5. **Soustraire un dégradé linéaire en bas** : clic sur le masque (…) → `Soustraire` → `Dégradé linéaire`, puis tire-le depuis le bas de l'image vers le haut. Cela **empêche** l'assombrissement radial de s'appliquer en bas, là où la recette veut au contraire une chute de lumière franche.
6. **Ajouter un dégradé linéaire bas** : nouveau masque → `Dégradé linéaire` depuis le bas de l'image vers le haut, `Exposition` ≈ **−0.20 à −0.40**. C'est lui qui « ferme la vignette ». Le résultat donne un bas d'image dense et un centre dégagé.

> Alternative plus rapide : `+` → `Sélection du sujet` (Lightroom détecte l'animal), puis `…` → `Inverser le masque`. Plus précis sur un loup dans les herbes, plus hasardeux sur un oiseau devant un ciel uni. À essayer en premier, à abandonner sans état d'âme.

### (b) Visage — sélection sujet ∩ radial nez–yeux, puis pinceau yeux

C'est le masque qui crée le point d'accroche du regard. **Subtil** : l'erreur classique est de le rendre visible.

1. `+` → **Sélection du sujet**. Base du masque.
2. Sur le masque : `…` → **`Intersecter avec…`** → `Masque radial`. Pose l'ovale **centré sur la zone nez–yeux**, pas sur toute la tête. L'intersection garde le sujet ET l'ovale : seule la tête reste.
3. `Exposition` ≈ **+0.20 à +0.40**. `Ombres` +5 si le contour de l'œil est encore bouché.
4. **Pinceau yeux** : nouveau masque → `Pinceau` (`K`). Taille petite, contour doux. Passe **un seul coup** sur chaque œil — **symétriquement, les deux yeux**, toujours. Un œil plus clair que l'autre se voit immédiatement.
   - `Exposition` ≈ **+0.15 à +0.30**
   - `Blancs` ≈ **+10 à +20** (c'est le blanc de l'œil qui accroche, plus que l'exposition)
   - Optionnel : `Netteté` +10 à +20 sur le pinceau pour l'iris.
5. Si le sujet est un animal à pelage/plumage clair, divise ces valeurs par deux. Le masque doit se **sentir** sans se **voir**.

### (c) Séparation chaud / froid + clarté sujet

Le cœur du « dramatic » : sujet chaud, fond froid et désaturé. C'est du contraste chromatique, pas du contraste de luminance.

**Masque sujet (chaud) :**

1. `+` → `Sélection du sujet`.
2. `Température` ≈ **+10 à +20** (sujet réchauffé).
3. `Clarté` ≈ **+10 à +20** — **c'est ici que la clarté doit vivre**, pas dans le panneau global (cf. §2). Sur un pelage, +15 est déjà beaucoup.
4. `Texture` +5 à +10 si le poil est fin.
5. `Saturation` +5 léger si le sujet est terne.

**Masque fond (froid + désaturé) :**

1. Dupliquer le masque sujet (`…` → `Dupliquer`) puis **`Inverser le masque`**. On garde ainsi une frontière identique entre les deux masques — pas de liseré.
2. `Température` ≈ **−10 à −20** (fond refroidi).
3. `Saturation` ≈ **−15 à −30** (fond désaturé).
4. `Clarté` **négative** (−10 à −20) sur ce masque : c'est ce qui fait « flotter » le sujet devant un fond doux.

> Le color grading ombres +Bleu (teinte 220 / sat 20) est déjà dans le preset global. Si tu veux pousser l'effet, ajoute-le plutôt dans le masque fond via `Effets de couleur` — tu garderas les ombres du sujet neutres.

**Ciel** : le preset pose déjà `Bleu sat −20 / lum −15`. Si le ciel reste trop présent, un masque `Ciel` dédié avec `Exposition −0.20` et `Saturation −10` supplémentaire est plus propre qu'un réglage global qui pénaliserait aussi les bleus du sujet.

---

## 4. Dénuitage — à adapter selon l'ISO (hors preset)

Le preset **n'inclut pas** `LuminanceSmoothing`, et c'est délibéré : la recette utilise ~40 sur une image à **ISO 4000**. Appliquer ça à une image à ISO 400 efface le détail fin, exactement ce que la netteté cherche à préserver.

Point de départ, panneau `Détail` :

| ISO | Lissage luminance | Détail luminance | Réduction bruit couleur |
|---|---|---|---|
| ≤ 800 | 0 – 10 | 50 | 25 |
| 1600 | 20 – 25 | 50 | 25 |
| 3200 | 30 – 40 | 40 – 50 | 30 |
| 6400 | 45 – 55 | 30 – 40 | 35 |
| 12800+ | 60 – 70 | 20 – 30 | 40 |

**Méthode de réglage** : monte le lissage jusqu'à ce que le bruit de chrominance/luminance disparaisse **dans les zones floues du fond uniquement**, puis vérifie le plumage/poil à 100 %. Si le détail s'effondre avant que le bruit ne parte, c'est que la netteté est trop agressive — baisse `SharpenDetail` avant de pousser le lissage.

**Ordre de travail recommandé** (le dénuitage conditionne tout le reste) :

1. profil neutre, aucune correction de profil ;
2. dénuitage selon l'ISO (§4) ;
3. preset `Dramatic-Wildlife.xmp` ;
4. masques locaux (a) → (b) → (c) ;
5. contrôle final à 100 % : teinte magenta et netteté.

---

## 5. Réglages de départ du boîtier (pour que le preset fonctionne)

Le style repose sur un **sujet sous-exposé par rapport au fond**. Si tu exposes « à droite » au déclenchement, tu perdras l'écart de luminance que les masques exploitent. Vise une exposition où le fond est proche de la sur-exposition sans l'atteindre, et accepte un sujet nettement plus sombre à la prise de vue — c'est l'exposition que la recette cherche à récupérer, pas à créer.

---

## 6. Résumé express

1. Dénuitage selon ISO → **manuel**
2. Preset global `Dramatic-Wildlife.xmp` → **import**
3. Radial sur sujet + inversé → −expo, + dégradés bas → **local (a)**
4. Sujet ∩ radial nez–yeux → +expo, pinceau 2 yeux → **local (b)**
5. Sujet chaud / fond froid + clarté sujet → **local (c)**
6. Contrôle 100 % : magenta, netteté, liserés de masque

*Argus 🦅 — preset bâti sur la recette de Mark Dumbleton ; valeurs à affiner selon tes fichiers, la recette d'origine est calibrée sur un contre-jour à ISO 4000.*
