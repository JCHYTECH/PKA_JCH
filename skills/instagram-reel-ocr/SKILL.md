---
name: instagram-reel-ocr
description: Capturer le contenu d'un reel Instagram public (caption + texte incrusté à l'écran) SANS login, via yt-dlp + ffmpeg + tesseract. Déclencher sur "capture ce reel", "récupère le texte de ce reel", "OCR d'un reel", "qu'est-ce qu'il dit dans ce reel", "regarde cette publication instagram", "reel instagram". — Ne pas utiliser pour une vidéo YouTube ou une chaîne à filtrer ; préférer youtube-wildlife-filter.
---

# /instagram-reel-ocr — Capturer un reel Instagram sans login

> Version canonique PKA — 2026-11-28 — Dobby 🦉
> Outil : `scripts/instagram_reel_ocr.py` (yt-dlp + ffmpeg + tesseract). Dépendances M5 déjà installées.

## Quand l'utiliser

JC pointe un reel Instagram (public) et veut savoir **ce qu'il dit** — caption complète + texte incrusté à l'écran (hooks, listes numérotées, overlays). Utile pour la veille concurrentielle WildLens, l'analyse de formats viraux, ou le décorticage de méthodes d'agents.

**Frontière** : ne lit que le contenu **public**. Reels privés / DM / stories = inaccessibles. Caption + texte visuel seulement — pas de transcription audio (pour l'audio, voir `/analyse-transcript` si JC fournit un transcript).

## Ce que ça couvre (et ne couvre pas)

- ✅ Caption complète (c'est souvent là que vit la méthode « 1. STEAL / 2. … / 3. … »).
- ✅ Texte incrusté à l'écran (OCR frame par frame, dédupliqué).
- ✅ Métadonnées : durée, résolution.
- ❌ Vidéo/audio en tant que tel (pas de transcription, pas d'analyse visuelle du contenu image).
- ❌ Comptes privés.

## Exécution

### 1 — Lancer la capture

```bash
[M5] PYTHONDONTWRITEBYTECODE=1 python3 scripts/instagram_reel_ocr.py "<URL_DU_REEL>"
```

Options utiles :
- `--fps 2` : plus de frames/s (reels rapides, texte qui change vite).
- `--scale 1080` : meilleure qualité OCR (plus lent).
- `--keep` : conserver la vidéo + frames dans `tmp/instagram-reels/<shortcode>/`.
- Plusieurs URL en une commande : `python3 scripts/instagram_reel_ocr.py <URL1> <URL2> ...`

Sortie : un rapport `.md` par reel dans `tmp/instagram-reels/<shortcode>.md` (caption + OCR + métadonnées).

### 2 — Lire le rapport

- **Caption** = le script complet du reel (la méthode, les étapes).
- **Texte incrusté** = les overlays visuels (hook de départ, chiffres, CTA).
- Croiser les deux : le hook visuel accroche, la caption détaille.

### 3 — Recherche préalable (quand JC donne juste un handle, pas une URL)

Quand JC donne un nom de compte (`@sebastianhardy_`) sans URL de reel, retrouver les reels d'abord via `web_search` (Tavily) :

```
sebastianhardy_ reel <sujet>
```

Tavily indexe les captions Instagram → renvoie les URLs `/reel/<shortcode>` + extraits. Ensuite boucler sur les URLs avec le script.

### 4 — Rapport à JC

```
## Reel — <shortcode> (@<compte>)
**Durée** : … s   **Résolution** : …
**Caption** : <synthèse du script>
**Hook visuel** : <texte incrusté>
**Livrable** : `tmp/instagram-reels/<shortcode>.md`
```

## Règles absolues

- Toujours commencer par « JC, » ou « JC — ».
- Langue = celle de JC (FR par défaut).
- Contenu public uniquement — ne jamais contourner un compte privé.
- Le rapport part dans `tmp/instagram-reels/` (artefact de session), PAS dans `TEAM_Inbox/`. Si JC veut une synthèse durable, la rédiger soi-même dans `TEAM_Inbox/`.
- Si l'OCR échoue (texte trop petit, fond chargé) : relancer avec `--scale 1080 --fps 2`, ou demander à JC une capture manuelle.
- Web : `web_search` (Tavily) en premier pour retrouver des reels par handle ; `bin/pka-search` pour les loops scriptées.
