# WILDNEXUS — Projet ombrelle (observation écologique distribuée)

> Carte canonique de l'ombrelle WildNexus et de ses sous-projets.
> Source de vérité opérationnelle : les `thread-*.md` de chaque sous-projet.
> Réorganisation 2026-12-07 : racine nettoyée, WILDMESH promu en dossier frère, Faune Autour archivé.

## La chaîne de valeur (capture → classification)

```text
[WILDNEXUS_DEVICE] — nœud caméra-piège autonome (ESP32-S3, caméra OV5640 + PIR, micros stéréo, LoRa)
   ├── IMAGES jour/nuit → filtre embarqué animal / non-animal → alerte (LoRa)
   └── AUDIO stéréo → clips WAV + sidecar JSON
           ├──────────────► INSECTNET/      → InsectNet-CNN (orthoptères)
           └──────────────► NEXUS_ACOUSTIC/ → BirdNET / TweetyBERT / AmphibianNet
                                              + LEAFNET (bioélectrique végétal)
```

## Sous-projets

| Dossier | Périmètre | Statut | Thread |
|---|---|---|---|
| [`WILDNEXUS_DEVICE/`](WILDNEXUS_DEVICE/) | Nœud caméra-piège P0 terrain (images OV5640 + PIR, audio stéréo, LoRa) | 🔶 actif — P0 engineering | [`thread-wildnexus.md`](WILDNEXUS_DEVICE/thread-wildnexus.md) |
| [`NEXUS_ACOUSTIC/`](NEXUS_ACOUSTIC/) | Bioacoustique (BirdNET, TweetyBERT, AmphibianNet) + LEAFNET | ⚪ gelé P1 | [`thread-nexus-acoustic.md`](NEXUS_ACOUSTIC/thread-nexus-acoustic.md) |
| [`INSECTNET/`](INSECTNET/) | Classification acoustique orthoptères (InsectNet-CNN) | ⚪ gelé | [`thread-insectnet.md`](INSECTNET/thread-insectnet.md) |
| [`WILDMESH/`](WILDMESH/) | Réseau LoRa mesh (vision P1/P2) | ⚪ gelé | — (brief) |
| [`WILDNEXUS_BAT/`](WILDNEXUS_BAT/) | Détection chauves-souris (01Space ESP32 Bat Detector) | 📎 référence | — |

## Points d'entrée

- [`WILDNEXUS_DEVICE/INDEX.md`](WILDNEXUS_DEVICE/INDEX.md) — carte du device + ordre de lecture.
- [`WILDNEXUS_DEVICE/00_GOVERNANCE/Start.md`](WILDNEXUS_DEVICE/00_GOVERNANCE/Start.md) — protocole de lancement (état réel, budget, reprise).
- [`WILDNEXUS_DEVICE/01_FOUNDATION/WILDNEXUS_P0_SCOPE_LOCK.md`](WILDNEXUS_DEVICE/01_FOUNDATION/WILDNEXUS_P0_SCOPE_LOCK.md) — verrou de périmètre P0.
- [`WILDNEXUS_DEVICE/executive-summary.md`](WILDNEXUS_DEVICE/executive-summary.md) — synthèse externe (sans promesse non mesurée).
- [`WILDNEXUS_DEVICE/03_P0_ENGINEERING/PROTOCOLES/progress.md`](WILDNEXUS_DEVICE/03_P0_ENGINEERING/PROTOCOLES/progress.md) — avancement et preuves.

## Notes imbriquées

- **LEAFNET** (sonification + monitoring bioélectrique végétal) vit dans [`NEXUS_ACOUSTIC/LEAFNET/`](NEXUS_ACOUSTIC/LEAFNET/) — fork de NEXUS_ACOUSTIC, concept P1.
- **WN-BIO** (nœud bioélectrique) = concept historique, note `WILDNEXUS_DEVICE/03_P0_ENGINEERING/01_ARCHITECTURE_SYSTEME/2026-06-22_concept-noeud-bioelectrique.md`.

## Archives et références

- [`archive/`](archive/) — archives communes aux sous-projets.
- Chaque sous-projet porte ses propres `HISTORIQUE/` ou `_archive/`.
- **Faune Autour** (PWA GBIF + fiches naturalistes) a été archivé le 2026-12-07 vers `JCH_Inbox/07_ARCHIVES/faune-autour/`.

## Gardes-fous

- Le périmètre P0 est limité au **nœud caméra autonome** (cf. scope lock v0.5). Bioacoustique fine, mesh, solaire, cloud = hors P0.
- Une archive est une trace datée, jamais une source d'état actuel.
- Un test sur ordinateur hôte ne valide pas le matériel ESP32-S3 ; une architecture acceptée n'est pas une performance mesurée.
