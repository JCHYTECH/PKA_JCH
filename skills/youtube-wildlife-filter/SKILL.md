---
name: youtube-wildlife-filter
description: Filtre YouTube hebdomadaire sur « editing wildlife photography » — deux étages (mécanique puis sémantique) pour extraire les vidéos utiles à la création de presets et aux astuces d'édition, puis rapport poussé par mail à JC. Déclencher sur "filtre youtube", "youtube wildlife", "veille youtube photo", "filtre editing wildlife photography". — Ne pas utiliser pour un reel Instagram ; préférer instagram-reel-ocr.
---

# /youtube-wildlife-filter — Veille YouTube editing wildlife

> Projets : **ARTEON / WildLens** + **PHOTO_AI_JURY** (presets Argus).
> Cadence : **hebdomadaire** (automation). Exercice seed : chaîne `@MarkDumbleton`.

## Objectif

Extraire de YouTube, chaque semaine, les vidéos « editing wildlife photography »
réellement utiles pour : (1) **créer des presets** (courbes, color grading, HSL,
calibration, masques, détail/netteté), (2) **astuces d'édition** (workflow RAW,
DxO/Lightroom, masquage sujet, dénuitage). Livrable : rapport poussé par mail.

## Chaînes suivies (centrées édition, validées par scan RSS)

Source de vérité : `_local/youtube-wildlife-state.json` (champ `channels`).
Règle de validation : une chaîne n'entre que si son scan RSS montre une densité
d'édition > 60 % (pas de matos/news dominant).

1. **Mark Dumbleton** `UCBy7D-Clp4eH-bF07E4c47A` — presets/workflow (PRIMAIRE)
2. **Brian Matiash** `UCYXmZKr7z2Ns6OfCNXeFSSA` — presets/astuces Lightroom (généraliste éditing, pas wildlife)
3. **Christian Möhrle (The Phlog Photography)** `UCeos-Ju_sSs7Wb7FR-2VcQA` — presets/color grading Lightroom (paysage, technique transposable)

> Retirées le 2026-11-27 (scan RSS : ~70-80 % matos/news, densité édition trop
> faible) : Jan Wegener, Steve Perry, Simon d'Entremont, Duade Paton.
> Le filtre reste piloté par **mots-clés** en source principale.

## Mots-clés (étage 1)

- `editing wildlife photography` (principal)
- `wildlife photography Lightroom tutorial`
- `bird photography editing`
- `wildlife photo color grading`
- `Lightroom preset wildlife`
- `wildlife photography post processing`
- `Lightroom masking wildlife`
- `wildlife photo denoise`

## Pipeline — 2 étages

### Étage 1 — Filtre mécanique (yt-dlp, déterministe)

```bash
# Recherche large par mots-clés (30 derniers résultats)
yt-dlp --flat-playlist --playlist-items 1-30 \
  --print "%(id)s|%(title)s|%(duration)s|%(channel)s" \
  "ytsearch30:editing wildlife photography"

# Chaînes suivies (ajouter au fil de l'eau). RSS = dates fiables.
CHID=$(yt-dlp --flat-playlist --print "%(channel_id)s" --playlist-items 1 "URL_CHAINE")
curl -s "https://www.youtube.com/feeds/videos.xml?channel_id=$CHID"
```

Règles de tri mécanique :
- **Fenêtre** : vidéos des 7 derniers jours (dédupliquées via `_local/youtube-wildlife-state.json`).
- **Durée** : 60 s – 90 min (éliminer Shorts et lives bruts).
- **Pertinence titre** : contient editing / Lightroom / preset / RAW / color / mask / denoise / wildlife / bird.

### Étage 2 — Filtre sémantique (LLM, deepseek-flash)

Pour chaque candidat retenu, scorer sur 2 axes :
- **A — Presets** : enseigne une technique transposable en preset Argus (courbe de
  tonalité, HSL, calibration, masque luminance/couleur, split toning, grain, vignette).
- **B — Astuces** : workflow / raccourci / technique hors-preset (masquage, dénuitage,
  cropping, netteté, DxO PureRAW, Luminar).

Classer top 5-10. Pour le top 3, si utile : `bin/pka-transcript "<URL>"` pour extraire
la technique précise (réglages exacts à tester).

### Rapport poussé par mail

1. Écrire `TEAM_Inbox/YYYY-MM-DD_dobby_filtre-youtube-wildlife.md` :
   - Tableau des vidéos retenues : titre / chaîne / durée / date / score A·B / pourquoi utile.
   - Pour chaque top : **action concrète** (ex. « tester la courbe S inversée + HSL vert
     désaturé → nouveau preset Argus »).
2. Envoyer à JC :
   ```bash
   python3 scripts/dobby_notify_email.py \
     --subject "📸 Veille YouTube wildlife — <date>" \
     --body "$(cat TEAM_Inbox/YYYY-MM-DD_dobby_filtre-youtube-wildlife.md)" \
     --to jc.havaux@gmail.com
   ```
3. Mettre à jour `_local/youtube-wildlife-state.json` (IDs vus + date dernier run).

## État & dédup

`_local/youtube-wildlife-state.json` :
```json
{ "last_run": "YYYY-MM-DD", "seen_ids": ["...", "..."], "channels": ["@MarkDumbleton"] }
```

## Règles absolues

- Toujours commencer par « JC, » dans le rapport.
- Jamais réinventer un outil : `bin/pka-transcript`, `scripts/dobby_notify_email.py` existent.
- Web : `web_search` (Tavily) en premier pour vérifier un produit/outil cité ; Bing en dernier recours.
- Routage rapport → `TEAM_Inbox/`, pas `00_INBOX/` (livrable, pas entrant).
