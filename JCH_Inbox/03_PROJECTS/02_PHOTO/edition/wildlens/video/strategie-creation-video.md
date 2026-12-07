---
date: 2026-11-29
source: editorial-dobby
domain: arteon/blogging
project: WildLens
status: proposed
type: video-strategy
lang: fr
owner: "[[Dobby]]"
---

# WildLens — Stratégie interne de création vidéo sonore

> **Pilote édition #1 choisi par JC ; les autres choix restent à confirmer après son retour.** Transformer les écrits et présentations déjà validés en récits sonores réutilisables, puis en déclinaisons propres à chaque canal. Réutiliser l'existant, automatiser les manipulations répétitives et conserver humaines la factualité, les droits, le goût éditorial et la publication.

## 1. Cap recommandé

Mettre en place une **chaîne éditoriale unique**, pas une collection d'outils d'IA et pas un nouveau projet autonome :

```text
Un texte validé
→ un paquet de production traçable
→ un master narratif sonore
→ des adaptations réellement recomposées pour chaque format
→ des contrôles automatiques
→ une validation humaine
→ une publication manuelle autorisée
→ des enseignements réinjectés dans les gabarits
```

Le choix de base est **Python/Pillow/FFmpeg + CapCut**, avec transcription locale par `bin/pka-transcript` et voix ElevenLabs lorsque son usage est autorisé. CapCut reste le poste de finition manuelle préféré de JC pour les reels. **Remotion est seulement un candidat à un test comparatif**, après vérification de sa licence et démonstration d'un gain sur une même scène. Aucune migration ni nouvelle dépendance n'est actée par ce document.

### Résultat recherché

- Donner une voix et une dimension sonore aux numéros WildLens, aux essais et aux présentations.
- Produire d'abord en français ; conserver l'anglais en réserve et ne pas le publier avant traction FR ; italien ensuite.
- Faire de YouTube le lieu du récit développé, d'Instagram celui de la découverte, et de Ghost la destination de lecture et d'abonnement.
- Réduire le temps de manipulation de JC, sans réduire son contrôle sur le fond et la forme.
- Consolider automatiquement les enseignements réutilisables plutôt que recommencer chaque production à zéro.

### Ce que la stratégie exclut

- Faune, comportement animal ou habitat synthétiques présentés comme des documents réels.
- Avatars, voix clonées sans consentement, cris d'animaux fabriqués présentés comme des enregistrements.
- Lecture intégrale d'un article ou de puces PowerPoint à l'écran.
- Crop automatique d'une vidéo 16:9 présenté comme une adaptation 9:16 terminée.
- Publication automatique, achat d'abonnements ou empilement d'agents avant un besoin mesuré.
- Objectifs de vues, de monétisation ou de rétention déduits de captures Instagram.

## 2. Point de départ réel

L'inventaire montre que WildLens ne part pas de zéro.

| Existant | État vérifié | Conséquence |
|---|---|---|
| Numéros FR | 4 éditions dans le fil ARTEON : #1 publiée, #3 datée du 28/11, #2 programmée au 05/12, #4 en brouillon | La matière éditoriale existe ; chaque statut doit être relu dans le fil avant adaptation |
| Structure des numéros | Le Cadre, Le Constat, L'actualité technique | Trois fonctions narratives et trois extraits naturels, sans découper mécaniquement l'article |
| Essai « langage du vivant » | Storyboard FR en 9 scènes, 9 voix off, 3 clips abstraits, images et musique | Lors de sa reprise, inventorier et réutiliser ces assets avant de générer de nouveaux plans |
| Rough-cut de l'essai | 8 min 11 s, 1920×1080, 25 fps, H.264 + AAC | La durée de 11 min du storyboard initial est obsolète ; le rendu n'est pas encore un master validé |
| Reel « Stillness » | 15 s, 1080×1920, 30 fps, musique, cinq blocs de texte, non publié | Gabarit d'immersion sans voix à conserver séparément des récits avec voix off |
| Présentation | PPTX de l'essai, données de slides et notes orateur dans `deck/generate_deck.py` | Les notes peuvent alimenter la narration ; le deck anglais et ses polices actuelles ne sont pas un master FR prêt à exporter |
| Production | Python, Pillow, FFmpeg/ffprobe, faster-whisper, ElevenLabs, CapCut | Le socle couvre le pilote ; il manque surtout un contrat de données, des gabarits et des contrôles systématiques |

Le script `scripts/assemble_ffmpeg.py` prouve la faisabilité d'un montage automatisé, mais ses chemins et scènes sont codés en dur, sa musique est choisie aléatoirement et il ne gère ni manifeste de droits, ni sous-titres, ni loudness. Il faut **généraliser progressivement**, sans le présenter comme un moteur de production déjà terminé.

Les incohérences d'état connues ont été corrigées dans `video/README.md`, `video/storyboard-FR.md` et `video/production-pack.md`. Elles ne dispensent pas de vérifier le contenu scientifique, les droits et la qualité du rough-cut.

## 3. Ce que les 27 captures apportent — et n'apportent pas

L'analyse détaillée se trouve dans [[analyse-captures-inbox]]. Le corpus est moins équilibré qu'il n'y paraît : 5 captures relèvent surtout du filmmaking, 6 de la consolidation du savoir et 16 sont hors sujet ou dominées par la monétisation. Aucun tutoriel YouTube directement exploitable n'y est démontré. Un doublon certain existe (`IMG_5599` / `IMG_5604`).

### À retenir

1. **Un manifeste d'assets** : photos, clips, sons, polices, sources et droits réunis avant le montage.
2. **Un brief et un storyboard** : public, intention, une idée par scène, voix, texte écran, visuel et son.
3. **Une progression scène par scène** : références, animatic, rough-cut, finition sonore, contrôle final.
4. **Un kit réutilisable** : titres, frises, cartes, schémas et graphiques à partir de données réelles.
5. **Une seule variable modifiée à la fois** : indispensable pour savoir si un gabarit améliore réellement le résultat.
6. **Une contradiction structurée** : certains prompts peuvent aider à repérer une preuve manquante ou une causalité fragile ; un « panel d'experts » simulé n'est jamais une source.

### À écarter

- Les listes de dépôts et les compteurs de popularité comme preuves de valeur.
- Les promesses de revenu passif, de viralité ou de gains algorithmiques.
- Les outils de modification de performance ou de mouvement appliqués à la faune documentaire.
- L'installation simultanée de Remotion, Hyperframes, AutoClip, WhisperX, Postiz et de piles d'agents « au cas où ».

Les noms d'outils et versions visibles restent des affirmations de créateurs tant que la documentation officielle ou un pilote ne les confirme pas. Les règles de plateformes sont suivies dans [[sources-web]], avec leurs URL et leurs dates de consultation.

## 4. Grammaire éditoriale WildLens

### Réécrire pour l'oreille

Un article se lit dans un ordre choisi par le lecteur ; une vidéo impose son rythme. Le script doit donc :

- commencer par une image, une question ou un fait précis, pas par une introduction de marque ;
- exprimer une seule idée par phrase et par scène ;
- raccourcir les subordonnées, lire le texte à voix haute et laisser respirer les silences ;
- déplacer les références secondaires vers la description ou la page Ghost ;
- séparer explicitement fait sourcé, interprétation et prise de position ;
- terminer sur une idée ou une action éditoriale, sans promesse sensationnaliste.

### Décliner les trois sections d'un numéro

| Section | Transformation sonore | Forme visuelle | Extrait possible |
|---|---|---|---|
| **Le Cadre** | Raconter la rencontre et la tension morale avec la photo de JC ; préserver les nuances d'intention et de preuve | Photo réelle, détail recadré avec parcimonie, une phrase à l'écran | Récit de 45–90 s |
| **Le Constat** | Un fait, un lieu, une date, une conséquence ; source affichée et ton sobre | Document ou photo réelle, date et source lisibles, aucun son dramatisé trompeur | Constat de 30–45 s |
| **L'actualité technique** | Expliquer une seule notion, son utilité et sa limite | Avant/après non falsifiant, schéma, frise ou données | Explication de 45–75 s |

Le **numéro sonore complet** relie ces trois mouvements par une narration originale. Ce n'est pas la juxtaposition de trois reels ni la lecture des 900–1 300 mots de l'édition.

### Donner vie à un PowerPoint

1. Extraire titres, visuels et notes orateur ; conserver le PPTX et sa version comme sources.
2. Identifier la langue et les écarts avec l'article canonique. Pour le deck actuel, établir la correspondance avec le storyboard FR au lieu de traduire automatiquement des notes anglaises isolées.
3. Réécrire les notes en narration, une idée par slide ; ne pas lire les puces.
4. Harmoniser les polices avec la charte WildLens avant export : le générateur utilise encore Arial, Georgia et Courier New.
5. Animer seulement ce qui aide la compréhension : apparition d'un schéma, frise, avant/après ou donnée.
6. Produire un master 16:9 narré, puis recomposer les extraits utiles ; ne pas forcer une slide 16:9 dans un reel vertical.

L'export vidéo de PowerPoint peut servir de comparaison simple si les notes et animations suffisent. Il ne devient pas un second pipeline à maintenir si FFmpeg/Pillow ou Remotion produit déjà le même rendu.

## 5. Catalogue de formats internes

Ces durées sont des **choix éditoriaux de départ**, pas des normes imposées par les plateformes. Les contraintes techniques et règles en vigueur sont vérifiées au moment de chaque export.

| Famille | Durée cible | Son | Destination | Priorité |
|---|---:|---|---|---|
| Essai narratif | 6–10 min | Voix, musique discrète, ambiances autorisées, sous-titres | YouTube, Ghost | P1 |
| Numéro sonore | 3–5 min | Voix et paysage sonore documenté | YouTube, Ghost | P1 |
| Récit « Le Cadre » | 45–90 s | Voix, sous-titres | YouTube Shorts, Instagram | P1 |
| Constat factuel | 30–45 s | Voix, son très sobre | YouTube Shorts, Instagram | P2 |
| Actualité technique | 45–75 s | Voix, schéma sonorisé avec retenue | YouTube Shorts, Instagram | P2 |
| Immersion « Stillness » | 15–22 s | Musique ou son de terrain, sans voix | Instagram, autres courts | Existant |
| PowerPoint narré | 6–12 min | Voix issue des notes réécrites, sous-titres | YouTube, Ghost | P2 |

Au lancement, ne produire que **un master + trois déclinaisons maximum** par sujet. Élargir le catalogue uniquement après avoir mesuré la charge et l'intérêt réel.

### Deux familles de reels distinctes

- **Récit avec voix off** : narration continue, sous-titres synchronisés, sources et droits associés aux scènes.
- **Immersion sans voix** : gabarit « Stillness », cinq blocs, musique ou ambiance ; ne pas lui ajouter une voix par automatisme.

## 6. Contrat de production : un paquet source par sujet

Le fichier [[modele-paquet-video.yaml]] est le gabarit canonique à copier pour chaque production. Il ne remplace ni l'article, ni le storyboard lisible, ni CapCut : il les relie.

### Contenu minimal

- Identifiant, langue, statut et propriétaire.
- Chemin canonique, URL éventuelle et `source_hash_sha256` de chaque source.
- Affirmations factuelles reliées à leurs sources primaires et à leur revue.
- Scènes : narration, texte écran, durée, visuels, claims, traitement 9:16.
- Assets : auteur, licence, URL, checksum, type `real` / `ai_abstract` / `stock`, autorisation et consentement.
- Voix, musique, sons naturels, transcription, sous-titres et loudness.
- Variantes : dimensions, fps, scènes, zones sûres, recette de rendu et chemin de sortie.
- Contrôles automatiques, exceptions, validations JC et checksum du master approuvé.
- Publications manuelles et statistiques datées.

### Règles de fonctionnement

1. Un changement de `source_hash` marque les dérivés comme potentiellement obsolètes ; il ne les régénère pas silencieusement.
2. Aucune scène sans asset résolvable ; aucun asset publié sans fiche de droits complète.
3. Les clips abstraits générés sont identifiés comme tels dans le paquet ; aucune faune réelle n'est remplacée par une interpolation générative.
4. Les statuts suivent des portes explicites :

```text
source_loaded → draft → facts_reviewed → rights_reviewed
→ ready_for_edit → qc_passed → approved_by_jc → published_manually
```

5. Une exception est enregistrée avec son motif et son validateur ; elle ne disparaît pas dans une conversation.
6. Les masters et les variantes gardent le checksum de la source et de la recette qui les ont produits.

## 7. Son, image et accessibilité

### Chaine sonore

- **Voix** : voix autorisée uniquement ; conserver fournisseur, voix, modèle, débit et référence de consentement dans le paquet. La voix de JC ou tout clonage futur exige une autorisation explicite distincte.
- **Musique** : bibliothèque JC ou musique licenciée, avec provenance et conditions d'utilisation commerciale. « Créé par IA » ne signifie pas « libre de droits ».
- **Sons naturels** : enregistrement réel et autorisé, attribué au bon contexte. Ne jamais associer un cri générique à une espèce ou une scène comme s'il avait été enregistré sur place.
- **Mix** : narration intelligible sur téléphone, musique en retrait sous la voix, fondus et pauses cohérents. Éviter tout choix aléatoire de musique dans un master.
- **Sous-titres** : transcription locale, segmentation relue, noms d'espèces, nombres et noms propres corrigés humainement. Une transcription n'est pas un sous-titre prêt à publier sans relecture.

Le preset initial proposé pour la narration est **−16 LUFS intégrés, true peak ≤ −1 dBTP**, à valider à l'écoute sur le pilote. C'est un point de départ interne, pas une exigence de plateforme. Les valeurs `volumedetect` déjà mesurées sur les fichiers existants ne sont pas des LUFS et ne doivent pas être comparées directement à ce preset. Le format « Stillness » conserve son propre équilibre musical ; calibrer un preset d'immersion séparé plutôt que d'appliquer le preset voix.

### Direction visuelle

- Faune = photos/vidéos réelles ; IA générative = abstraction clairement graphique.
- Ivoire `#F8F5F0`, Noir Terrain `#0D0B09`, Vert WildLens `#3D5A3E`.
- Space Grotesk pour les titres, Lora pour le corps, IBM Plex Mono pour les données.
- Mouvements sobres : zoom, pan, recadrage, titres, cartes, frises et données réelles.
- Zones sûres du reel existant : rien au-dessus de `y=250` ni sous `y=1500` en 1080×1920 ; vérifier le rendu réel sur l'interface cible.
- La provenance d'une photo ne doit pas être perdue par un crop ou une animation.

## 8. Outils : conserver, tester, écarter

| Outil ou brique | Décision proposée | Condition |
|---|---|---|
| Markdown + notes PowerPoint | **Conserver comme sources** | Version, hash, langue et approbation éditoriale |
| Python/Pillow/FFmpeg | **Socle du pilote** | Externaliser scènes, assets, textes et musique dans le paquet |
| CapCut | **Finition manuelle des courts** | Projet duplicable, révision des reframings et sous-titres |
| `bin/pka-transcript` / faster-whisper | **Transcription locale par défaut** | Relecture et segmentation des sous-titres |
| ElevenLabs | **Réutiliser avec contrôle** | Droits, consentement, prononciation et écoute complète |
| Runway | **Uniquement les abstraits existants ou nécessaires** | Pas de faune synthétique ; provenance et divulgation revues |
| PowerPoint export vidéo | **Comparateur simple** | Ne pas créer un pipeline redondant |
| Remotion | **Test limité sur une scène identique** | Licence applicable à ARTEON, coût, maintenabilité et gain réel ; pas d'adoption par défaut |
| WhisperX | **Seulement si un besoin manque** | Comparer à faster-whisper sur timestamps/diarisation avant installation |
| AutoClip | **Plus tard, sur un master validé** | Propositions seulement ; revue du sens et du contexte |
| Gemini Notebook / NotebookLM | **Exploration facultative de sources** | Ne devient ni source primaire, ni mémoire canonique, ni preuve |
| Postiz / schedulers | **Pas au pilote** | Publication manuelle ; réévaluer après besoin démontré |
| DaVinci Resolve | **Pas le poste par défaut** | JC le trouve trop lourd ; ne pas imposer un détour |
| Suites d'avatars / faune générative | **Écarter** | Incompatible avec la provenance WildLens |

Le test Remotion compare la **même scène**, le même audio et les mêmes assets au pipeline Pillow/FFmpeg : temps de préparation, temps de rendu, reproductibilité, lisibilité, facilité de modification, coût/licence et charge de maintenance. Un résultat séduisant ne suffit pas si la chaîne devient plus lourde.

## 8.1 Conséquences des règles officielles

Les références complètes sont dans [[sources-web]]. Les points suivants influencent directement le workflow :

- **YouTube — durée** : pour une chaîne standard, une vidéo carrée ou verticale mise en ligne depuis le 15 octobre 2024 et durant au plus trois minutes est classée comme Short. Les formats courts proposés restent en dessous. Un Short de plus d'une minute avec revendication Content ID active est bloqué mondialement : la vérification musique/droits est donc critique, surtout pour les récits de 45–90 s. Le master de 8 min 11 s reste sous la limite par défaut de 15 minutes, sans préjuger des autres fonctions du compte.
- **YouTube — originalité** : un gabarit ne suffit pas. Chaque vidéo doit apporter une valeur distincte ; les diaporamas ou textes défilants avec peu de narration et les contenus génériques produits en masse sont explicitement problématiques pour la monétisation. La réécriture éditoriale est donc une exigence de fond, pas seulement de style.
- **YouTube — IA** : les animations non réalistes et certains usages d'aide à la production ne demandent pas de divulgation ; une scène réaliste inventée ou une musique IA constituant l'élément principal doit être évaluée et peut devoir être signalée. Le paquet conserve donc le type d'asset et le champ de divulgation pour chaque export. La divulgation ne réduit ni l'audience ni l'éligibilité à la monétisation selon YouTube.
- **Instagram** : Meta privilégie la création originale ou une transformation substantielle ; un watermark, un crédit ou des sous-titres seuls ne suffisent pas. Les masters restent sans watermark et l'apport WildLens doit être visible. Les labels pour vidéo photoréaliste ou audio réaliste sont examinés au cas par cas. Plusieurs pages Meta ont refusé la lecture directe pendant la recherche : revérifier leur texte courant avant une décision sensible.
- **Exports** : les recommandations YouTube documentent notamment H.264 progressif et AAC-LC/Opus à 48 kHz. Les exports destinés à YouTube partent donc sur une piste audio 48 kHz, tout en conservant la cadence de la source ; les réglages exacts sont contrôlés sur le master réel.
- **PowerPoint sur Mac** : Microsoft indique que les narrations enregistrées dans le diaporama sont exportées, mais pas les autres médias incorporés. Un essai de bout en bout est obligatoire avant de choisir cette voie.
- **Gemini Notebook / NotebookLM** : les résumés vidéo peuvent servir de prototypes depuis des sources, avec narration et visuels IA à vérifier. Ils ne remplacent ni le montage fidèle du deck, ni les sources primaires, ni le paquet canonique.

## 9. Consolidation du savoir : cible >90 %, périmètre précis

### Ce qui est mesuré

La cible porte sur les **opérations répétitives de consolidation des captures et des retours de production**. Elle ne signifie ni « 90 % des vidéos faites sans humain », ni « 90 % des faits vérifiés automatiquement », ni « 90 % du temps créatif supprimé ».

```text
Taux d'automatisation réel =
opérations répétitives terminées sans intervention
÷ toutes les opérations répétitives planifiées sur le lot
× 100
```

Un OCR illisible, une URL introuvable, une carte rejetée ou une exception nécessitant une reprise ne comptent pas comme opération terminée sans intervention. Le dénominateur inclut les échecs : il ne faut pas mesurer seulement les entrées faciles.

### Chaîne cible

```text
Inbox
→ empreinte exacte + similarité visuelle
→ OCR/vision multilingue + métadonnées
→ déduplication et regroupement des carrousels
→ classification filmmaking / YouTube / Instagram / savoir / hors sujet
→ cartes outils, tactiques et affirmations
→ recherche et récupération de sources primaires
→ pré-contrôles de fraîcheur et contradictions
→ zone candidate + rattachement au projet
→ validation humaine des preuves, droits et pertinence
→ Corbeau, seul écrivain du savoir canonique validé
→ index, wikilinks et graphify
→ statistiques de production/publication et leçons candidates
```

Les captures brutes restent à leur emplacement actuel pendant cette analyse. Le routage ultérieur suit les règles PKA ; aucune nouvelle base parallèle n'est créée pour contourner le référentiel existant.

### Douze opérations, onze automatisables par conception

| # | Opération répétitive | Mode cible |
|---:|---|---|
| 1 | Enregistrer le fichier, son chemin, son empreinte SHA-256 et sa date d'entrée | Automatique |
| 2 | Extraire texte, langue, compte, légende et structure visuelle | Automatique avec score de confiance |
| 3 | Classer le sujet et proposer le rattachement au projet | Automatique |
| 4 | Détecter doublons exacts, quasi-doublons et pages d'un même carrousel | Automatique |
| 5 | Produire une carte `outil`, `tactique` ou `affirmation`, avec lien vers la capture | Automatique, statut `candidate` |
| 6 | Rechercher et récupérer la documentation ou source primaire candidate | Automatique, exception si inaccessible |
| 7 | Signaler versions obsolètes, contradictions, champs absents et affirmations sans preuve | Pré-contrôle automatique |
| 8 | Router la carte en zone de travail et journaliser les opérations | Automatique |
| 9 | Décider de la validité des preuves, des droits et de la pertinence éditoriale | **Humain obligatoire** |
| 10 | Fusionner la carte validée dans le savoir canonique ; Corbeau est le seul écrivain | Automatique après validation |
| 11 | Mettre à jour index, liens et graphify ; marquer les versions remplacées | Automatique |
| 12 | Importer les statistiques disponibles et proposer des leçons de gabarit | Automatique ; adoption humaine |

**Calcul de conception : 11 ÷ 12 = 91,7 %.** Ce chiffre décrit l'architecture visée, pas un taux déjà obtenu. Il devra être recalculé sur les exécutions réelles, exceptions comprises.

### Carte de connaissance minimale

Chaque carte comporte : identifiant, capture et checksum, compte/auteur apparent, texte extrait et confiance, catégorie, affirmation exacte, outil/version allégué, URL primaire, date de consultation, statut (`candidate`, `verified`, `rejected`, `deprecated`), validateur, usages WildLens, limites et liens vers les productions qui l'emploient.

- `candidate` ne peut pas alimenter une affirmation publiée.
- `verified` atteste la provenance et la relecture, pas une vérité éternelle ni une efficacité marketing.
- `rejected` reste utile pour éviter de réintroduire une promesse déjà écartée.
- `deprecated` conserve l'historique quand une licence, une version ou une règle change.

### Mesure de la qualité

Sur le pilote puis sur un échantillon périodique :

- minutes humaines par capture et par carte validée ;
- taux d'opérations sans intervention et taux d'exceptions, par étape ;
- erreurs d'OCR, de compte, de catégorie et de déduplication sur échantillon relu ;
- pourcentage de cartes avec source primaire et date de consultation ;
- pourcentage d'assets de production avec droits complets — cible **100 % avant publication** ;
- nombre de connaissances réutilisées effectivement dans un gabarit ou une production.

Le corpus initial de 27 captures suffit à construire la taxonomie, pas à établir un taux stable. Mesurer un premier lot réel, puis un lot d'au moins 100 captures ou quatre semaines avant de revendiquer le seuil >90 %.

L'OCR local actuel n'a pas de langue française installée ; il ne faut donc pas bâtir le calcul sur Tesseract seul. Le pilote comparera extraction par vision et OCR disponible sur les mêmes captures, sans supposer qu'un nouvel outil est nécessaire avant ce test.

## 10. Contrôles et portes humaines

### Automatiques, avant tout statut `qc_passed`

- Cohérence du hash source et résolution de tous les chemins/assets.
- Dimensions, fps, durée, codecs et présence effective de la piste audio.
- Loudness, true peak, silence anormal et fins de piste tronquées.
- Couverture des sous-titres, débordements de texte et zones sûres.
- Frames noires ou figées, polices manquantes, assets absents et checksums des rendus.
- Complétude des champs de droits et des références de claims — sans que la machine déclare une licence ou un fait « valide ».

### Humaines, non compressibles dans le taux >90 %

1. **Fond** : faits, sources, interprétation, espèces, nombres et contexte.
2. **Droits** : licences, autorisations, consentement de voix, usage commercial et divulgations.
3. **Forme** : écoute intégrale, relecture des sous-titres, rythme, crops, mobile et ordinateur.
4. **Publication** : approbation explicite de JC du master et de chaque action de publication.

Aucune étiquette automatique ne remplace la revue des règles de contenu synthétique ou d'originalité applicables à la plateforme et au contenu concerné.

## 11. Pilote choisi : édition #1 d'abord, sans publication

**Décision de JC : « commence par l'édition 1 on verra ce qui en sort pour faire évoluer notre méthodologie ».** Ce choix remplace l'ordre initialement proposé ; il ne vaut ni validation du rendu final, ni autorisation de publication.

### Étape A — Prototype de l'édition #1 : deux rough-cuts produits

Source : `JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/editions/fr/wildlens-edition-1-rouge-gorge.md`. Paquet de production : `JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/paquet-edition-01.yaml`.

- Un **master de 197,52 s (3 min 17,52 s)**, 1920×1080 à 25 fps, en huit scènes, reliant Le Cadre, Le Constat et l'actualité technique autour de l'idée « les pixels ne contiennent pas l'intention ».
- Un **récit vertical natif de 37,20 s**, 1080×1920 à 30 fps, réécrit et recomposé en trois scènes, au lieu d'un crop du master. Les deux autres extraits proposés ne sont produits qu'après retour sur ce premier lot.
- Une vérification fraîche des sources ; le RAW est une trace, pas un certificat, et Content Credentials documente sans garantir.
- Photo réelle de JC, graphiques éditoriaux, voix Brian/ElevenLabs, ambiance procédurale sans échantillon et sous-titres incrustés. Toute écoute, relecture et publication reste humaine.
- Le témoignage « les graines étaient déjà là » est explicitement en attente de confirmation par JC avant diffusion.

Les liens de visionnage, mesures et validations ouvertes sont consignés dans `JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/etat-pilote.md`. Le rapport machine est `JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/controle-rendu.json`.

### Enseignements techniques intégrés

- **Le succès des SRT ne prouve pas la présence des sous-titres dans la vidéo.** Le contrôle visuel a révélé leur disparition lorsque les PNG n'étaient fournis qu'en une frame. Le générateur boucle désormais chaque PNG pendant son cue et compare les pixels du MP4 final avec un montage sans légendes au premier, au cue médian et au dernier cue. Ce test ne remplace ni OCR ni relecture.
- Le découpage équilibré par phrase évite les reliquats de moins de quatre mots : le master compte **55 cues**, minimum **1,073 s**, et le vertical **14 cues**, minimum **1,416 s**. Aucun n'est sous le seuil d'alerte d'une seconde.
- Le texte affiché et le texte prononcé sont séparés pour les dates, les nombres, les sigles et les numéros d'édition.
- Chaque variante possède son ambiance, sa durée et ses fondus. Les exports sont en H.264/AAC stéréo 48 kHz ; le master mesure **−16,1 LUFS / −1,4 dBTP**, le vertical **−16,5 LUFS / −1,4 dBTP**.
- Les deux fichiers sont décodés intégralement sans erreur ; hashes, assets, couverture des sous-titres et zones sûres sont contrôlés. Onze frames extraites des MP4 finaux ont fait l'objet d'un contrôle visuel ponctuel. Cela ne vaut ni visionnage intégral, ni contrôle humain mobile/desktop.
- Le dernier rendu et sa validation ont pris **35,497 s avec voix en cache**. Ce temps exclut notamment l'adaptation et la revue humaine ; il ne permet pas de calculer un taux d'automatisation. Temps humain, coût total et gains de réutilisation restent inconnus.

### Portée réelle du benchmark

La proposition a été confrontée aux documentations de Remotion, NotebookLM/Gemini Notebook, PowerPoint, CapCut, faster-whisper, Runway et Wan : capacités, limites, licences, intégration à l'existant et conditions de test. **C'est un benchmark documentaire, pas un benchmark pratique multi-outils.** Seul Python/Pillow/FFmpeg avec ElevenLabs a produit ce pilote ; CapCut n'a pas été utilisé pour les exports. Aucun outil non testé n'est déclaré plus rapide, moins cher ou meilleur.

### Étape B — Faire évoluer la méthode à partir du rendu

1. Faire écouter et relire les deux rough-cuts par JC ; consigner les corrections, le temps humain et les coûts. La grille de retour figure dans l'état du pilote.
2. Modifier une variable à la fois dans le paquet et les gabarits, puis régénérer et refaire les contrôles avant d'étendre la production.
3. Décider ensuite si les deux autres extraits sont utiles ; ne pas multiplier les déclinaisons par principe.
4. Reprendre ensuite l'essai « langage du vivant » : inventorier ses assets, vérifier faits et droits, réviser le master de **8 min 11 s** et composer ses extraits verticaux.
5. Comparer éventuellement Remotion sur une scène identique, seulement après revue de licence. Le pilote de l'édition #1 ne constitue pas ce comparatif.

### Étape C — Étendre au deck seulement après le retour sur le pilote

Produire le PowerPoint narré à partir des notes et de la correspondance FR déjà établie, après harmonisation typographique. Ne pas lancer ce chantier en parallèle du premier pilote.

### Critères de réussite du pilote

- **Lot initial livré techniquement** : un master et un court vertical régénérables depuis un même paquet source. La réutilisation sur un autre numéro reste à démontrer ; trois courts maximum restent une limite d'extension, pas un quota à atteindre.
- Aucun asset publié sans droits documentés et revus ; aucune affirmation publiée sans revue.
- Sous-titres et mix écoutés/relus ; compositions verticales contrôlées sur téléphone.
- Temps humain mesuré séparément pour adaptation, montage, contrôles et corrections.
- Taux réel d'automatisation de la consolidation mesuré sur le lot, sans le confondre avec la production vidéo.
- Enseignements intégrés aux gabarits, avec décision explicite de conserver, modifier ou abandonner chaque brique testée.

Le pilote ne devient un succès commercial qu'après publication autorisée et mesure d'audience. À ce stade, son objectif est la **réutilisabilité et la réduction du temps de manipulation**. Le contrôle technique du lot initial est réussi ; les critères humains et de réutilisation restent ouverts.

## 12. Mesure éditoriale et apprentissage

Ne pas piloter à la seule vue ou au like. Suivre par famille et par durée :

- rétention et points d'abandon, notamment les premières 30 secondes ;
- spectateurs uniques et part de visionnage du master ;
- clics traqués vers Ghost et abonnements attribuables ;
- partages, enregistrements et retours qualitatifs ;
- temps humain par master et par déclinaison ;
- coûts externes réels par production ;
- taux de réutilisation des scènes, assets validés et gabarits.

Chaque test modifie **une variable à la fois** : ouverture, durée, voix, gabarit visuel ou CTA. Les statistiques sont datées et conservent leur fenêtre de mesure. Une corrélation sur quelques vidéos ne devient pas une « règle YouTube » ou une « règle Instagram ».

Les enseignements reviennent dans les cartes candidates, puis dans les gabarits après validation. Cela ferme la boucle sans laisser une métrique modifier automatiquement la ligne éditoriale.

## 13. Organisation et charge

- **JC** : validation du fond, des droits, du master et de toute publication ; choix des exceptions éditoriales.
- **Dobby** : orchestration, contrat de production, état du pilote et mesure des gains.
- **Miel** : analyse des formats et retours d'audience, sans transformer une tendance en preuve.
- **Forge** : automatisation du paquet, des rendus et des contrôles après validation du pilote.
- **Corbeau** : seul écrivain du savoir canonique validé ; conservation des rejets et dépréciations.
- **Jade** : traduction lorsque demandée ; EN en réserve, IT ensuite.

Commencer avec les outils présents et un seul pilote. Aucun engagement SaaS récurrent n'est justifié tant que le temps réel, le coût et la valeur du pipeline actuel ne sont pas mesurés.

## 14. Décision actée et points encore ouverts

1. **Choisi par JC : commencer par l'édition #1**, observer le résultat, puis faire évoluer la méthodologie. L'essai existant et le PowerPoint viennent ensuite.
2. **Testé sur ce pilote : Python/Pillow/FFmpeg.** CapCut reste une possibilité de finition ; il n'a pas été utilisé pour ces rendus. Remotion reste un comparatif distinct, pas un choix acté.
3. Les deux familles de reels restent distinctes : récit avec voix et immersion sans voix.
4. Le périmètre du >90 % reste la consolidation répétitive, jamais la validation éditoriale ni la publication.
5. Le paquet YAML sert de contrat commun au prototype ; aucune publication n'est permise sans accord explicite de JC.

Restent à obtenir après visionnage : retour éditorial de JC, écoute complète, relecture des sous-titres, confirmation du témoignage de terrain et revue des droits de diffusion. La réutilisabilité sur d'autres numéros et le taux réel d'automatisation ne sont pas encore démontrés.

## Voir aussi

- [[WildLens]] et [[Arteon]]
- [[analyse-captures-inbox]] — lecture critique des 27 captures
- [[sources-web]] — sources officielles et vérifications techniques
- [[modele-paquet-video.yaml]] — gabarit de production
- [README vidéo](README.md) — état des fichiers et briques existantes
- [Gabarit reel](../instagram/gabarit-reel.md) — immersion « Stillness »
- [Procédure de rédaction](../ref/procedure-redaction-edition.md) — source éditoriale des numéros
- [Thread ARTEON](../../thread-arteon.md) — état vivant du projet
