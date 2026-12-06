---
name: wildlens-reel
description: Produire et publier un reel Instagram WildLens — rendu (texte 5 blocs), mix musique, upload VPS, publication via instagram_post.py. Déclencher sur « fais un reel », « reel wildlens », « publie le reel », « nouveau reel ».
---

# WildLens — produire et publier un reel Instagram

Pipeline end-to-end : image → reel 9:16 (5 blocs texte) → mix musique → upload VPS → publication Instagram.

## Design (v2, figé 03/12 — retours utilisateurs)

- Texte **gris foncé** `#262421` partout, **y compris le CTA** « S'abonner — lien en bio » (plus d'orange).
- **Halo clair** ivoire derrière le texte (au lieu de l'ombre noire) → lisibilité sur bandeaux sombres.
- **Bandeaux** (fond flouté haut/bas) **assombris ×0,5** (`ImageEnhance.Brightness`) pour ne pas noyer la photo.
- **Hook** placé **juste au-dessus du bord supérieur de la photo** (≈ bord_photo − 55 px).
- Spéc complet : `JCH_Inbox/03_PROJECTS/02_ARTEON/wildlens/instagram/gabarit-reel.md`.

## Étapes

1. **Rendu** : copier/adapter `scripts/wildlens_reel.py` (image, texte, timings, `OUT`) → rend `*-silent.mp4`.
2. **Mix** : ffmpeg (musique `~/Music/.../hifisoundtechnician703/`, segment + fades) → `reels/wl-reel_AAAAMMJJ_<slug>_fr_vN.mp4`. Pour une simple correction couleur, récupérer l'audio de la version précédente (`-map 0:v -map 1:a -c copy`).
3. **Upload VPS** : `scp` → `deploy@2.25.8.208:/tmp/` puis `sudo mv` → `/var/www/wildlens-reels/` (dossier root, sudo sans mot de passe).
4. **Publier** : `scripts/instagram_post.py reel --video-url https://wildlens.arteon.be/reels/<fichier> --caption-file <caption.txt> --confirm`.
5. **Vérifier** : `scripts/instagram_post.py media --limit 5` (permalink + insights).

## Accès

- VPS : `deploy@2.25.8.208` (sudo sans mot de passe) · reels dans `/var/www/wildlens-reels/` · nginx sert `/reels/`.
- Instagram : token Keychain compte `wildlens` (`IG_GRAPH_TOKEN` / `IG_USER_ID`).
- ⚠️ **Suppression d'un media publié impossible via l'API** (erreur #10) → suppression manuelle dans l'app Instagram.

## Règles

- FR = langue de publication ; EN produite en parallèle (gelée jusqu'à traction).
- Validation JC avant toute publication (jamais de `--confirm` sans accord).
- Ne jamais écraser une version publiée ; le fichier publié porte le suffixe `_MASTER`.
