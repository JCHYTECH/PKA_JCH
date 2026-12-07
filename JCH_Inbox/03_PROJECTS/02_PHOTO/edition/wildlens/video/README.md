# WildLens — Production vidéo

> Point d'entrée de la chaîne vidéo WildLens. État vérifié le 2026-11-29.
> Le rough-cut existe ; il n'est ni validé ni autorisé à la publication.

## Commencer ici

- [Stratégie de création vidéo](strategie-creation-video.md) — formats, architecture, automatisation, pilote et critères de décision.
- [Analyse des captures de l'inbox](analyse-captures-inbox.md) — idées à retenir, classées par catégorie et niveau de preuve.
- [Sources web vérifiées](sources-web.md) — documentations officielles et limites d'usage.
- [Modèle de paquet vidéo](modele-paquet-video.yaml) — contrat de données à copier pour chaque production.
- [Storyboard FR](storyboard-FR.md) et [pack de production](production-pack.md) — documents du premier essai ; les timings initiaux sont des estimations, pas l'état du rendu.

## État réel des fichiers

### Pilote édition #1 — rough-cuts prêts pour revue JC

- **État et retour demandé** : [`edition-01/etat-pilote.md`](edition-01/etat-pilote.md).
- **Master 16:9** : [`edition-01/renders/WildLens-edition-01-regarde-le-en-face-roughcut-FR.mp4`](edition-01/renders/WildLens-edition-01-regarde-le-en-face-roughcut-FR.mp4) — **197,52 s (3 min 17,52 s)** · 1920×1080 · 25 fps · H.264/AAC stéréo 48 kHz · 55 sous-titres · −16,1 LUFS · −1,4 dBTP.
- **Vertical 9:16** : [`edition-01/renders/WildLens-edition-01-intention-roughcut-vertical-FR.mp4`](edition-01/renders/WildLens-edition-01-intention-roughcut-vertical-FR.mp4) — **37,20 s** · 1080×1920 · 30 fps · H.264/AAC stéréo 48 kHz · 14 sous-titres · −16,5 LUFS · −1,4 dBTP.
- Le master raconte les trois sections du numéro en huit scènes ; le court en contient trois, réécrites et recomposées pour le vertical. La photo est réelle, la voix Brian/ElevenLabs n'est pas un clonage de JC et l'ambiance procédurale est propre à chaque variante.
- Le [`paquet-edition-01.yaml`](edition-01/paquet-edition-01.yaml) conserve source, scènes, assets, droits déclarés, validations et empreintes. Le [`render_edition.py`](edition-01/render_edition.py) génère compositions, voix avec cache, SRT, PNG, mix et contrôles ; le [`controle-rendu.json`](edition-01/controle-rendu.json) est le rapport de référence.
- Contrôles automatiques réussis : hashes et chemins, dimensions/fps, décodage complet, audio, timecodes, couverture des sous-titres, zones sûres, loudness et présence visible des légendes sur des cues échantillonnés. Onze frames extraites des deux MP4 finaux ont aussi été inspectées : ce contrôle visuel ponctuel ne remplace ni le visionnage intégral, ni le test sur téléphone.
- Dernier rendu avec voix en cache : **35,497 s** de rendu et validation selon le rapport. Ce n'est ni le temps complet depuis zéro, ni une mesure du temps humain ou du taux d'automatisation. Coûts et minutes humaines restent inconnus.
- **Toujours non publiable** : écoute et relecture complètes, revue des faits/droits/espèce, confirmation du témoignage des graines et accord explicite de JC restent ouverts.

Pour régénérer avec les voix déjà mises en cache, depuis `/Users/jchavauxm5/PKA_JCH` :

```bash
[M5] python3 JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/render_edition.py --skip-tts
```

Sans `--skip-tts`, le générateur réutilise le cache si les paramètres de la voix sont identiques, sinon il peut appeler ElevenLabs. Le succès technique n'autorise aucune publication.

### Essai « L'IA ne parlera jamais le langage du vivant »

- Rough-cut : [`rough-cut/WildLens-IA-vivant-roughcut.mp4`](rough-cut/WildLens-IA-vivant-roughcut.mp4).
- Mesures `ffprobe` : **8 min 11 s (491,32 s)** · 1920×1080 · 25 fps · H.264 · AAC mono 44,1 kHz.
- Diagnostic `volumedetect` : moyenne −23,8 dB · maximum −2,8 dB. Ces valeurs ne constituent pas une mesure de loudness LUFS ni un contrôle de conformité.
- Neuf voix off Brian/ElevenLabs dans `vo/`, trois clips abstraits Runway dans `clips/`, images dans `assets/`, musique et storyboard déjà présents.
- Le script `scripts/assemble_ffmpeg.py` a produit une preuve de faisabilité, pas encore un master prêt à publier.

Avant toute diffusion : revoir les faits et leurs sources, compléter les droits de chaque asset, vérifier les plans stock manquants ou leurs substituts, produire et relire les sous-titres, mesurer le loudness, écouter le master en entier et obtenir l'accord explicite de JC.

### Reel « Stillness »

- Fichier : [`../instagram/reels/wl-reel_20261128_stillness_fr_v1.mp4`](../instagram/reels/wl-reel_20261128_stillness_fr_v1.mp4).
- Mesures : 15,00 s · 1080×1920 · 30 fps · H.264 · AAC stéréo 48 kHz.
- Format d'ambiance en cinq blocs, sans narration ; il ne sert pas de gabarit aux reels avec voix off.
- Le [gabarit du reel](../instagram/gabarit-reel.md) reste la référence pour ce format. Il est finalisé mais non publié.

## Deux familles à ne pas confondre

1. **Récit sonore** : voix off, sous-titres, images réelles, diagrammes et sonorisation. Pour les essais, numéros et PowerPoint.
2. **Immersion sonore** : pas de voix, texte bref, photo/vidéo réelle, musique ou son de terrain. « Stillness » appartient à cette famille.

Une déclinaison verticale d'un récit exige une nouvelle composition et une adaptation du texte ; un simple crop du master 16:9 ne suffit pas.

## Chaîne cible

```text
Markdown / PowerPoint + notes orateur
→ paquet YAML + sources + droits
→ storyboard par scènes
→ voix / son / sous-titres
→ master 16:9
→ compositions 9:16 et autres variantes
→ contrôles automatiques + validation humaine
→ publication manuelle autorisée
→ statistiques et enseignements
```

## Briques existantes et limites

- `scripts/assemble_ffmpeg.py` : zooms, transitions, titres, clips et mixage ; chemins et scènes codés en dur, musique aléatoire, pas de manifeste de droits, de sous-titres ni de normalisation LUFS.
- `tmp/wildlens-instagram/make_stillness_v2.py` : Pillow → frames → FFmpeg ; textes, chemins et timings propres à « Stillness ».
- `scripts/generate_vo.py` et `scripts/tts_elevenlabs.py` : génération des voix existantes ; vérifier consentement et conditions d'usage pour toute nouvelle voix.
- `bin/pka-transcript` : transcription locale avec faster-whisper, à intégrer aux contrôles et aux sous-titres.
- `scripts/resolve_assemble.py` : import DaVinci et timeline audio seulement ; DaVinci n'est pas le poste de montage par défaut.
- `scripts/instagram_reel_ocr.py` : analyse d'un reel public, pas traitement des captures locales ni publication vidéo.

Le socle réellement exercé par le pilote #1 est **Python/Pillow/FFmpeg + ElevenLabs**. CapCut reste le poste de finition manuelle préféré pour les courts, mais n'a pas servi à ces deux exports. La transcription locale reste à intégrer à la revue mot à mot des sous-titres. Remotion reste un test comparatif conditionné à la licence et à un gain démontré ; aucune migration n'est décidée. Le comparatif avec les autres outils est documentaire, pas un benchmark pratique multi-outils.

## Règles non négociables

- Faune et flore documentaires : photos ou vidéos réelles. IA générative seulement pour l'abstrait, avec revue des obligations de transparence.
- FR publié en priorité ; EN produit en réserve, publication EN gelée jusqu'à traction FR ; IT ensuite.
- Ivoire `#F8F5F0`, Noir Terrain `#0D0B09`, Vert WildLens `#3D5A3E` ; Space Grotesk, Lora et IBM Plex Mono selon le support.
- Aucun asset sans provenance, licence et autorisation documentées.
- Aucune publication Instagram ou autre sans validation explicite de JC. Les rendus automatiques restent des brouillons.

## Voir aussi

- [[WildLens]]
- [Index WildLens](../INDEX.md)
- [Thread ARTEON](../../thread-arteon.md)
- [Bibliothèque de formats Instagram](../instagram/formats-viraux.md)
