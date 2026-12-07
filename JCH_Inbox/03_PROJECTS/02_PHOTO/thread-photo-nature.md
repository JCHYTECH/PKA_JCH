# Thread — PHOTO_NATURE

> Living document — mis à jour automatiquement par Dobby 🦉 en fin de session.
> **Dernière mise à jour** : 2026-12-05 — transcript dénoisage Simon d'Entremont analysé (sponsorisé DxO PureRaw 6) ; décision : pas d'achat, attente V7
> **Statut** : 🟢 actif

---

## Vue d'ensemble

Photographie naturaliste terrain — boîtiers Canon R7 + 90D, optiques RF 200-800mm, Tamron 150-600mm, Laowa 25mm macro. Inventaire canonique : `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/photo-materiel.md`. Workflow : DxO/Lightroom → keyworder auto (62 catégories) → presets Argus → ARTEON/WildLens.

---

## État actuel

| Axe | Statut | Détail |
|-----|--------|--------|
| Global | 🟢 | Actif, workflow fluide |
| Keyworder | 🟢 | 62 catégories, gemma4 local (M5), IPTC+XMP. Correctif `headline` du 22/10 confirmé dans `scripts/photo_keyworder.py` ; aucun nouveau run mesuré dans cette revue. |
| Presets | 🟢 | 11 presets Argus + 3 transcripts d'édition routés (Yarrow N&B, Dumbleton dramatique + vignette) vers `99_REFERENCES/` ; convention `-M` (masques) confirmée |
| Cross-réfs | 🟢 | Liens ARTEON + PHOTO_AI_JURY créés (02/07) |

---

## Décisions clés

| Date | Décision | Contexte |
|------|----------|----------|
| 2026-12-05 | Pas d'achat DxO PureRaw 6 — attente V7 | transcript Simon d'Entremont sponsorisé DxO ; redondance PhotoLab/DeepPRIME + Topaz déjà au workflow |
| 2026-07-02 | INDEX mis à jour avec cross-réfs ARTEON/PHOTO_AI_JURY | Unification pipeline photo |
| 2026-06-19 | Photo keyworder 100% autonome | Gemma4 local, zéro API Google |

---

## TTD — Pending

- [ ] **P2 · — · (Dobby)** Maintien — keyworder et presets ; valider le prochain traitement réel après le correctif `headline`
- [ ] **P2 · — · (JC + Dobby)** À la sortie de PureRaw V7, re-peser bénéfice/redondance (benchmark DeepPRIME vs Topaz sur un RAW haute ISO au préalable)

## TTD — Done
- [x] 2026-07-03 · Thread file créé

---

## Historique sessions

| Date | Résumé session | Livrable |
|------|---------------|----------|
| 2026-12-05 | Transcript dénoisage Simon d'Entremont analysé (sponsorisé DxO PureRaw 6) ; technique denoise-first retenue ; décision pas d'achat → attente V7 | `TEAM_Inbox/2026-12-05_dobby_analyse-transcript-simon-dentremont-denoising.md` |
| 2026-11-30 | 3 transcripts d'édition animalière analysés (livrables TEAM_Inbox) + routés vers `99_REFERENCES/` ; doublon Dramatic-Wildlife identifié (existe déjà en `-M` dans presets-argus) | `TEAM_Inbox/2026-11-29_dobby_analyse-transcript-*.md`, `02_PHOTO/capture/99_REFERENCES/` |
| 2026-11-05 | Cohérence documentaire, sans nouveau traitement d'images | `thread-photo-nature.md`, `executive-summary.md` |
| 2026-10-22 | Initialisation systématique de `headline` et `description` confirmée dans le code | `scripts/photo_keyworder.py` |
| 2026-07-02 | INDEX mis à jour, cross-réfs | — |
| 2026-06-19 | Photo keyworder déployé (gemma4 M5) | — |

---

## Liens

- INDEX : `03_PROJECTS/02_PHOTO/capture/INDEX.md`
- Presets : `03_PROJECTS/02_PHOTO/capture/tech/presets-argus/`
- Analyses : `PHOTO/analyses/`
- Keyworder : `scripts/photo_keyworder.py`

---

*Fichier maintenu par Dobby 🦉 via le skill `pka-thread-file`.*