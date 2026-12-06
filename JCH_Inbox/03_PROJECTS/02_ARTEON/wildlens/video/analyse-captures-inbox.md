# Annexe — lecture critique de 27 captures Instagram

> **Suite (48 captures, 2026-12-01) :** voir `analyse-captures-inbox-suite.md` — les captures restées en `00_INBOX/` après ce premier lot.

## Objet et méthode

Cette annexe décrit le contenu réellement lisible de 27 captures : `IMG_1040.jpeg` à `IMG_1049.jpeg` dans `JCH_Inbox/00_INBOX/`, puis `IMG_5595.jpeg` à `IMG_5611.jpeg` dans `JCH_Inbox/00_INBOX/NOTES/`. Elle en tire des pistes éditoriales pour [[WildLens]], sans constituer une stratégie globale de création vidéo ni une validation technique des outils cités.

- Inspection visuelle directe des images, sans recherche web ni vérification externe.
- Le corpus est essentiellement composé de captures Instagram. Aucun tutoriel YouTube réellement identifiable n'y apparaît : la catégorie `YOUTUBE` n'est donc pas artificiellement remplie. La présence de vidéos YouTube ou de compteurs dans une publication ne suffirait d'ailleurs pas à établir une méthode.
- « Utile pour WildLens » signifie **piste à examiner ou à tester**, jamais recommandation validée.
- Pour chaque capture, le niveau de preuve distingue la transcription de ce qui est visible de la fiabilité des promesses du créateur. Les noms de versions, capacités annoncées, étoiles GitHub, compteurs et conseils marketing sont rapportés comme **capture seule — affirmation de créateur, non vérifiée**.
- Les infographies `@openailearning` portent souvent aussi le crédit « Created by shailesh, Founder of Beginnersblog.org ». Ce compte Instagram n'est donc pas traité comme une source technique primaire.

## Inventaire — série IMG_1040 à IMG_1049

### IMG_1040.jpeg

- **Compte/source visible :** Instagram `@openailearning`, « How To Create Motion Design Videos Using Claude ».
- **Sujet :** procédure de création de motion design avec Claude Code : préparer les assets, écrire le brief et la timeline, construire les scènes, ajouter la voix et les sous-titres, contrôler puis exporter en MP4.
- **Outils cités :** Claude Code, Node.js v22+, FFmpeg, Remotion/React ; Hyperframes et HTML/CSS comme voie alternative.
- **Idées utiles pour WildLens :** constituer un manifeste des photos, cartes, sons, polices et références avec leurs liens ; préciser public, durée, format, style et appel à l'action ; travailler scène par scène ; vérifier recadrages, chevauchements, lisibilité et synchronisation ; conserver un gabarit réutilisable. Remotion et FFmpeg sont des pistes pour animer des documents réels, du texte, des cartes et des données — pas pour fabriquer des animaux.
- **Catégorie :** `FILMMAKING`.
- **Niveau de preuve :** procédure directement lisible ; compatibilité des outils et Node.js v22+ : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_1041.jpeg

- **Compte/source visible :** Instagram `@openailearning`, « AI Agents vs Agentic AI ».
- **Sujet :** comparaison entre agents IA et IA agentique, avec distinctions entre modèles, outils, orchestration, mémoire et actions.
- **Outils cités :** GPT, Claude, Gemini, OpenAI Agents SDK, Claude Agent SDK, LangChain, LangGraph, CrewAI, Microsoft Agent Framework, n8n ; API, fichiers, recherche, web et bases de données.
- **Idées utiles pour WildLens :** seulement des principes secondaires : commencer par un flux simple, garder une validation humaine, mesurer coût et fiabilité avant d'automatiser. Aucun apport direct au récit ou à l'image naturaliste.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** schéma conceptuel directement lisible ; taxonomie et capacités attribuées aux outils : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_1042.jpeg

- **Compte/source visible :** Instagram `@openailearning`, « 12 Claude Animation Skills ».
- **Sujet :** douze habillages ou modes d'animation présentés comme des skills Claude.
- **Outils cités :** `/hologram`, `/ink-doodle`, `/deep-time`, `/blue-grid`, `/neon-silhouette`, `/pov-doodle`, `/map-route`, `/headline`, `/ink-wash`, `/teardown`, `/paper-desk`, `/stat-chart`.
- **Idées utiles pour WildLens :** `/deep-time` pour des dates vérifiées, `/map-route` avec des coordonnées réelles, `/headline` à partir d'un extrait sourcé, `/paper-desk` pour des notes sourcées, `/stat-chart` avec de vraies valeurs CSV et `/blue-grid` pour un schéma étiqueté. Écarter les habillages gadgets et toute interpolation visuelle de faune.
- **Catégorie :** `FILMMAKING`.
- **Niveau de preuve :** noms et usages suggérés lisibles ; existence, installation et comportement effectif des skills : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_1043.jpeg

- **Compte/source visible :** Instagram `@openailearning`, « 10 Claude Skills That Go Beyond Writing and Coding ».
- **Sujet :** liste de skills ou dépôts présentés comme utiles au-delà de l'écriture et du code.
- **Outils cités :** Remotion Agent Skills (`remotion-dev/skills`), UI UX Pro Max, Diagram Design (`cathrynlavery/diagram-design`), Anthropic Skills, Hyperframes (`heygen-com/hyperframes`), Marketing Skills, Superpowers, Humanizer, Obsidian Skills, Scientific Agent Skills.
- **Idées utiles pour WildLens :** examiner Remotion ou Hyperframes pour le motion design, Diagram Design pour les schémas, Scientific Agent Skills pour le traitement contrôlé de sources scientifiques et Obsidian Skills pour la consolidation documentaire. Ne retenir qu'un seul pipeline d'animation après un pilote.
- **Catégorie :** `CONSOLIDATION_DU_SAVOIR` ; retombée possible en `FILMMAKING`.
- **Niveau de preuve :** liste directement lisible ; propriétés des dépôts, étoiles affichées et bénéfices annoncés : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_1044.jpeg

- **Compte/source visible :** Instagram `@openailearning`, « 8 GitHub repositories… content with AI ».
- **Sujet :** liste de dépôts pour veille, collecte, recherche, transcription, découpe et publication de contenus.
- **Outils cités :** `dgtlmoon/changedetection.io`, `DIYgod/RSSHub`, `unclecode/crawl4ai`, `assafelovic/gpt-researcher`, `danielmiessler/Fabric`, `m-bain/whisperX`, `artbyjazi/autoclip`, `gitroomhq/postiz-app`.
- **Idées utiles pour WildLens :** WhisperX pour tester transcription, timestamps et diarisation d'une matière parlée ; AutoClip pour étudier, seulement après création d'un master long, la découpe en extraits verticaux et le sous-titrage ; Postiz plus tard pour la diffusion si un besoin apparaît. changedetection.io et RSSHub relèvent de la veille, pas du cœur vidéo. Fabric et les outils de recherche ne dispensent ni de lire les sources ni de vérifier les droits.
- **Catégorie :** `CONSOLIDATION_DU_SAVOIR`, avec usages transversaux pour YouTube et Instagram dans le texte de la capture, sans qu'elle constitue un tutoriel pour ces plateformes.
- **Niveau de preuve :** noms de dépôts et usages allégués lisibles ; étoiles, performances, transcription, diarisation et automatisation : **capture seule — affirmation de créateur, non vérifiée**. La capture reconnaît elle-même que sources, permissions et configuration doivent être vérifiées.

### IMG_1045.jpeg

- **Compte/source visible :** Instagram `@openailearning`, « 11 AI Tools for AI Filmmaking ».
- **Sujet :** panorama d'outils de génération d'images et de vidéos, de voix et de finition.
- **Outils cités :** InVideo AI Agent, Seedream 5.5, Midjourney, OpenArt Worlds, Google Flow, Seedance 2.5, Kling AI, Runway, LTX 2.5, ElevenLabs, DaVinci Resolve.
- **Idées utiles pour WildLens :** DaVinci Resolve pour le montage, l'étalonnage, le mixage et la livraison ; ElevenLabs uniquement pour une narration ou un doublage explicitement contrôlé. Les générateurs d'images et de vidéos ne doivent pas fabriquer la faune, son comportement ou son habitat dans un récit documentaire.
- **Catégorie :** `FILMMAKING`.
- **Niveau de preuve :** liste et positionnements lisibles ; noms de versions, fonctions et qualité annoncée : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_1046.jpeg

- **Compte/source visible :** Instagram `@openailearning`, infographie « AI FILMMAKING » en huit blocs.
- **Sujet :** méthode de fabrication : histoire d'abord, stack stable, bible de références, prompts de plans structurés, travail plan par plan, grammaire cinéma, pipeline complet et erreurs de débutant.
- **Outils et références cités :** Pixar in a Box, Disney Animation, Walter Murch, Google DeepMind Veo, Runway, StudioBinder ; premise, beat sheet, references, storyboard, animatic, keyframes, motion tests, rough cut, sound+finish et final QC.
- **Idées utiles pour WildLens :** très forte transposition méthodologique : règle des 180°, raccords d'action, direction, regards, accessoires et lumière ; soin du son et du montage ; une seule variable modifiée à la fois. Remplacer les étapes de « génération » par sélection, organisation et mise en mouvement de documents réels. Conserver brief, storyboard, animatic, montage brut, finition sonore et contrôle final.
- **Catégorie :** `FILMMAKING`.
- **Niveau de preuve :** principes et pipeline directement lisibles ; efficacité des outils et autorité implicite des références : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_1047.jpeg

- **Compte/source visible :** Instagram `@openailearning`, « AI Performance-Guided Filmmaking Tools ».
- **Sujet :** transfert de jeu ou de mouvement et modification de plans filmés.
- **Outils cités :** Runway Act Two, Kling Motion Control, Luma Ray3 Modify, Runway Aleph 2.0, Autodesk Flow Studio.
- **Idées utiles pour WildLens :** surtout un repérage des risques. Ne pas employer ces transformations pour altérer une espèce, un comportement, un décor ou un événement documentaire. La capture rappelle utilement qu'une capacité documentée ne garantit pas la qualité, qu'une forte transformation peut réduire la fidélité et que mains, occlusions et mouvements rapides doivent être contrôlés sur son propre plan.
- **Catégorie :** `FILMMAKING`.
- **Niveau de preuve :** fonctions et réserves affichées lisibles ; capacités réelles, versions et fidélité : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_1048.jpeg

- **Compte/source visible :** Instagram `@openailearning`, « Best AI Tools for Building AI Agents ».
- **Sujet :** panorama d'outils de construction et d'orchestration d'agents.
- **Outils cités :** n8n, Make, Zapier, Dify, LangGraph, OpenAI Agents SDK, CrewAI, Pydantic AI, LlamaIndex, Claude Agent SDK, Mastra, Google ADK, Microsoft Agent Framework.
- **Idées utiles pour WildLens :** aucune nécessité de déployer cette pile. Si une automatisation devient utile, conserver permissions minimales, validations, journaux, approbation humaine, tests réalistes et suivi de la sécurité et des coûts.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** noms d'outils lisibles ; classement « best », fonctions et avantages comparés : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_1049.jpeg

- **Compte/source visible :** Instagram `@openailearning`, « 10 Powerful GitHub Agent Skills ».
- **Sujet :** liste de skills pour tableurs, navigateur, recherche, animation, développement et interfaces.
- **Outils cités :** XLSX, MCP Builder, Find Skills, Browser-to-API, Firecrawl Build Search, Remotion Best Practices, Next Cache Components Adoption, Safe SQL Execution, React Hook Form, Studio UI Patterns.
- **Idées utiles pour WildLens :** seule la piste Remotion Best Practices rejoint directement le pilote motion design. Le reste ne doit pas devenir une pile technique à installer par simple accumulation.
- **Catégorie :** `HORS_SUJET`, sauf la mention isolée de Remotion, à rapprocher de `IMG_1040` et `IMG_1043`.
- **Niveau de preuve :** liste directement lisible ; puissance alléguée, qualité des skills et éventuels compteurs : **capture seule — affirmation de créateur, non vérifiée**.

## Inventaire — série IMG_5595 à IMG_5611

### IMG_5595.jpeg

- **Compte/source visible :** Instagram `@callme.wisdomhunter`, carrousel daté du 5 novembre ; pages « 1/ Mind Reader Protocol » et « 2/ 80/20 Hack to Get Good Stupid Fast ».
- **Sujet :** prompts d'analyse de communication, pensée, décisions et angles morts, puis cadrage d'un apprentissage par priorisation 80/20.
- **Outils cités :** aucun outil nommé clairement ; il s'agit de prompts destinés à une IA.
- **Idées utiles pour WildLens :** utiliser éventuellement le premier prompt comme revue critique de formulation et le second comme cadrage d'apprentissage. Ni diagnostic psychologique ni preuve de l'efficacité du ratio 80/20.
- **Catégorie :** `CONSOLIDATION_DU_SAVOIR`.
- **Niveau de preuve :** formulations directement lisibles ; lecture des pensées, angles morts et promesse 80/20 : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5596.jpeg

- **Compte/source visible :** même carrousel `@callme.wisdomhunter` ; « 3/ Extreme Devil's Advocate » et « 4/ Deep Psychology Decoder ».
- **Sujet :** contradiction volontairement forte d'une idée et interprétation psychologique présentée comme profonde.
- **Outils cités :** prompts d'IA, sans produit clairement identifié.
- **Idées utiles pour WildLens :** la contradiction structurée peut challenger un storyboard : preuve manquante, causalité fragile, alternative explicative, contre-exemple. Écarter toute prétention à lire l'inconscient ou à détecter des biais comme le ferait un diagnostic fiable.
- **Catégorie :** `CONSOLIDATION_DU_SAVOIR`.
- **Niveau de preuve :** structure des prompts lisible ; interprétations psychologiques et détection de biais : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5597.jpeg

- **Compte/source visible :** même carrousel `@callme.wisdomhunter` ; « 5/ Wisdom Extraction Tool », « 6/ Competitive Framework » et « 7/ Reality Distortion Generator », avec exemple Steve Jobs.
- **Sujet :** extraction de principes, analyse compétitive et reformulation ambitieuse d'une vision.
- **Outils cités :** prompts d'IA ; Steve Jobs apparaît comme exemple, non comme source ou validation.
- **Idées utiles pour WildLens :** seule la distillation d'un sujet déjà documenté est réutilisable, avec renvoi aux sources et séparation entre faits, interprétation et narration. Ne pas inventer de « profondes vérités » sur une espèce ni reprendre la rhétorique de distortion de la réalité.
- **Catégorie :** `CONSOLIDATION_DU_SAVOIR`.
- **Niveau de preuve :** titres et instructions lisibles ; sagesse extraite, comparaison compétitive et exemple Steve Jobs : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5598.jpeg

- **Compte/source visible :** même carrousel `@callme.wisdomhunter` ; « 8/ Expert Panel Simulator », « 9/ Contrarian Position Builder » et « 10/ Pattern Interruption ».
- **Sujet :** simulation d'experts, construction d'une position contraire et interruption d'un raisonnement habituel.
- **Outils cités :** prompts d'IA, sans outil spécifique clairement identifié.
- **Idées utiles pour WildLens :** organiser une revue multi-angle ou contradictoire d'un script, puis faire trancher les points factuels par de vraies sources et de vrais spécialistes. Un panel simulé ne doit jamais être crédité comme avis naturaliste.
- **Catégorie :** `CONSOLIDATION_DU_SAVOIR`.
- **Niveau de preuve :** instructions directement lisibles ; expertise simulée et efficacité des méthodes : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5599.jpeg

- **Compte/source visible :** Instagram `@callme.wisdomhunter`, autre carrousel ; « 2. Find My Most Profitable Income Idea ».
- **Sujet :** prompt demandant cinq activités en ligne récurrentes, avec audience, problème, coût, modèle, concurrence, premiers pas et potentiel.
- **Outils cités :** prompt d'IA, sans outil précis.
- **Idées utiles pour WildLens :** aucune directe pour la création naturaliste. Une analyse générée par IA ne démontre ni rentabilité ni demande réelle.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** structure du prompt lisible ; profit, revenus récurrents et potentiel commercial : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5600.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 3. Create a Digital Product That Sells Automatically ».
- **Sujet :** conception d'un produit numérique : format, plan, prix, offre, page de vente, aimant à prospects, emails, paiement et travail manuel minimal.
- **Outils cités :** prompt d'IA ; aucun logiciel précis nécessaire à la présente analyse.
- **Idées utiles pour WildLens :** aucune pour le fond vidéo. La promesse d'automatisation des ventes n'est pas un enseignement de création de contenu.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** liste d'éléments commerciaux lisible ; ventes automatiques et travail minimal : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5601.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 4. Automate My Online Business With AI ».
- **Sujet :** automatisation de création, prospects, suivi clients, ventes, paiement, livraison et maintenance.
- **Outils cités :** IA et outils « abordables » demandés par le prompt, sans choix vérifiable dans la capture.
- **Idées utiles pour WildLens :** aucune application directe ; ne pas confondre automatisation commerciale et pipeline de production documentaire.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** thème et instructions lisibles ; automatisation intégrale, coût abordable et maintenance minimale : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5602.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 5. Build My 90-Day Passive Income Action Plan ».
- **Sujet :** plan de 90 jours fondé sur budget, temps, jalons hebdomadaires, produit, audience, marketing, automatisation, ventes et scénarios de revenus.
- **Outils cités :** prompt d'IA, sans outil spécifique.
- **Idées utiles pour WildLens :** aucune à retenir comme plan économique. La réserve « without assuming guaranteed earnings » ne valide pas les scénarios proposés.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** structure du prompt lisible ; revenu passif, calendrier et scénarios financiers : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5603.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 1. Build My Passive Income System », page 2/7.
- **Sujet :** compétences, budget, temps, produits numériques, IA, affiliation et plan de 30 jours.
- **Outils cités :** IA et affiliation comme moyens génériques, sans outil logiciel précis.
- **Idées utiles pour WildLens :** aucune directe. L'inventaire des compétences et du temps peut être une pratique générale, mais cette capture n'apporte pas de méthode vidéo.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** rubriques lisibles ; système de revenu passif et plan de 30 jours : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5604.jpeg

- **Compte/source visible :** même compte `@callme.wisdomhunter` ; « Find My Most Profitable Income Idea », page 3/7.
- **Sujet :** même contenu que `IMG_5599` : idée d'activité en ligne récurrente et critères commerciaux associés.
- **Outils cités :** prompt d'IA, sans outil précis.
- **Idées utiles pour WildLens :** aucune nouvelle idée ; conserver une seule occurrence dans le corpus de travail et marquer celle-ci comme doublon.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** doublon visuel de contenu établi avec `IMG_5599` ; promesses de profit : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5605.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 1. Profitable Ideas From Your Skill ».
- **Sujet :** quinze produits de « passive income » fondés sur une compétence, avec niveau, audience, acheteur, problème, difficulté, lancement, plateforme et classement des gains.
- **Outils cités :** prompt d'IA, sans logiciel spécifique clairement établi.
- **Idées utiles pour WildLens :** aucune pour le récit naturaliste. Un classement de facilité ou de potentiel généré par IA n'est pas une étude de marché.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** structure du prompt lisible ; quinze idées, profits et classement de potentiel : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5606.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 2. Products for Beginners ».
- **Sujet :** dix produits numériques pour débutants, avec format, prix, étapes et raison d'achat.
- **Outils cités :** Google Docs, Canva, Notion et spreadsheets.
- **Idées utiles pour WildLens :** Canva est cité, mais la capture n'apporte aucun tutoriel vidéo ni démonstration pertinente pour la chaîne. Ne pas transformer sa présence en recommandation de production.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** noms d'outils et structure lisibles ; simplicité pour débutants, prix et achats attendus : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5607.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 3. Product Ladder ».
- **Sujet :** gamme d'offres low-ticket, mid-ticket, premium et récurrente, avec prix, livraison, acheteur et passage au niveau supérieur.
- **Outils cités :** prompt d'IA, sans outil logiciel précis.
- **Idées utiles pour WildLens :** aucune pour la production ou la consolidation du savoir naturaliste.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** structure commerciale lisible ; prix, progression client et récurrence : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5608.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 4. Launch in 7 Days ».
- **Sujet :** création d'un produit passif, sept idées et plan quotidien intégrant outils, prix, difficulté, vitesse et premières ventes.
- **Outils cités :** prompt d'IA ; les outils à choisir sont demandés, non démontrés.
- **Idées utiles pour WildLens :** aucune méthode directement transférable à la vidéo ; un plan commercial de sept jours ne doit pas dicter un calendrier de vérification naturaliste.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** titre et étapes demandés lisibles ; lancement en sept jours et premières ventes : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5609.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 5. A Sellable Mini-Course », sous-titre approximativement « Your knowledge in 5 modules, without paying for ads ».
- **Sujet :** prompt se présentant comme un designer pédagogique chargé de structurer un mini-cours en cinq modules et de trouver des acheteurs sans publicité payante. Le corps central est volontairement flou dans la capture.
- **Outils cités :** IA/design pédagogique générique ; petits détails illisibles, donc non transcrits.
- **Idées utiles pour WildLens :** seule l'idée générique de modulariser un savoir existant pourrait inspirer l'organisation interne des connaissances ; cette capture ne fournit pas de méthode vidéo exploitable dans le détail.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** titre et intention générale partiellement lisibles, corps flou ; vente, cinq modules et acquisition sans publicité : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5610.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 6. Validate Before Creating ».
- **Sujet :** notation de dix idées selon demande, urgence, facilité, unicité et probabilité d'achat, puis sélection de trois idées à revenus rapides.
- **Outils cités :** prompt d'IA, sans outil précis.
- **Idées utiles pour WildLens :** transposer uniquement le principe de validation préalable d'un sujet auprès de sources et de personnes réelles. Des scores produits par IA ne constituent pas des données de marché ni une validation scientifique.
- **Catégorie :** `HORS_SUJET`.
- **Niveau de preuve :** critères directement lisibles ; scores de demande, achat et revenus rapides : **capture seule — affirmation de créateur, non vérifiée**.

### IMG_5611.jpeg

- **Compte/source visible :** même série `@callme.wisdomhunter` ; « 7. What You Already Know ».
- **Sujet :** inventaire de tâches répétées, explications fréquentes, outils, erreurs évitées et méthodes, puis génération de dix produits passifs.
- **Outils cités :** prompt d'IA, sans outil spécifique.
- **Idées utiles pour WildLens :** conserver seulement l'inventaire du savoir déjà présent dans les numéros WildLens : sujets récurrents, explications à réutiliser, erreurs à éviter et méthodes documentées. Écarter l'objectif de produit passif.
- **Catégorie :** `HORS_SUJET`, avec une unique pratique secondaire transférable à la `CONSOLIDATION_DU_SAVOIR`.
- **Niveau de preuve :** liste d'inventaire lisible ; nombre et rentabilité des produits proposés : **capture seule — affirmation de créateur, non vérifiée**.

## Synthèse des patterns et doublons

- **Deux corpus très homogènes.** `IMG_1040` à `IMG_1049` proviennent d'`@openailearning` et accumulent surtout des listes d'outils. `IMG_5595` à `IMG_5611` proviennent d'`@callme.wisdomhunter` et mélangent prompts de développement personnel puis monétisation.
- **Doublon certain :** `IMG_5599` et `IMG_5604` présentent le même contenu « Find My Most Profitable Income Idea ». Le bloc `IMG_5599`–`IMG_5611` est par ailleurs quasi redondant autour du revenu passif et des produits numériques.
- **Répétitions d'outils :** Remotion apparaît dans `IMG_1040`, `IMG_1043` et `IMG_1049` ; Hyperframes dans `IMG_1040` et `IMG_1043` ; Runway et Kling dans `IMG_1045` et `IMG_1047`. Cette répétition vient d'une même source et ne constitue pas une validation indépendante.
- **Confusions à éviter :** production vidéo, automatisation d'agents, prompts de réflexion et monétisation sont des sujets distincts. Une liste de dépôts n'est ni un workflow ni une preuve d'utilité.
- **Popularité non probante :** compteurs Instagram, étoiles GitHub, mentions « AI content », musiques et comptes adjacents visibles ne valident pas les conseils. Les comptes `hugodecrypte.pop`, `antoinedemaximy` et les noms tronqués autour de certaines captures ne sont pas identifiés comme auteurs des cartes analysées.
- **Aucun enseignement YouTube directement démontré :** les usages de transcription, découpe ou publication peuvent concerner des vidéos longues et courtes, mais le corpus ne permet pas d'affirmer des effets sur l'algorithme, la rétention, la monétisation ou le calendrier de publication.

## Outils à tester et idées à écarter

### Pilote technique limité

À tester **sur un pilote réel**, après vérification des dépôts, prérequis, compatibilités, licences et coûts :

1. **Remotion + FFmpeg** pour titres, cartes, frises, données et animation légère de photographies réelles. Commencer par une scène courte avant d'adopter un gabarit.
2. **DaVinci Resolve** pour montage, étalonnage, mixage et livraison, si son intégration au poste de travail est validée.
3. **WhisperX** pour transcription et sous-titres si un master contient suffisamment de matière parlée ; vérifier manuellement noms d'espèces, lieux et chiffres.
4. **AutoClip**, seulement après existence d'un master long, pour évaluer des propositions d'extraits verticaux ; aucune découpe ne doit supprimer une réserve ou changer le sens.
5. **Hyperframes comme alternative à Remotion**, pas comme couche supplémentaire obligatoire.
6. **ElevenLabs**, uniquement pour narration ou doublage contrôlé et transparent ; jamais pour présenter un cri animal synthétique comme un enregistrement naturaliste.
7. **Postiz**, plus tard et seulement si un besoin de diffusion multicanal est établi.

`changedetection.io` et `RSSHub` peuvent servir une veille séparée ; ils ne font pas partie du cœur du pilote vidéo. Les capacités ci-dessus restent des **pistes issues des captures — affirmations de créateurs, non vérifiées** tant que le pilote et la documentation officielle ne les ont pas confirmées.

### À écarter du cœur naturaliste

- Génération de faune ou de scènes documentaires avec Midjourney, Seedream, Seedance, Google Flow, Kling, Runway, LTX ou InVideo.
- Mondes et personnages synthétiques présentés comme observations réelles ; modification d'un comportement, d'une anatomie, d'un lieu ou d'un événement.
- Empilement de moteurs génératifs ou d'agents complexes avant qu'un besoin précis soit démontré.
- Diagnostics psychologiques, lecture de pensées et panels d'experts simulés présentés comme expertise réelle.
- Promesses de revenu passif, classements de rentabilité et scénarios commerciaux non étayés.

### Idées de méthode à conserver

Manifeste des assets avec provenance et droits ; brief ; script vérifié ; storyboard timecodé ; construction scène par scène ; narration et sous-titres ; sound design documenté ; contrôle image/son/texte ; gabarits réutilisables ; une seule variable modifiée à la fois. Ces principes sont cohérents avec une pratique de [[photographie-naturaliste]] attentive à la preuve et à la provenance.

## Implications pour une chaîne WildLens naturaliste

Ces implications restent locales au corpus et ne préjugent pas de la stratégie globale de la chaîne.

1. Partir des numéros écrits ou des présentations [[WildLens]] et transformer leur matière vérifiée en script de voix, sans laisser un prompt ajouter des faits.
2. Sélectionner des photographies réelles avec auteur, espèce ou sujet, lieu, date, contexte et droits ; conserver ces métadonnées dans le projet.
3. Employer des mouvements sobres : recadrage, pan ou zoom léger, titres, cartes et frises clairement graphiques. Préserver le contenu de l'image et signaler toute illustration qui ne serait pas un document.
4. Utiliser des ambiances réellement enregistrées ou licenciées, attribuées correctement ; ne pas synchroniser un son générique ou synthétique en le présentant comme le cri de l'espèce filmée.
5. Produire des sous-titres relus, un master long si le sujet le justifie, puis des extraits verticaux sans perte de contexte.
6. Contrôler factualité, lisibilité, son, continuité, droits et archivage avant diffusion. Aucun gain algorithmique ou calendrier optimal ne peut être déduit de ces captures.

> **Distinction essentielle :** animer une photographie réelle par un recadrage ou un déplacement de cadre n'est pas générer une scène animalière synthétique. La première approche conserve le contenu documentaire ; la seconde peut inventer anatomie, comportement, lieu ou événement. Elle doit être exclue du récit naturaliste, ou très clairement signalée comme illustration hors documentaire si un tel usage est un jour délibérément choisi.

## Voir aussi

- [[strategie-creation-video]]
- [[WildLens]]
- [[Arteon]]
- [[photographie-naturaliste]]
