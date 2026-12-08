# Veille IA identification d'espèces — 2026-12-07

Périmètre : outils ID vision, bioacoustique, agents naturalistes, modèles de fondation taxonomiques.
Baseline relue (2026-11-30). Requêtes FR + EN lancées (Tavily). Verdicts à froid, aucune action d'achat ni d'adoption.

## Bilan de la semaine

Semaine fournie. 1 nouveauté à **creuser** (plugin Lightroom sur Addax-AI), 2 à **s'en souvenir**
(SPARROW/Microsoft, NatureLM-audio), le reste est du bruit ou du hors périmètre. Pas de nouvel
agent naturaliste autonome, pas de nouveau modèle taxonomique (BioCLIP 2.5 reste le dernier dérivé).

## Nouveautés

### À creuser

**Lightroom Addax-AI Classifier (`lr-addax-ai`)** — plugin Lightroom Classic.
- Éditeur : Dr. Henning Dickten (@hensing), communautaire — GPLv3, gratuit.
- Type : ID vision (plugin LR Classic), s'appuie sur **Addax-AI** (déjà en baseline, « s'en souvenir » 23/11).
- Fonctions : classe les photos **RAW + vidéos** (export JPEG temporaire, frame de preview pour la vidéo),
  conserve le **GPS**, détecte plusieurs espèces par image, réimporte en **mots-clés hiérarchiques**
  (`Addax-AI > Taxonomy > [Famille] > [Nom scientifique]` et `Addax-AI > Common Names > [Nom commun]`),
  seuil de confiance réglable (défaut 90 %), liste d'exclusion (person/vehicle…).
- Prix : gratuit (GPLv3). Prérequis : Addax-AI installé (macOS `/Applications/AddaxAI_files`).
- Pourquoi creuser : c'est le maillon qui manquait entre l'ID vision Addax-AI (modèles régionaux,
  dont DeepFaune EU) et le **workflow Lightroom RAW + mots-clés hiérarchiques** de JC — la chaîne
  PHOTO_NATURE/Argus. Local, gratuit, sans abonnement.
- Lien : https://github.com/hensing/lr-addax-ai
- Action veille : creuser plus tard (compatibilité des modèles Addax-AI régionaux Europe/faune alpine).
  Aucune installation en veille.

### À s'en souvenir

**SPARROW (ex PyTorch-Wildlife)** — écosystème open source Microsoft.
- Éditeur : Microsoft AI for Good Lab. Open source (MIT).
- Regroupe : MegaDetector (détection), SPARROW Engine (inférence Rust/ONNX, `pip install sparrow-engine`),
  SPARROW Playground (notebooks/scripts détection + classification + bioacoustique), field hardware.
- Pourquoi s'en souvenir : brique amont (pas un produit JC), mais MegaDetector est déjà une brique de la
  chaîne Addax-AI ; SPARROW ajoute bioacoustique + terrain. À archiver.
- Lien : https://github.com/microsoft/Biodiversity (hub) · https://github.com/microsoft/SPARROW-Playground

**NatureLM-audio** — modèle de fondation audio-langage pour la bioacoustique.
- Éditeur : Earth Species Project. Open source (poids + code + benchmark BEANS-Zero).
- Architecture : encodeur audio BEATs + LLM Llama 3.1 8B Instruct. Premier modèle audio-langage dédié
  bioacoustique : interroge un enregistrement en langage naturel (nommer l'espèce, détecter un cri,
  décrire, compter les individus).
- Zéro-shot sur espèces/taxons non vus ; SOTA sur BEANS-Zero.
- Date : arXiv nov 2024 / ICLR 2025 — découverte de la veille, pas une release récente. Complète la
  baseline côté « modèle de fondation bioacoustique » (à côté de Perch/SurfPerch, qui est un embedding).
- Lien : https://arxiv.org/abs/2411.07186 · https://projects.earthspecies.org/naturelm-audio/

## Écartés (signal faible / bruit / hors périmètre)

- **Wildlife Insights** — écarté. Plateforme cloud camera-trap (Google + consortium), ~1 295 espèces,
  abonnement par devis pour entreprises/gouvernements. Cloud + chercheurs, redondant avec DeepFaune/
  AddaxAI (local) pour JC.
- **Caméras de chasse IA** (SPYPOINT Flex-S « Buck Tracker AI », Browning Defender Vision Pro HD AI) —
  écarté. Matériel trail-cam, espèces de gibier nord-américaines (cerf, dinde, ours…). Hors faune JC.
- **Animal Sound Identifier AI** (App Store) — écarté. App mobile grand public (~285 espèces oiseaux),
  redondant Merlin Bird ID. Bruit.
- **birdidentifier.org** — écarté. Identificateur d'oiseaux web/app grand public. Bruit.
- **ChatGOT « AI identifier »** — écarté. IA générique cloud, non spécialisée. Bruit.
- **Wildbook / Wild Me** — écarté. Ré-identification d'**individus** (ReID) pour chercheurs, pas
  d'identification d'espèce pour photographe. Hors périmètre.
- **Mothbox** — écarté. Piège entomologique automatisé (monitoring de terrain). Hors workflow photo.
- **Wildlife RE-ID dataset** (Natural Solutions) — écarté. Dataset ReID individuel (hippocampes,
  mésanges…), recherche. Hors périmètre.
- **grasp.info Animal Identifier** — déjà écarté le 30/11, non re-signalé.

## Modèles de fondation — rien de nouveau au-delà

- **BioCLIP 2.5 Huge** reste le dernier dérivé taxonomique relevé. Rien de plus récent.
- **Perch 2.0** : déjà traité le 30/11 (extension multi-taxa couverte par « Perch v2 / SurfPerch »).
  Rien de nouveau cette semaine.

## Requêtes utilisées

- FR : « nouveau logiciel identification espèces animaux photos IA » · « agent IA photographie animalière identification espèces »
- EN : « AI species identification wildlife photography software 2026 » · « AI agent naturalist photo ID autonomous identification »
- EN modèles : « taxonomic vision-language model BioCLIP new release »
- EN son : « bioacoustic species identification model new release »
