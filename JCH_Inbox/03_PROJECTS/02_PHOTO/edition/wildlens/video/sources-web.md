# Recherche web — sources officielles pour la chaîne vidéo WildLens

> **Portée : recherche documentaire uniquement.** Ce document alimente [[strategie-creation-video]] sans la rédiger. Il ne propose ni calendrier, ni déploiement, ni entonnoir éditorial et ne remplace aucun essai technique.
>
> **Date de consultation de toutes les sources : 2026-11-29.** Aucune tarification n’est couverte.

## Niveaux de preuve et méthode

- **Fait officiel** : information publiée par l’éditeur, le mainteneur du projet ou la plateforme concernée.
- **Conseil / implication WildLens** : application éditoriale ou technique déduite de ces faits ; ce n’est pas une promesse de résultat.
- **Hypothèse / validation nécessaire** : point qui dépend du matériel, du compte, des fichiers ou du contexte WildLens et qui reste à vérifier.

Les projets réellement open-source sont privilégiés lorsqu’ils répondent au besoin. Les sources sont primaires : documentation, dépôts et licences officiels, pages d’aide des plateformes. Aucun tutoriel de créateur tiers n’a servi de source. Certaines pages Meta/Instagram et Runway ont refusé la lecture directe ; dans ces cas, le texte officiel indexé ou récupéré par `bin/pka-search` a été utilisé. Cette limite est signalée aux endroits concernés et les extraits ne sont pas présentés comme une garantie d’exhaustivité.

La recherche initiale était documentaire. **Mise à jour du pilote édition #1 :** FFmpeg 8.1.1 et ElevenLabs ont été exercés localement le 2026-11-29 ; leurs résultats sont consignés dans `JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/`. Aucun test local de Remotion, Whisper, Wan, Runway, Gemini Notebook ou PowerPoint n’a été réalisé dans ce pilote. Il ne s'agit donc pas d'un benchmark pratique multi-outils.

Relecture croisée Dobby le 2026-11-29 : FAQ de licence Remotion, règles YouTube de monétisation et de divulgation IA, classification des Shorts, documentation faster-whisper, clonage ElevenLabs, résumés vidéo Gemini Notebook et export PowerPoint Mac consultés directement. Les restrictions d'accès Meta/Instagram et Runway restent signalées ci-dessous.

## 1. Remotion — compositions React et rendu automatisé

### Faits officiels

- Une composition Remotion décrit une vidéo image par image avec React. Elle définit notamment `width`, `height`, `durationInFrames` et `fps`. La documentation montre des compositions 1920 × 1080 et 1080 × 1920, et permet d’utiliser du texte, des images, des vidéos, de l’audio et des formes.
- Le rendu en ligne de commande s’effectue avec `npx remotion render`. La sortie est H.264 par défaut ; des paramètres JSON ainsi que les dimensions, la cadence et la durée peuvent être fournis ou surchargés. Le rendu utilise Chrome Headless Shell.
- L’API `@remotion/renderer` permet un rendu depuis Node.js ou Bun. La documentation couvre le rendu local, AWS Lambda, GitHub Actions, Docker et d’autres infrastructures auto-hébergées. L’intégration Cloud Run est indiquée comme alpha et non activement développée : elle ne doit donc pas être l’option privilégiée.
- La documentation consultée indique Node.js 16 minimum ou Bun 1.0.3 minimum, ainsi que macOS 15 minimum.
- Les sous-titres peuvent être importés depuis `.srt` ou `.vtt`, transcrits localement via WebGPU, édités dans Remotion Studio et stylés en HTML/CSS. Ils peuvent être incrustés au rendu ou exportés en `.srt`.
- Les balises média de Remotion reposent sur WebCodecs. Le décodage ProRes n’est pas activé par défaut.
- **Licence : Remotion est « source-available », pas open-source selon l’OSI.** La FAQ prévoit notamment un usage gratuit pour un individu, y compris commercial, pour une organisation ou équipe jusqu’à trois personnes, pour certaines organisations à but non lucratif et pour l’évaluation non commerciale.
- La FAQ indique qu’il n’y a pas de différence fonctionnelle entre Free et Company et que l’automatisation locale ou cloud est illimitée sous Free License. Au-delà du champ gratuit, une Company License est requise. L’effectif total de l’organisation compte ; celui de prestataires ou clients peut être agrégé selon la propriété ou l’exploitation du projet.
- Remotion est auto-hébergé : l’éditeur ne fournit pas de service de rendu hébergé dans cette offre. Sa licence ne couvre pas les éventuels brevets de codecs.
- La page de conditions étiquetée **v5 à venir** ne doit pas être confondue avec les conditions v4 actuelles auxquelles renvoie la FAQ.

### Implication WildLens — conseil

Remotion est pertinent **si** l’apport recherché est un kit de compositions réutilisables, piloté par des données et décliné en deux ratios. Il faut toutefois implémenter explicitement la structure du récit, le storyboard, les compositions, les styles et l’intégration des assets : l’outil ne fournit pas automatiquement ces éléments. Son apport se distingue donc d’un simple assemblage FFmpeg.

### Incertitudes / validations nécessaires

- L’éligibilité précise de WildLens à la Free License n’est pas établie ; elle doit être validée selon la structure juridique, l’effectif et le mode d’exploitation, avec la version de licence applicable au moment de l’usage.
- La compatibilité des médias sources, notamment ProRes, les prérequis système et les performances du poste réel restent à tester.
- La faisabilité des animations et du rendu de huit minutes ne peut pas être déduite des seuls exemples de documentation.

### Sources officielles — consultées le 2026-11-29

- [The fundamentals — Remotion](https://www.remotion.dev/docs/the-fundamentals)
- [CLI — render](https://www.remotion.dev/docs/cli/render)
- [@remotion/renderer](https://www.remotion.dev/docs/renderer)
- [Server-side rendering](https://www.remotion.dev/docs/ssr)
- [Prérequis et documentation](https://www.remotion.dev/docs/)
- [Captions](https://www.remotion.dev/docs/captions)
- [Media / WebCodecs](https://www.remotion.dev/docs/media)
- [License FAQ](https://www.remotion.dev/docs/license/faq)
- [License Terms — page v5 à venir, à ne pas mélanger avec v4](https://www.remotion.dev/docs/license/terms)

## 2. FFmpeg — assemblage, mixage, normalisation et exports

### Faits officiels

- FFmpeg est un convertisseur multimédia généraliste capable de traiter plusieurs entrées et sorties ainsi que des flux audio, vidéo et de sous-titres. L’ordre des options est significatif.
- Le filtre `loudnorm` applique une normalisation EBU R128.
- Le filtre `subtitles` incruste des sous-titres via libass ; le binaire doit avoir été compilé avec `--enable-libass`.
- `xfade` applique une transition entre flux, avec des contraintes de concordance des entrées. Le filtre `concat` permet la concaténation de flux selon ses paramètres documentés.
- FFmpeg est principalement distribué sous LGPL 2.1 ou ultérieure. Des composants optionnels sous GPL 2 ou ultérieure peuvent soumettre l’ensemble à la GPL. Les brevets de codecs et les droits sur les médias constituent des questions distinctes de la licence du logiciel.

### Implication WildLens — conseil

FFmpeg est la brique open-source privilégiée pour l’assemblage déterministe, le mixage voix/musique, la normalisation audio, les déclinaisons de format et l’incrustation de sous-titres. Il peut recevoir des médias produits ailleurs sans imposer un framework React.

### Vérification locale du pilote — 2026-11-29

Le binaire `/opt/homebrew/bin/ffmpeg` est en version 8.1.1. `ffmpeg -h filter=subtitles` et `ffmpeg -h filter=drawtext` renvoient tous deux `Unknown filter` : les filtres de texte habituels ne sont pas disponibles dans ce build Homebrew. Les scènes et les sous-titres sont donc dessinés par Pillow, avec des PNG transparents incrustés par le filtre `overlay`. Les SRT restent également fournis séparément. Ce choix évite une installation parallèle ; il ne démontre pas une supériorité sur libass ou Remotion.

Le premier montage a montré qu'un PNG apporté en une seule frame ne suffit pas à maintenir une légende : les SRT étaient valides alors que les sous-titres n'apparaissaient plus dans le master. Chaque PNG est maintenant bouclé pour la durée de son cue et positionné sur la timeline. Un contrôle compare aussi les pixels du MP4 final et du montage sans légendes au premier, au cue médian et au dernier cue. Ce contrôle de présence n'est pas un OCR et ne valide ni le texte ni la synchronisation. Les mesures et les limites sont consignées dans `JCH_Inbox/03_PROJECTS/02_PHOTO/edition/wildlens/video/edition-01/etat-pilote.md`.

### Autres validations nécessaires

- Les filtres et codecs effectivement disponibles dépendent du binaire installé ; il faut vérifier notamment libass, `loudnorm`, `xfade` et les encodeurs choisis.
- Les réglages exacts doivent être établis sur les vrais masters, en contrôlant synchronisation, niveaux audio, transitions, sous-titres et colorimétrie.
- La licence du build et les droits/brevets applicables aux codecs ou aux médias doivent être évalués séparément.

### Sources officielles — consultées le 2026-11-29

- [Documentation FFmpeg](https://ffmpeg.org/ffmpeg.html)
- [Filtres FFmpeg — `loudnorm`, `subtitles`, `xfade`, `concat`](https://ffmpeg.org/ffmpeg-filters.html)
- [Licence et aspects juridiques](https://ffmpeg.org/legal.html)

## 3. Whisper / faster-whisper — transcription locale et sous-titres

### Faits officiels

- Le code et les poids de Whisper sont publiés sous licence MIT. L’exécution de la version OpenAI repose sur Python/PyTorch et FFmpeg.
- **faster-whisper**, déjà utilisé par `bin/pka-transcript`, est une réimplémentation de Whisper avec CTranslate2. Sa documentation officielle couvre les segments horodatés, les timestamps au niveau du mot, la détection de langue et le filtre VAD. Contrairement à la version OpenAI, elle décode l’audio via PyAV et ne requiert pas le binaire FFmpeg système.
- Whisper prend en charge la reconnaissance vocale multilingue, l’identification de la langue et la traduction vers l’anglais.
- La CLI propose les sorties `txt`, `vtt`, `srt`, `tsv`, `json`, `jsonl` ou `all`. Les horodatages au niveau du mot (`word_timestamps`) sont indiqués comme expérimentaux.
- `initial_prompt` peut fournir du vocabulaire ou des noms propres afin de guider la transcription.
- La model card documente des hallucinations, des répétitions et des performances variables selon les langues et accents. Une évaluation et une relecture humaine sont nécessaires.
- YouTube Studio permet d’importer ses propres fichiers de sous-titres ; YouTube recommande également de vérifier les sous-titres automatiques qu’il génère.

### Implication WildLens — conseil

**faster-whisper via `bin/pka-transcript` est la brique locale privilégiée** pour produire un premier transcript ; la CLI OpenAI Whisper documente directement les sorties SRT/VTT. Les noms d’espèces, lieux et personnes, la segmentation et les timecodes doivent être corrigés avant le rendu et la publication. Un vocabulaire WildLens contrôlé peut guider la transcription, sans dispenser de relecture.

### Incertitudes / validations nécessaires

- La précision sur la voix, la langue, le bruit et le vocabulaire naturaliste réels de WildLens n’a pas été mesurée.
- Les horodatages de mots restent à valider si un sous-titrage animé très précis est envisagé.
- La traduction automatique ne doit pas être assimilée à un doublage français/anglais relu ; la qualité linguistique demande une validation séparée.

### Sources officielles — consultées le 2026-11-29

- [faster-whisper — README officiel](https://raw.githubusercontent.com/SYSTRAN/faster-whisper/master/README.md)
- [Whisper — README officiel](https://raw.githubusercontent.com/openai/whisper/main/README.md)
- [Whisper — options de transcription CLI](https://raw.githubusercontent.com/openai/whisper/main/whisper/transcribe.py)
- [Whisper — model card et limites](https://raw.githubusercontent.com/openai/whisper/main/model-card.md)
- [YouTube — ajouter ses propres sous-titres](https://support.google.com/youtube/answer/2734796?hl=fr)
- [YouTube — vérifier les sous-titres automatiques](https://support.google.com/youtube/answer/6373554?hl=fr)

## 4. ElevenLabs — clonage de voix et provenance

### Faits officiels

- Les clones Instant Voice Clone (IVC) et Professional Voice Clone (PVC) comportent une vérification par voice-captcha. Elle confirme la présence ou la participation du demandeur, **pas formellement la propriété de la voix**. Le créateur reste responsable de l’autorisation d’usage.
- La qualité dépend des échantillons. L’IVC est rapide ; le PVC vise une meilleure consistance avec davantage de données.
- La documentation PVC limite ce type de clone à sa propre voix, même avec le consentement d’un tiers. Un tiers doit créer et vérifier son propre clone, puis le partager.
- Pour l’IVC, ElevenLabs recommande des enregistrements propres, avec un seul locuteur et sans bruit. Les clones ne sont pas exportables comme fichiers autonomes. Les échantillons doivent être conservés : recréer un clone ne reproduit pas exactement le même résultat.
- L’API de provenance du contenu est en bêta. ElevenLabs décrit un filigrane inaudible dans l’audio et la possibilité d’obtenir des détails tels que produit, modèle, date et identifiant de génération — jamais le prompt, le compte ou l’utilisateur.
- La détection ou les détails peuvent être indisponibles sur un audio court ou fortement transformé. La vérification accepte des fichiers de 0,5 seconde à 5 minutes et de 50 Mo maximum ; une vérification humaine reste nécessaire.

### Implication WildLens — conseil

Conserver les consentements et autorisations, les enregistrements sources, les prompts, les identifiants de génération, les masters et l’historique des versions. Le registre doit permettre de relier une voix publiée à son autorisation et à sa génération. Le filigrane est un indice technique de provenance, pas une preuve publique complète de propriété ou de consentement.

### Incertitudes / validations nécessaires

- La persistance et la détectabilité du filigrane après mixage, normalisation et encodage doivent être testées sur les exports réels, et non supposées.
- Les autorisations applicables à chaque voix doivent être établies indépendamment du voice-captcha.
- Les limites de durée de l’API de vérification peuvent imposer de contrôler des extraits plutôt qu’un master complet.

### Sources officielles — consultées le 2026-11-29

- [Voice cloning — concepts et vérification](https://elevenlabs.io/docs/eleven-api/concepts/voice-cloning)
- [Professional Voice Clone d’une autre personne](https://elevenlabs.io/docs/help-center/product/voices/voice-cloning/can-i-create-a-professional-voice-clone-of-someone-elses-voice)
- [Instant Voice Cloning — qualité et conservation des échantillons](https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/instant-voice-cloning)
- [Content Provenance — API bêta et limites](https://elevenlabs.io/docs/eleven-api/concepts/content-provenance)

## 5. YouTube — formats, Shorts, IA, originalité et langues

### Faits officiels

#### Durée et classification Shorts

- Pour une chaîne standard, une vidéo carrée ou verticale mise en ligne depuis le 15 octobre 2024 et durant au plus trois minutes est classée comme Short.
- Un Short de plus d’une minute faisant l’objet d’une revendication Content ID active est bloqué mondialement et n’est pas monétisable.
- Par défaut, un compte peut mettre en ligne des vidéos jusqu’à 15 minutes. Un compte validé est nécessaire au-delà. Un rough-cut d’environ huit minutes reste donc sous la limite par défaut.

#### Encodage et ratios

- YouTube recommande notamment le MP4, H.264 progressif High Profile, AAC-LC ou Opus, un audio à 48 kHz, une fréquence identique à celle de la source et BT.709.
- Le 16:9 est le format standard du lecteur sur ordinateur ; le lecteur s’adapte aux autres ratios.

#### Divulgation des contenus synthétiques

- YouTube exige une divulgation pour certains contenus réalistes générés ou altérés : actes ou paroles fabriqués d’une personne réelle, altération d’un lieu ou événement réel, scène réaliste qui n’a jamais eu lieu, ou musique générée par IA constituant l’essentiel du contenu.
- La divulgation n’est notamment pas requise pour une animation non réaliste, des retouches mineures, une aide au script/titre/miniature/infographie, la création de sous-titres ou **le clonage de sa propre voix pour une voix off ou un doublage**.
- La divulgation n’affecte ni l’audience ni l’éligibilité à la monétisation. YouTube peut ajouter des labels via ses outils, des métadonnées C2PA ou sa détection interne ; des omissions répétées peuvent entraîner des sanctions.

#### Authenticité et contenu réutilisé

- Le 15 juillet 2025, la règle relative au contenu « répétitif » a été renommée règle relative au contenu « non authentique ». Elle exige originalité et authenticité et vise la production de masse générique, répétitive ou manipulatrice.
- Les gabarits sont acceptables seulement si chaque vidéo apporte une valeur créative ou éducative distincte. L’IA générique produite en masse sans perspective propre, ainsi que les diaporamas ou textes défilants avec peu de valeur ou de narration, sont explicitement problématiques.
- La règle distincte « reused content » demande un apport substantiel : commentaire, modification significative ou valeur éducative/divertissante. La permission du créateur original et l’absence de revendication ne suffisent pas à elles seules ; l’examen peut porter sur l’ensemble de la chaîne.
- La lecture de documents que l’on n’a pas créés est citée parmi les contenus non conformes. La page mentionne également comme non monétisables les personas IA dispensant certains conseils santé, juridique, finance ou politique ; ce garde-fou ne concerne le récit nature que si le contenu déborde vers ces domaines.

#### Pistes multilingues

- Les pistes audio multilingues peuvent être ajoutées à des vidéos nouvelles ou existantes et aux Shorts, sous réserve de disposer des fonctionnalités avancées du compte.
- Les miniatures localisées concernent les vidéos long format. Le créateur importe ses propres doublages ; cette fonctionnalité ne les génère pas automatiquement.
- Les pistes doivent avoir une durée approximativement identique. Les sous-titres automatiques sont produits dans la langue de la piste originale.

### Implication WildLens — conseil et application à valider

- **Classification du reel « Stillness » :** son format vertical et sa durée mesurée de 15 secondes respectent les critères de durée et de ratio d'un Short pour une chaîne standard s'il est mis en ligne dans la période couverte. Cette constatation ne vaut ni garantie de diffusion ni validation des autres exports CapCut, dont la durée et le ratio restent à contrôler.
- Des clips abstraits manifestement non réalistes ne semblent pas, à eux seuls, déclencher l’exigence de divulgation. En revanche, une faune, un lieu ou un événement réaliste synthétique, ou une musique IA principale, doit être évalué pour divulgation. Le clonage de sa propre voix pour la narration figure parmi les exemptions explicites.
- Des textes WildLens originaux, une narration propre et un montage substantiel sont des éléments favorables au regard des règles d’authenticité et de contenu réutilisé. Ils ne garantissent jamais la monétisation.
- Les masters d’export peuvent suivre les recommandations officielles d’encodage ; aucun débit particulier n’est déduit de cette recherche.

### Incertitudes / validations nécessaires

- Vérifier la durée et le ratio du reel CapCut, ainsi que toute revendication Content ID active pour les Shorts de plus d’une minute.
- Examiner la divulgation vidéo par vidéo selon le degré de réalisme et la place de la musique IA ; les règles ne peuvent pas être tranchées globalement pour tous les futurs assets.
- L’accès du compte WildLens aux fonctionnalités avancées et aux pistes multilingues n’est pas vérifié.
- La conformité à la monétisation s’apprécie aussi à l’échelle de la chaîne ; aucune architecture de gabarit ne constitue une garantie.

### Sources officielles — consultées le 2026-11-29

- [Comprendre les Shorts de trois minutes](https://support.google.com/youtube/answer/15424877?hl=fr)
- [Mettre en ligne des vidéos de plus de 15 minutes](https://support.google.com/youtube/answer/71673?hl=fr)
- [Paramètres d’encodage recommandés](https://support.google.com/youtube/answer/1722171?hl=fr)
- [Divulguer l’utilisation de contenus modifiés ou synthétiques](https://support.google.com/youtube/answer/14328491?hl=fr)
- [Contenu non authentique, contenu réutilisé et monétisation](https://support.google.com/youtube/answer/1311392?hl=fr)
- [Ajouter des pistes audio multilingues](https://support.google.com/youtube/answer/13338784?hl=fr)

## 6. Instagram / Meta — originalité, recommandations et labels IA

### Faits officiels

- L’article Instagram du 30 avril 2026 définit l’original comme un contenu entièrement créé soi-même ou reflétant une perspective unique. Des modifications substantielles peuvent compter si elles enrichissent réellement le contenu ; une bordure, un watermark, des sous-titres ou un crédit seuls ne suffisent pas.
- Meta indique privilégier l’original face aux reposts identiques dans les recommandations. Une nouvelle narration ou un remix substantiel figure parmi les modifications significatives. L’éligibilité dépend aussi des règles de recommandation et de l’absence de watermarks visibles ; Account Status permet de comprendre ou contester certaines inéligibilités. Ces principes proviennent aussi d’un article de 2024, dont d’éventuels anciens seuils chiffrés ne sont pas repris ici.
- Dans un conseil créateur officiel du 26 février 2025, Instagram cite le temps de visionnage, la rétention, les partages, les likes et commentaires comme signaux, recommande une accroche dans les trois premières secondes et invite à suivre le taux de vue. Il s’agit de conseils, non d’une garantie de diffusion.
- Le hub **Best Practices** du tableau de bord professionnel couvre création, engagement, portée, monétisation et règles ; les conseils courants doivent être vérifiés dans l’application.
- Meta exige un label pour une vidéo photoréaliste ou un audio réaliste généré ou altéré numériquement, y compris par IA, et prévoit des sanctions possibles en cas d’omission. Cette page d’aide a refusé la lecture directe : le fait provient d’un extrait officiel indexé.
- Meta utilise des labels « AI Info » depuis mai 2024, déclenchés notamment par des indicateurs standards et l’auto-déclaration. Cette page de transparence a également été consultée via la recherche après refus d’accès direct.

### Implication WildLens — conseil

Prévoir un master propre sans watermark et un apport éditorial réel : texte, narration, commentaire ou transformation substantielle. Évaluer un label « AI Info » lorsque la narration synthétique est réaliste ou qu’une vidéo photoréaliste est générée/altérée. Suivre les conseils de rétention comme des indications éditoriales à mesurer, sans promesse de portée ni de monétisation.

### Incertitudes / validations nécessaires

- Vérifier les recommandations et l’éligibilité courantes dans Best Practices et Account Status du compte réel.
- La qualification d’originalité et l’exigence d’un label se font au cas par cas ; un crédit ou des sous-titres ne remplacent pas la création propre.
- Plusieurs pages officielles n’ont pas pu être lues directement lors de cette recherche. Leur formulation intégrale et leur état courant doivent être revérifiés si une décision sensible en dépend.

### Sources officielles — consultées le 2026-11-29

- [Instagram — Rewarding original creators](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram)
- [Meta — originalité et recommandations, page officielle en espagnol](https://about.fb.com/ltam/news/2024/05/ayudando-a-los-creadores-a-encontrar-nuevas-audiencias/)
- [Instagram — Helping creators of all sizes break through](https://creators.instagram.com/blog/helping-creators-of-all-sizes-break-through)
- [Meta — Best Practices education hub](https://about.fb.com/news/2024/10/best-practices-education-hub-creators-instagram/)
- [Instagram — divulgation des contenus photoréalistes ou audio réalistes](https://help.instagram.com/761121959519495?cms_platform=android-app&helpref=platform_switcher&locale=en_US)
- [Meta Transparency — Labeling AI Content](https://transparency.meta.com/governance/tracking-impact/labeling-ai-content)

## 7. Animation abstraite — Wan2.2 ou Runway

Deux options seulement sont comparées ici, comme solutions de génération de plans abstraits. Elles ne sont pas présentées comme des moteurs déterministes de huit minutes.

### Option A — Wan2.2, open-source expérimental

#### Faits officiels

- Wan2.2 est publié sous Apache 2.0.
- Le modèle TI2V-5B prend en charge le texte-vers-vidéo et l’image-vers-vidéo. La documentation annonce 720p à 24 fps, avec les dimensions 1280 × 704 ou 704 × 1280.
- Elle indique au moins 24 Go de VRAM et donne une RTX 4090 en exemple. L’éditeur annonce une génération de cinq secondes en moins de neuf minutes sur un GPU grand public.

#### Implication WildLens — conseil

Wan2.2 est l’option open-source à envisager pour des plans abstraits **uniquement si un environnement GPU compatible est disponible et validé**. Son intérêt est le contrôle local et la licence Apache 2.0, pas une promesse de simplicité ou de rapidité sur le poste actuel.

#### Incertitudes / validations nécessaires

- Aucune preuve de compatibilité ou de performance sur le Mac M5 n’a été établie par cette recherche.
- Le chiffre de temps de génération est une affirmation de l’éditeur dans sa configuration, non un résultat reproduit pour WildLens.
- Qualité, continuité visuelle, cohérence entre plans et ressources nécessaires restent à mesurer sur de vrais prompts et masters.

#### Sources officielles — consultées le 2026-11-29

- [Wan2.2 — dépôt et documentation](https://raw.githubusercontent.com/Wan-Video/Wan2.2/main/README.md)
- [Wan2.2 — licence Apache 2.0](https://raw.githubusercontent.com/Wan-Video/Wan2.2/main/LICENSE.txt)

### Option B — Runway Gen-4.5, hébergé

#### Faits officiels

- Gen-4.5 prend en charge le texte-vers-vidéo et l’image-vers-vidéo, pour des plans de deux à dix secondes, en 720p, à 24 ou 25 fps et en ratios horizontal ou vertical.
- Runway indique que l’utilisateur conserve des droits d’usage commercial sur ses créations, y compris pour YouTube monétisé et Reels. Cela ne couvre ni les droits sur les entrées tierces ni les règles d’originalité des plateformes.
- La page Gen-4.5 a refusé la lecture directe ; son texte officiel a été récupéré avec `bin/pka-search --fetch`.

#### Implication WildLens — conseil

Runway est l’alternative hébergée pragmatique puisque WildLens l’utilise déjà. Il faut traiter chaque sortie comme un plan à sélectionner, contrôler et monter, et non comme la génération automatique d’un film complet. Les droits d’usage annoncés ne dispensent ni de vérifier les entrées ni de respecter les politiques de divulgation et d’authenticité.

#### Incertitudes / validations nécessaires

- Les résultats concrets, le degré de réalisme, les artefacts et la cohérence visuelle doivent être contrôlés plan par plan.
- Les droits sur les images ou autres entrées tierces restent à établir séparément.
- La lecture indirecte de la documentation Gen-4.5 limite l’exhaustivité du relevé ; aucune donnée de prix ou de crédits n’est retenue.

#### Sources officielles — consultées le 2026-11-29

- [Runway — Creating with Gen-4.5](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5)
- [Runway — Usage rights](https://help.runwayml.com/hc/en-us/articles/18927776141715-Usage-rights)

## 8. NotebookLM / Gemini Notebook — reformulation à partir des sources

### Faits officiels

- Les pages d’aide consultées sous les URL NotebookLM s’intitulent désormais **« Gemini Notebook »** en français. Cette constatation ne permet pas d’affirmer un rebranding universel du produit.
- Les fichiers `.pptx` sont acceptés comme sources.
- Le résumé vidéo est produit à partir des sources, avec voix et visuels IA pouvant contenir des erreurs ou problèmes audio.
- Les formats proposés sont Cinématique, Explicatif et Court (environ 60 secondes). Au moment de la consultation, Cinématique est disponible seulement en anglais ; le français Europe/Canada est disponible pour Explicatif et Court.
- Des styles visuels et des notes du producteur peuvent être révisés avant le rendu. Une fois la génération lancée, ces éléments ne sont plus modifiables. La génération peut dépasser 30 minutes et la vidéo est téléchargeable.
- Les présentations générées permettent de réviser le plan et les diapositives, puis d’exporter en PDF ou PPTX ; des inexactitudes restent possibles.

### Implication WildLens — conseil

Cette brique apporte une **reformulation sourcée et un prototype visuel**, pas une conversion fidèle du diaporama ni un montage image par image. Elle peut servir à explorer une explication à partir de documents WildLens, à condition de vérifier le fond, la langue, la voix et les visuels avant tout usage.

### Incertitudes / validations nécessaires

- La fidélité factuelle, la qualité audio et la pertinence des visuels doivent être relues sur un vrai notebook.
- Les langues et formats disponibles peuvent dépendre du compte et évoluer ; les disponibilités ci-dessus sont celles de la documentation consultée.
- Le téléchargement ne garantit pas que le résultat soit adapté au montage, aux deux ratios ou aux exigences d’originalité de WildLens.

### Sources officielles — consultées le 2026-11-29

- [Gemini Notebook / NotebookLM — ajouter des sources, dont PPTX](https://support.google.com/notebooklm/answer/16215270?hl=fr)
- [Gemini Notebook / NotebookLM — résumés vidéo](https://support.google.com/notebooklm/answer/16454555?hl=fr)
- [Gemini Notebook / NotebookLM — présentations générées](https://support.google.com/notebooklm/answer/16757456?hl=fr)

## 9. PowerPoint — export vidéo d’un diaporama

### Faits officiels

- Sur PowerPoint Microsoft 365 pour Mac ou une version plus récente, une présentation peut être exportée en MP4, avec choix de compression/qualité et utilisation des minutages/narrations enregistrés ou d’une durée fixe par diapositive.
- **Limite Mac importante :** les audios enregistrés dans le diaporama sont lus à l’export, mais les autres médias incorporés ne sont pas lus dans la vidéo exportée.
- La documentation Windows décrit l’export MPEG-4 ou WMV avec narrations, animations et transitions ; les anciens médias, macros et contrôles OLE sont exclus.

### Implication WildLens — conseil

PowerPoint est privilégié lorsque la priorité est une conversion fidèle et déterministe d’un deck simple avec animations ou narration compatibles. Ce n’est pas une brique open-source. Sur Mac, la limitation des médias incorporés impose de vérifier le fichier obtenu plutôt que de considérer l’export comme fidèle par défaut.

### Incertitudes / validations nécessaires

- Un essai réel sur la version Mac utilisée est indispensable pour les médias, polices, animations, transitions, minutages et narrations.
- La présence de médias incorporés peut imposer de les traiter séparément dans le montage ; cela reste à établir à partir du deck réel.
- Les possibilités diffèrent entre Mac et Windows : les comportements documentés pour l’un ne doivent pas être transposés à l’autre.

### Sources officielles — consultées le 2026-11-29

- [Microsoft — exporter une présentation PowerPoint pour Mac dans un autre format](https://support.microsoft.com/fr-fr/powerpoint/export-your-powerpoint-for-mac-presentation-as-a-different-file-format)
- [Microsoft — transformer une présentation en vidéo sous Windows](https://support.microsoft.com/fr-fr/office/transformer-votre-présentation-en-vidéo-c140551f-cb37-4818-b5d4-3e30815c3e83)

## Matrice de choix documentaire

Cette matrice résume les options mises en évidence par les sources ; elle ne constitue pas une stratégie de production.

| Brique | Option privilégiée | Alternative | Pourquoi | Source |
|---|---|---|---|---|
| Assemblage et exports | FFmpeg | Remotion si compositions React utiles | Socle open-source déterministe pour montage, mixage, normalisation et sous-titres | [FFmpeg](https://ffmpeg.org/ffmpeg.html) |
| Transcription | faster-whisper, déjà intégré | OpenAI Whisper ou sous-titres YouTube relus | Transcription locale et timestamps ; exports SRT/VTT via Whisper ; relecture obligatoire | [faster-whisper](https://raw.githubusercontent.com/SYSTRAN/faster-whisper/master/README.md) · [Whisper](https://raw.githubusercontent.com/openai/whisper/main/README.md) |
| Habillage programmable | Remotion, sous réserve de licence | FFmpeg seul | Compositions réutilisables et multi-ratios, mais développement nécessaire et licence non OSI | [Remotion — licence](https://www.remotion.dev/docs/license/faq) |
| Diaporama simple | Export PowerPoint testé | Gemini Notebook pour reformuler | Fidélité du deck sous réserve des limites Mac | [Microsoft](https://support.microsoft.com/fr-fr/powerpoint/export-your-powerpoint-for-mac-presentation-as-a-different-file-format) |
| Reformulation de sources | Gemini Notebook | PowerPoint pour fidélité au deck | Prototype généré depuis les sources, avec contrôle humain | [Google](https://support.google.com/notebooklm/answer/16454555?hl=fr) |
| Plans abstraits | Runway, déjà utilisé et hébergé | Wan2.2 si GPU compatible | Plans courts à contrôler ; Wan est open-source mais non validé sur Mac M5 | [Runway](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5) · [Wan2.2](https://raw.githubusercontent.com/Wan-Video/Wan2.2/main/README.md) |
| Voix synthétique | ElevenLabs avec registre de droits et provenance | Voix humaine enregistrée | Consentement, maîtrise des sources et traçabilité restent nécessaires | [ElevenLabs](https://elevenlabs.io/docs/eleven-api/concepts/voice-cloning) |
| Publication YouTube | Masters conformes et examen IA au cas par cas | Pistes multilingues si le compte y a accès | Encodage documenté ; originalité et divulgation ne sont pas automatiques | [YouTube — IA](https://support.google.com/youtube/answer/14328491?hl=fr) |
| Publication Instagram | Master propre avec apport éditorial substantiel | Remix réellement enrichi | Originalité et label IA selon le contenu, sans promesse de portée | [Instagram](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram) |

## Voir aussi

- [[strategie-creation-video]]
