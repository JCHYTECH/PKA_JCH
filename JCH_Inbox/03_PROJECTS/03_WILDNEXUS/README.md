# WILDNEXUS — Projet ombrelle (caméra-piège + bioacoustique)

> Regroupe les sous-projets issus de la réorganisation du 2026-10-20
> (fusion des anciens `09_InsectNet` et `12_NEXUS_ACOUSTIC` sous `03_WILDNEXUS`).
> Ce document est la **carte de convergence** : comment les sous-projets
> s'articulent, et où vivent les outils et données partagés.

## Les sous-projets

| Sous-projet | Périmètre | Rôle dans la chaîne |
|-------------|-----------|---------------------|
| **WILDNEXUS_DEVICE/** | Nœud caméra-piège P0 terrain (ESP32-S3, caméra OV5640 + PIR, micros stéréo, LoRa) | **Capture** images jour/nuit + audio stéréo |
| **INSECTNET/** | Classification acoustique des orthoptères (~30 spp, InsectNet-CNN) | **Classe** les insectes |
| **NEXUS_ACOUSTIC/** | BirdNET (oiseaux 200 spp), TweetyBERT, AmphibianNet, LEAFNET | **Classe** oiseaux/amphibiens + bioélectrique |
| **WILDMESH/** | Réseau LoRa mesh (vision P1/P2, gelé) | **Connecte** les nœuds en réseau |

> **Référence (hors sous-projets)** : `WILDNEXUS_BAT/` — trace d'outils de détection de
> chauves-souris (ex. 01Space ESP32 Bat Detector Display). Simple référence, pas un projet.
>
> **Faune Autour** (PWA GBIF) a été archivé le 2026-12-07 vers `JCH_Inbox/07_ARCHIVES/faune-autour/`.
> Carte détaillée : voir [`INDEX.md`](INDEX.md).

## La chaîne de valeur (capture → analyse)

```text
[WILDNEXUS_DEVICE] — nœud caméra-piège autonome
   │
   ├── IMAGES (caméra OV5640 + PIR, jour/nuit)
   │      └─► filtre embarqué animal / non-animal ──► alerte événementielle (LoRa)
   │
   └── AUDIO (2× micros MEMS stéréo — ADR-013)
          ├── FFT 15 min (features spectrales → LoRa) — ADR-016
          └── clips WAV 60 min + sidecar JSON — ADR-016 / ADR-017
                 ├──────────────► INSECTNET/     → InsectNet-CNN (orthoptères)
                 └──────────────► NEXUS_ACOUSTIC/ → BirdNET / TweetyBERT / AmphibianNet
```

Le device est d'abord une **caméra-piège** : la capture d'**images** (jour/nuit, déclenchement PIR,
filtre embarqué animal / non-animal) est le cœur du P0. La capture **audio** stéréo est une cible
P0 complémentaire qui alimente en aval les deux pipelines de classification bioacoustique.

Les ADR (dans `WILDNEXUS_DEVICE/02_DECISIONS/ADR/`) définissent le **contrat amont cible**
des pipelines en aval. Ce schéma n'est pas encore démontré de bout en bout : les deux micros réels,
leur interface, la stéréo, l'horodatage et la coexistence des acquisitions image/audio restent à
valider. Il faudra tester des WAV et sidecars effectivement produits par le nœud, avec mixdown ou
conversion si un pipeline l'exige. La compatibilité annoncée est donc une exigence de test, pas un acquis.

WILDNEXUS_DEVICE est repris (P0 engineering, dégel 12/11) ; INSECTNET et NEXUS_ACOUSTIC restent gelés en aval. Reprise et preuves attendues : `WILDNEXUS_DEVICE/00_GOVERNANCE/Start.md`.

## Outils partagés (déjà centralisés au niveau repo)

| Outil | Emplacement | Usage |
|-------|-------------|-------|
| Pipeline InsectNet (13 scripts) | `scripts/insectnet*.py` + `scripts/insectnet.py` | inventory, download, auto-qc, spectrogrammes, segmentation, review |
| Client Xeno-Canto | `.venv/bin/xcapi` (package `xcapi` 0.1.0) — wrapper `bin/xcapi` archivé 2026-11-12 | téléchargement audio insectes |
| BirdNET (externe, Cornell) | outil tiers | classification oiseaux (Analyzer + RPi + BirdNET-Lite embarqué) |

> ⚠️ Ces outils vivent dans `scripts/` et `bin/` (convention PKA), **pas** dans
> les sous-projets. Ne pas les dupliquer ici.

## Données partagées

- **InsectSet459** — physiquement dans `NEXUS_ACOUSTIC/datasets/InsectSet459/`,
  évalué par InsectNet (`INSECTNET/01_RESEARCH/insectset459-evaluation.md`).
  C'est le dataset commun des deux pipelines de classification.

## Méthodologie partagée

- **QC / segmentation audio** — design dans `docs/superpowers/plans/`
  (`2026-05-24-insectnet-qc-segmentation.md` + `specs/...design.md`),
  journaux dans `INSECTNET/04_PIPELINE/`.
- **Skill** : `bioacoustics-qc-playbook` — conventions de curation communes à
  InsectNet *et* NEXUS_ACOUSTIC.

## Liens

- Index device : `WILDNEXUS_DEVICE/INDEX.md`
- Index InsectNet : `INSECTNET/thread-insectnet.md`
- Index Nexus : `NEXUS_ACOUSTIC/INDEX.md`
- Gouvernance P0 : `WILDNEXUS_DEVICE/00_GOVERNANCE/`
