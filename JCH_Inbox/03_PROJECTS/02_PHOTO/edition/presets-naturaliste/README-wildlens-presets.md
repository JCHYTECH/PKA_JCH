# Presets WildLens — issus des transcripts photo (2026-11-29)

Presets XMP générés par Dobby à partir de 3 transcripts d'édition animalière
(routés dans `02_PHOTO/capture/99_REFERENCES/`). Format identique à la série
« Naturaliste » (`crs:Version 15.5`, `ProcessVersion 11.0`, `PresetType Normal`).

## Presets livrés (ce dossier)

| Fichier | dc:title | Type | Source |
|---|---|---|---|
| `NB Yarrow Contraste.xmp` | WildLens - N&B Yarrow Contraste | global | David Yarrow (Tone Fuentes) |
| `NB Yarrow Sepia.xmp` | WildLens - N&B Yarrow Sépia | global | David Yarrow (Tone Fuentes) |
| `Vignette radiale-M.xmp` + `Vignette radiale-masks.yaml` | Vignette radiale-M — Style Mark Dumbleton | **à masques (`-M`)** | Mark Dumbleton |

## Convention presets — masques & suffixe `-M` (canonique : `TEAM/argus.md`)

- Preset **global seul** → `Nom.xmp` (réglages globaux uniquement).
- Preset **à masques** → `Nom-M.xmp` (suffixe `-M` dans le nom de fichier **ET** le `<dc:title>`), accompagné d'un sidecar structuré `Nom-masks.yaml` (schéma : `type` / `inverted` / `intersect` / `placement` / `settings`).
- Raison : un XMP global ne porte pas les masques — d'où le sidecar.

### « Dramatic Wildlife » — déjà traité (ne pas dupliquer)

Le style « Dramatic Wildlife » (Mark Dumbleton) est **déjà couvert** par un preset `-M` complet dans le workflow Argus :

- `JCH_Inbox/03_PROJECTS/02_PHOTO/capture/tech/presets-argus/Dramatic-Wildlife-M.xmp`
- `…/Dramatic-Wildlife-masks.yaml`
- `…/Dramatic-Wildlife-note.md`

La version globale que Dobby avait posée ici a été retirée (doublon + dénoisage à 40 baked, contraire à la note qui recommande un dénoisage ISO-dépendant hors preset).

## À savoir

- **Whites +25** (Yarrow) : l'auteur ne donne pas de valeur exacte pour les blancs (« tirer vers le positif ») — valeur par défaut ajustable.
- **`LensProfileEnable=0`** : les corrections de profil ne sont pas appliquées (Dumbleton les évite sur la faune). `AutoLateralCA=1` (aberration chromatique cochée).
- **`Clarity +65` / `Texture +40`** (Yarrow) : en ISO élevé, la clarté amplifie le bruit → dénoiser ensuite ou réduire.
- **Vignette radiale-M** : le XMP global n'encode que `VignetteAmount=0` (ne pas utiliser la vignette globale) ; toute la technique est dans le `-masks.yaml`.

## Emplacements possibles

- **A — canonique versionné (choisi par défaut)** : `JCH_Inbox/03_PROJECTS/02_PHOTO/edition/presets-naturaliste/`
- **B — usage direct Lightroom** : `~/Library/Application Support/Adobe/Lightroom/Develop Presets/User Presets/` (les presets apparaissent immédiatement dans le panneau Presets)
