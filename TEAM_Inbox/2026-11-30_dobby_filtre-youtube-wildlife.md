JC,

Veille YouTube « editing wildlife photography » — run du 30/11/2026 (fenêtre 7 jours, depuis last_run 27/11).

Récolte courte cette semaine : 3 jours d'écart seulement, 4 vidéos nouvelles dans la fenêtre, 2 retenues pour deep-dive. Les deux viennent de **Christian Möhrle (The Phlog Photography)** — Dumbleton n'a publié qu'une vidéo « philosophie » (pas de réglage concret) et Matiash une vidéo mobile hors périmètre.

## Vidéos vues cette semaine

| Titre | Chaîne | Durée | Date | Score A·B | Pourquoi utile |
|---|---|---|---|---|---|
| You can Use LUTs NOW in CAMERA RAW! (LUTs vs Profiles vs Presets) | Christian Möhrle | 7:29 | 28/11 | 9·6 | Hiérarchie Profile / Preset / LUT — structurant pour l'architecture des presets Argus |
| This DEHAZE TRICK Gives your Photos MORE DETAILS | Christian Möhrle | 10:09 | 24/11 | 8·8 | Dehaze masqué + calibration + recette netteté complète |
| The Perfect Wildlife Photo Is A Trap | Mark Dumbleton | 10:56 | 29/11 | 3·5 | Philosophie « ne pas sur-éditer » — pas de réglage, non transcrite |
| Using Lightroom to Edit Photos on the iPhone Duo | Brian Matiash | 21:22 | 23/11 | 1·2 | Édition mobile — hors périmètre presets desktop → écartée |

**Axe A** = utile pour créer des presets Argus (courbes, HSL, calibration, masques, color grading). **Axe B** = astuces/workflow (dénuitage, masquage, cropping, netteté, DxO, Luminar).

## Deep-dive 1 — LUTs vs Profiles vs Presets (A:9 — architecture presets)

Réglages / précisions extraits (Camera Raw) :
- **Nouveau** : menu LUT dans *Color Grading* (sous blending/balance). Jusqu'à 3 LUT empilables et réordonnables, force via curseur *Amount*, utilisables **dans les masques**.
- Hiérarchie à retenir pour Argus :
  - **Profile** = rendu RAW → image (base neutre). Ne touche **pas** les curseurs → contrôle total du contraste ensuite. Profils linéaires = base encore plus neutre.
  - **Preset** = curseurs + masques enregistrés. Visible et retouchable après application.
  - **LUT** = table input RGB → output RGB (fichier `.cube`). Look de finition, réutilisable en 1 clic sur une série, **ne touche pas les curseurs**.
- **Créer une LUT maison** : Photoshop → image en calque d'arrière-plan → calques de réglage (selective color + tone curve) → Fichier → Exporter → *Color Lookup Table* → garder les grid points par défaut + cocher **cube**.

**Action Argus** : exporter le grade de couleur Argus en `.cube` LUT (Photoshop) pour l'appliquer en finition non-destructive au-dessus des presets à curseurs, et garantir la cohérence sur une série entière.

## Deep-dive 2 — Dehaze trick pour récupérer du détail (A:8 B:8)

Réglages précis (Lightroom, scène ciel brûlé / longue pose) :
- **Base** : profil Adobe Standard (contraste ↓) ; Exposition ↓ ; Highlights ↓ à fond ; Whites ↑ ; Blacks ↑ ; Température ↑ ; Texture ↑ ; Clarté ↑ ; Dehaze ↑ (léger, global) ; Vibrance ↓.
- **Masque Ciel** (retrancher un dégradé linéaire pour limiter au haut du ciel) : Dehaze ↑↑ + Clarté ↑, **puis Texture ↓ pour compenser le grain/rugosité** du Dehaze poussé.
- **Calibration** : saturation du **bleu ↓** (finition).
- **Netteté (recette complète)** : Rayon ↓ ; Détail ↑ à fond ; Masquage ↑ (ne nettoie que les zones clés) ; Gain ↑.
- **Nettoyage capteur** : Distraction removal → Poussière → Appliquer (auto), puis Heal pour les restes.

**Action Argus** :
- Intégrer le couple « Dehaze + Clarté ↑ / Texture ↓ » comme **masque de récupération de détail ciel** pour les scènes wildlife à ciel brûlé.
- Adopter la recette netteté « Rayon ↓ / Détail ↑ / Masquage ↑ » dans le bloc Détail des presets animaliers.
- Tester la désaturation du bleu en calibration sur les scènes à dominante eau/ciel.

## Actions concrètes (récap Argus)

1. Exporter le grade Argus en `.cube` LUT (Photoshop) → finition non-destructive au-dessus des presets.
2. Masque Ciel « Dehaze + Clarté ↑ / Texture ↓ » → preset de détail pour ciel brûlé.
3. Recette netteté Rayon ↓ / Détail ↑ / Masquage ↑ dans le bloc Détail.
4. Calibration bleu ↓ sur scènes eau/ciel.

État : `_local/youtube-wildlife-state.json` mis à jour (4 ids ajoutés, last_run → 2026-11-30).
