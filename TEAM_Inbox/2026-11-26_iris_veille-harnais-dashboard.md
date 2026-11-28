# Veille harnais — interfaces d'opérateur pour piloter un LLM / une équipe d'agents

- **Auteure** : Iris 🦅 (Trend Research Strategist, PKA_JCH)
- **Date** : 2026-11-26
- **Commande** : nourrir la refonte du Hub JCH en « harnais Dobby »
- **Angle** : interface d'**OPÉRATEUR** — une personne qui *pilote* (JC), pas un dev qui code
- **Méthode** : `web_search` (backend Tavily) + `fetch_url` direct. **Bing / DuckDuckGo non utilisés.**
- **Grille** : les 4 natures du harnais (`docs/system/harnais-pka.md`) — **ergonomique** (UI), **fonctionnel** (outils/routage), **organisationnel** (mémoire, sous-agents, files), **structurel** (structure imposée avant la requête).

---

## 0. Ce que je cherchais, et le critère de tri

Pour chaque produit, six questions seulement — ce sont les six qu'on se pose devant un écran de pilotage :

1. **Zones de l'écran** — combien de colonnes, quoi à gauche / au centre / à droite.
2. **Flux d'usage** — ce qu'on fait dans les 30 premières secondes, et comment on repart.
3. **État des agents** — voit-on *qui travaille, sur quoi, depuis quand, bloqué ou pas* ?
4. **File de tâches** — les demandes en attente sont-elles un objet visible, ou un historique qu'on subit ?
5. **Mémoire visible** — le contexte utilisé est-il montré, éditable, sélectionnable ?
6. **Boutons d'action rapide** — les 3-5 gestes qu'on fait cent fois par jour.

**Critère d'exclusion** : tout ce qui exige d'écrire du code, de lire un diff ou de comprendre un DAG avant de pouvoir agir. Ce sont des harnais de *constructeur* ; le Hub JCH est un harnais d'*opérateur*. Je garde les idées, pas les écrans.

---

## 1. Claude Cowork — « le généraliste emballé pour non-devs »

**Source** : https://simonwillison.net/2026/Jan/12/claude-cowork · https://www.cnbc.com/2026/02/24/anthropic-claude-cowork-office-worker.html

**Ce qu'on voit**
- **Zones** : l'app desktop Claude a trois onglets côte à côte — **Chat / Code / Cowork**. Cowork reprend l'écran de Claude Code mais sans terminal : un prompt proéminent, un **sélecteur de dossier** optionnel, le fil d'exécution, et un **panneau latéral droit** (artifacts rendus en direct).
- **Flux** : on écrit la demande en langage naturel, on attache un dossier, on lance, on part. L'agent exécute (ici un `find` sur les fichiers récents, puis 44 requêtes web) et **revient avec une réponse déjà mise en forme** — titres, niveaux de priorité, justification fichier par fichier.
- **État** : le fil **narre les actions** (« it started by running this command… »). Willison voit le chemin de montage `/sessions/.../mnt/blog-drafts` : **le périmètre d'accès est affiché dans le flux**, pas enfoui dans un réglage.
- **Mémoire / périmètre** : le **dossier monté = le contexte**. Ce qui n'est pas monté n'existe pas. Sandbox VM par défaut (VZVirtualMachine, rootfs Linux).
- **Actions rapides** : attacher un dossier, relancer une variante (« fais-moi un artifact avec… »), ouvrir un artifact.
- **Évolution 2026** : connecteurs (Google Drive, Gmail, DocuSign, FactSet) + **plugins métier** (finance, RH, engineering) qui encodent les procédures maison.

**Pourquoi ça marche** : **réduction du vocabulaire**. Pas de « container », « worktree » ni « sandbox » — « un dossier ». Le harnais structurel existe mais reste **invisible pour l'opérateur** ; le harnais organisationnel (connecteurs + plugins) se **choisit dans une liste**, il ne se code pas.

**Reprise dans le Hub JCH**
- **Un onglet « Dobby » qui n'a pas l'air d'un terminal** : JC tape une demande, choisit un **périmètre** (projet AI_IT_TOOLS / WildLens / VETALYX, ou dossier libre), lance. Le périmètre s'affiche **en clair dans la barre de prompt**, pas dans un fichier de config.
- **Bandeau d'exécution narré** : chaque ligne dit *ce qui est fait, sur quoi* (« lecture MEMORY.md », « routage inbox », « 3 fichiers scannés »). C'est la brique d'état d'agent la moins chère à coder et la plus utile.
- **Panneau droit = livrables** : tout ce que Dobby produit (.md, PDF, image) s'affiche **là**, sans quitter l'écran. Aujourd'hui JC doit aller chercher le fichier dans `TEAM_Inbox/`.
- Nature : **ergonomique** (prioritaire) + **structurel** (périmètre imposé avant la requête).

---

## 2. OpenHands « Agent Canvas » — plusieurs agents en parallèle, un seul écran

**Source** : https://www.openhands.dev/product/canvas · https://docs.openhands.dev/overview/introduction

**Ce qu'on voit**
- **Zones** : l'**accueil = liste de conversations** (pas une page blanche), une zone de travail par conversation, et un **en-tête avec sélecteur de backend** (« local machine / remote VM / OpenHands Cloud — switch sans toucher à la config »).
- **Flux** : « install on your laptop, connect the agents you already use, and start » → on ouvre plusieurs sessions, chacune isolée dans son **git worktree**, **toutes visibles depuis une seule interface**.
- **État** : la promesse est exactement le problème d'opérateur — *« Parallel agents, not single sessions »*. L'écran est dessiné pour répondre à « qu'est-ce qui tourne, là, maintenant ? ».
- **File de tâches** : les **automations** (cron, polling, événementiel, Slack, GitHub) sont des objets de première classe, à côté des conversations.
- **Extensibilité** : bibliothèque de **connexions MCP + Agent Skills** + extensions maison ; **ACP** pour brancher Claude Code, Codex ou n'importe quel harnais compatible (« keep your existing subscription and model »).

**Pourquoi ça marche** : l'unité de l'écran n'est pas la conversation mais **l'ensemble des travaux en cours**. Et le **backend est un dropdown** : la même UI pilote du local, du VM ou du cloud. Anti-lock-in rendu visible.

**Reprise dans le Hub JCH**
- **Page d'accueil = « Travaux en cours »**, pas un menu. Une carte par tâche durable / sous-agent / automation avec : agent (Bouvier, Renard, Iris…), statut, âge, dernier événement. `bin/pka` et `task_list` existent déjà mais ne sont pas *vus*.
- **Sélecteur « où ça tourne »** dans l'en-tête : M5 local, M1 Ollama, API cloud, tâche durable. Un dropdown, une vérité — ça rend visible le routage de `models-routing.json` sans lire un JSON.
- **Les automations au même niveau que les tâches** : `pka-watch-inbox`, `pka-clip-pull`, backups launchd doivent apparaître comme des « agents dormants » avec dernier run + prochain run.
- Nature : **organisationnel** (file + parallélisme) + **fonctionnel** (routage backend).

---

## 3. LangGraph / LangSmith Studio — l'état comme objet inspectable

**Source** : https://docs.langchain.com/langsmith/use-studio · https://benchclaw.io/langgraph-studio

**Ce qu'on voit**
- **Zones** : colonne gauche = **liste des threads** (+ « New Thread ») ; centre = graphe (mode *graph*) ou chat (mode *chat*) ; panneau droit = **historique du thread** étape par étape, avec un **slider de granularité** (résumé → tours → nœuds → clés d'état).
- **État** : chaque exécution est **persistée automatiquement dans un thread** ; on déplie/replie un tour, un nœud, une clé.
- **Contrôle** : **breakpoints / `interrupt`** avant ou après n'importe quel nœud — on **met en pause pour relire**, puis on relance.
- **Le geste clé** : « **Edit node state → Fork** » — on corrige la sortie d'une étape et on **repart de ce checkpoint** dans une nouvelle branche. Plus « Re-run from here » pour changer un paramètre (modèle, assistant) sans réécrire l'état.
- **Config** : sélecteur d'**assistant / configuration** en haut à droite (« Create new assistant ») → même graphe, autre system prompt, autre modèle.

**Pourquoi ça marche** : c'est le seul produit de la liste où **« rejouer depuis ici » est un bouton**. Pour un opérateur, une erreur devient une expérience au lieu d'un reset.

**Reprise dans le Hub JCH**
- **Timeline de session par étape** dans le panneau droit : `bootstrap → lecture States → routage → sous-agent → livrable`, avec un **slider de détail** (résumé / outils appelés / fichiers lus). Alimentable par `pka_session_extract.py` + graphify, déjà présents.
- **« Forker depuis ici »** = relancer une étape avec une consigne corrigée (« refais la synthèse avec un autre angle ») sans repayer tout le contexte. Version PKA : un bouton sur chaque étape → nouvelle tâche durable pré-remplie.
- **Pause avant action sensible** : un `interrupt` PKA = « avant d'écrire dans `MEMORY.md` / d'envoyer un mail / de lancer une impression, demande-moi » (cf. pattern 5).
- Nature : **organisationnel** (traçabilité, rejeu) + **structurel** (checkpoints imposés).

---

## 4. Aider — le contexte de travail est un objet visible et jetable

**Source** : https://aider.chat/docs/usage.html · https://aider.chat/docs/git.html · https://mcp.so/cli/aider

**Ce qu'on voit**
- **Zones** : une seule colonne (terminal), mais **un en-tête d'état** qui dit tout : version, **modèle principal**, **modèle faible** (messages de commit), dépôt git, **taille du repo-map en tokens**.
- **Le concept central** : **« ajouter des fichiers au chat »** (`/add`), **`/drop` pour libérer du contexte**. La doc est explicite : *n'ajoute que les fichiers nécessaires ; trop de fichiers = le LLM se noie et ça coûte plus cher*. **Le contexte est donc une liste courte, visible, éditable à la main.**
- **Actions rapides** (slash-commands, une frappe) : `/diff` (ce qui a changé depuis mon dernier message), `/undo`, `/commit`, `/run`, `/test`, `/lint`, `/ask` (question sans écrire), `/model` (changer de modèle **en cours de session**), `/voice`.
- **Routage multi-modèles visible** : `/architect` = un modèle **planifie**, un autre **écrit** ; le header montre les deux.
- **Réversibilité** : chaque changement est commité avec un message généré → `git diff` / `revert` servent de filet.

**Pourquoi ça marche** : deux principes transférables. (a) **Le contexte est une pile de cartes qu'on met et qu'on retire** — l'opérateur sait ce que le modèle « voit ». (b) **Chaque action est annulable d'une commande** — donc on ose cliquer.

**Reprise dans le Hub JCH**
- **« Ce que Dobby voit »** : un tiroir latéral listant les artefacts réellement chargés (SOUL / AGENTS / States / MEMORY récents / 5 derniers tours), chacun avec une **croix pour le retirer** et un compteur de tokens. C'est le chaînon manquant entre `bootstrap-forced` et la confiance de l'opérateur.
- **`/undo` de harnais** : bouton « annuler la dernière action » pour les opérations réversibles (dernier routage, dernière capture mémoire, dernier fichier écrit) — PKA a déjà `revert_turn`, il faut l'exposer.
- **Deux modèles affichés en permanence** : « planificateur » (V4 Pro) / « exécutant » (V4 Flash) — la politique de `models-routing.json` rendue lisible.
- Nature : **structurel** (contexte borné) + **fonctionnel** (routage).

---

## 5. n8n « AI Agent » — l'approbation humaine comme bouton, pas comme concept

**Source** : https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools · https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-langchain.chat

**Ce qu'on voit**
- **Zones** : le canvas de workflow (constructeur), mais le **panneau « Tools »** de chaque nœud AI Agent porte la fonction qui nous intéresse : **« Human review »**.
- **Flux d'approbation** : (1) l'agent décide d'utiliser un outil marqué sensible ; (2) le workflow **se met en pause** et envoie une demande ; (3) le relecteur voit **quel outil et avec quels paramètres** ; (4) il **approuve ou refuse** ; (5) le workflow reprend.
- **Canal configurable** : Slack, Telegram, WhatsApp, Discord, Teams, email, ou le **chat n8n** intégré. On peut faire **interagir dans le chat et router l'approbation vers quelqu'un d'autre** (« different approval channels »).
- **Chat node** : multi-tour **dans une seule exécution** — l'agent peut poser une question de clarification, envoyer une **mise à jour de progression** pendant un process long, et **attendre** la réponse.
- **Granularité** : HITL sur **tous** les outils, ou **seulement certains** — plus fin qu'un « output gating » global.

**Pourquoi ça marche** : c'est le seul dispositif de la liste qui traite **l'humain comme un nœud du graphe**, avec un contrat clair (outil + paramètres visibles, approuver/refuser, reprise exacte). Pas de « l'agent te demande gentiment dans le chat et espère ».

**Reprise dans le Hub JCH**
- **`decision-gate` devient une carte d'approbation dans le Hub** : « Dobby veut : *écrire dans MEMORY.md*, *envoyer 1 mail*, *lancer `pka-print`* — [Approuver] [Refuser] [Modifier] », avec la **liste des paramètres** (quel fichier, quel destinataire, quelle imprimante).
- **File d'approbations** = la vraie « inbox de JC » : les demandes en attente s'empilent, chacune avec un âge et une urgence. Plus utile qu'un flux de chat.
- **Notification hors-écran** : si JC n'est pas devant le Hub, la demande part sur Telegram/mail — et **l'action reste en pause**.
- Nature : **structurel** (garde-fou) + **organisationnel** (file).

---

## 6. AutoGPT Platform — le canvas de blocs, et la supervision des runs

**Source** : https://agpt.co/docs/platform · https://www.datacamp.com/tutorial/autogpt-guide

**Ce qu'on voit**
- **Zones** : un canvas quasi vide avec **quatre boutons** (Blocks, undo/redo, Save) ; le panneau **Blocks** ouvre un catalogue **par catégories** (Input/Output, Logic, AI, Data). Chaque bloc = une capacité réutilisable. Paramétrage dans le nœud, exécution via une **PrimaryActionBar**.
- **Le côté opérateur** (ce qui nous concerne) : **Monitoring and Analytics** (suivi de performance des agents), **Deployment Controls** (cycle de vie : actif / arrêté / en pause), **Ready-to-Use Agents** (agents pré-configurés qu'on lance sans construire), **Agent Interaction** (courir et dialoguer avec un agent depuis l'UI).
- **Serveur** : un **Marketplace** d'agents pré-construits — on part d'un agent existant, on le duplique, on l'ajuste.

**Pourquoi ça marche** : la séparation nette **construire / lancer / surveiller**. L'opérateur ne construit pas : il prend un agent du marketplace, le lance, et le surveille. Le canvas existe pour les 10 % de cas où il faut ajuster.

**Reprise dans le Hub JCH**
- **« Agents prêts à l'emploi »** : une galerie de 6-8 boutons = les workflows récurrents déjà scriptés (`analyse-transcript`, `veille`, `routage inbox`, `save session`, `impression`). Un clic → formulaire à 1-3 champs → lancement. Version « grand public » du catalogue des ~65 opérations.
- **Contrôle de cycle de vie** par automation : `actif / pause / 1 exécution`. JC doit pouvoir **mettre en sommeil** un watcher sans SSH.
- **Journal de runs** : chaque exécution listée avec durée, statut, coût estimé, lien vers le livrable produit.
- Nature : **fonctionnel** (capacités) + **organisationnel** (cycle de vie, monitoring).

---

## 7. Gemini Notebook (ex-NotebookLM) — le harnais structurel assumé : les sources d'abord

**Source** : https://workspace.google.com/products/gemini-notebook · https://onlineteaching.umich.edu/articles/take-control-of-your-content-with-gemini-notebook

**Ce qu'on voit**
- **Zones — trois colonnes, toujours les mêmes** : **(1) Sources** à gauche (jusqu'à 50 documents : Docs, Slides, PDF, markdown, URLs, YouTube, audio ; 500 000 mots ou 200 Mo par source) → **(2) Chat** au centre → **(3) « Studio »** à droite (artifacts dérivés : notes, plans, **Audio Overviews**).
- **Flux** : on **constitue le corpus d'abord**, on discute ensuite. Chaque source est **cochable / décochable** : on choisit le périmètre *avant* de poser la question. Si une source manque, une recherche web propose des candidats **à valider**.
- **État / confiance** : **citations cliquables** sur chaque affirmation ; on remonte au passage exact. Un lien de citation qui ne résout pas = signal d'hallucination (des utilisateurs l'ont documenté comme un bug grave en 2026).
- **Mémoire** : le notebook est **persistant** — le corpus survit aux sessions. L'ajout de sources est automatisable via Workspace Studio (« Add a source to Gemini Notebook » dans un workflow récurrent).
- **Actions rapides** : ajouter une source, cocher/décocher, générer un artifact (audio, plan, FAQ), exporter.

**Pourquoi ça marche** : c'est le seul produit de la liste qui **impose la structure AVANT la requête** et l'affiche comme un objet physique — une pile de documents qu'on voit. C'est exactement le harnais « structurel » de la taxonomie Varoqueaux, rendu tangible.

**Reprise dans le Hub JCH**
- **Colonne « Sources » = le périmètre de vérité.** Pour chaque demande : les States actifs, le `INDEX.md` du projet, les 3 derniers livrables, la fiche du spécialiste concerné — **visibles, cochables**. Si JC décoche `MEMORY.md`, il voit l'effet tout de suite.
- **Citations obligatoires dans les livrables** : Dobby doit pouvoir pointer `path:line` pour chaque affirmation factuelle (c'est déjà la culture du workspace ; il manque l'affichage cliquable).
- **Corpus persistant par projet** : le « notebook WildLens », le « notebook VETALYX » — au lieu de reconstruire le contexte à chaque session.
- Nature : **structurel** (le cœur) + **ergonomique** (3 colonnes).

---

## 8. DeepSeek Harness (DSH) — « tout est plugin », et quatre modes au même endroit

**Source** : https://github.com/deepseek-ai/deepseek-harness · https://www.deepseek.com/en/harness · https://www.mindstudio.ai/blog/deepseek-harness-plugin-architecture

**Ce qu'on voit**
- **Architecture** : open source MIT, lancé avec V4 Pro. **Tout est plugin** — le router, le registre d'outils, le journal de session, **et la boucle d'agent elle-même**. Pas de noyau privilégié ; le framework sous-jacent s'appelle Cordis (composabilité « spatio-temporelle » : retirer un plugin défait proprement ce qu'il a fait).
- **UI** : **web UI** (`npx @deepseek-ai/dsh web`) **ou app desktop** (macOS Apple silicon / Windows). Pas verrouillé aux modèles DeepSeek — compatible OpenAI-compatible endpoints.
- **Quatre modes dans l'UI** : **standard / PTC (une transcription dit « PGC ») / minimal / creator**. Ce ne sont pas des réglages épars : chaque mode = **un bundle de plugins**. Le mode est donc un **profil d'opérateur** (« je veux juste discuter », « je veux le maximum d'outils », « je veux construire »).
- **Creator mode** : on **décrit un plugin en chat**, l'agent l'écrit, l'installe, **et vérifie qu'il est chargé**. Extension du harnais en cours de session.
- **Supervision** : « start tasks anytime and **run recurring work on schedule** ; stay on top of progress and **inspect tool call details** when needed » ; « inspect **execution traces** and detailed runtime information to troubleshoot tool calls ». La page produit met l'accent sur **progression + traces**, pas sur le chat.
- **Distribution** : page « **Community plugins** » — un rayon de plugins à installer.

**Pourquoi ça marche** : deux idées fortes. (a) **Le mode est un profil, pas une config** — l'opérateur choisit un niveau d'autonomie d'un clic. (b) **Le harnais est extensible en langage naturel** : la frontière « utiliser / construire » s'efface sans imposer le code.

**Reprise dans le Hub JCH**
- **Sélecteur de « mode Dobby »** en haut du Hub, 3 profils lisibles : **Veille** (lecture seule, pas d'écriture, pas d'envoi) · **Production** (écrit fichiers + livrables, demande avant envoi) · **Libre** (autonomie complète, journal détaillé). Mappé sur les niveaux d'autorisation réels, pas sur des mots marketing.
- **« Inspecter l'appel d'outil »** : cliquer sur une ligne du bandeau d'exécution ouvre le détail (outil, paramètres, résultat, durée, coût). Les logs savent déjà faire ça — c'est l'affichage qui manque.
- **Page « Plugins / Skills »** : les `skills/` existants listés comme un rayon avec description + bouton « essayer ». Aujourd'hui, la découverte se fait par lecture d'arborescence.
- Nature : **fonctionnel** + **organisationnel** (profils, traces).

---

## 9. DeepSeek Super Agent — la file alimentée de l'extérieur, et le worker bridé

**Source** : https://www.mindstudio.ai/blog/deepseek-harness-plugin-architecture · https://www.youtube.com/watch?v=OrcsMi2-IcM

**Ce qu'on voit**
- **Architecture de pilotage** : un **routeur léger** qui orchestre + des **workers isolés** qui exécutent. Le routeur va *plus vite* sous charge (les déclencheurs arrivant pendant une inférence sont mis en file et traités groupés au tour suivant).
- **Les tâches viennent du dehors** : GitHub (issues, PR) et Feishu (chat type Slack). On ne parle pas à l'agent : **on lui assigne un ticket**. Il ouvre sa session, travaille, **revient avec une PR**.
- **Preset « worker » volontairement bridé** : par rapport au preset standard, le worker n'a **pas** le droit de poser des questions à l'humain, **pas** de plan mode, **pas** de web fetch, **pas** de sous-agents. C'est un exécutant discipliné, pas un explorateur.
- **Distinction assumée** : « agent teams » = plusieurs agents dans **un** job ; « Super Agent » = **beaucoup de jobs indépendants** qui arrivent dans le temps.

**Pourquoi ça marche** : c'est le seul produit de la liste qui traite **la file comme une entrée externe** (un ticket, un message) plutôt qu'une saisie dans un chat. Et il **réduit volontairement les droits** du worker — un choix de sûreté, pas une limitation technique.

**Reprise dans le Hub JCH**
- **« Assigner » plutôt que « discuter »** : chaque demande devient une **carte avec un identifiant** (`T-042`), un agent assigné, un statut (`en file / en cours / à valider / livré / bloqué`). Le Hub peut alimenter cette file depuis plusieurs entrées : formulaire, `JCH_Inbox/00_INBOX/`, watch Telegram, watcher de fichiers.
- **Presets de spécialistes bridés** : Bouvier (relecture) n'a pas besoin d'écrire ; Iris (veille) n'a pas besoin d'imprimer. Une **matrice rôle × permissions** affichée en clair dans la fiche du spécialiste, pas seulement enfouie dans le system prompt.
- **Regroupement des déclencheurs** : si 5 fichiers arrivent dans l'inbox en 3 minutes, **un seul run de routage**. Optimisation directement copiable.
- Nature : **organisationnel** (file, rôles, permissions).

---

## 10. La bibliothèque de capacités comme « rayon », pas comme arborescence

**Source** : https://agpt.co/docs/platform (Marketplace) · https://www.openhands.dev/product/canvas (Extensions) · https://www.deepseek.com/en/harness (Community plugins) · https://www.cnbc.com/2026/02/24/anthropic-claude-cowork-office-worker.html (Plugins métier)

**Ce qu'on voit** — quatre produits, le même geste :
- **AutoGPT** : Marketplace d'agents pré-construits + catalogue de blocs par catégories.
- **OpenHands** : « library of MCP connections, Agent Skills, and support for your own custom additions ».
- **DSH** : page « Community plugins » + install depuis le chat (creator mode).
- **Cowork** : « customizable plugins across domains like financial analysis, engineering and HR that **encode institutional knowledge and workflows** ».

Le point commun : la capacité n'est **jamais** découverte en fouillant un dossier. Elle est **présentée** (nom, une phrase, un bouton). Et l'installation est **réversible**.

**Pourquoi ça marche** : un opérateur ne sait pas ce qu'il peut demander tant qu'on ne le lui montre pas. La bibliothèque est un **menu de ce que le harnais sait faire** — c'est aussi un instrument de découverte produit.

**Reprise dans le Hub JCH**
- **Un panneau « Ce que Dobby sait faire »** : `skills/` + scripts `bin/` + MCP servers, en cartes (nom, une phrase, exemple de demande, coût indicatif). Filtrable par projet.
- **« Encode institutional knowledge »** : c'est déjà la fonction de `SOUL.md` / `AGENTS.md` / `TEAM/` — mais il manque la **vitrine**. Un plugin = un skill + une procédure + un exemple.
- Nature : **fonctionnel** + **ergonomique**.

---

# Synthèse — à quoi ressemblerait le « harnais Dobby »

## S1. Les trois écrans qui reviennent partout

En croisant les dix patterns, la même ossature apparaît chez Cowork, OpenHands, LangGraph Studio, Gemini Notebook et DSH :

| Zone | Contenu | Origine du pattern |
|------|---------|--------------------|
| **Colonne gauche — Périmètre / Sources** | projet, fichiers, States cochables, agents disponibles | Gemini Notebook (§7), Aider (§4) |
| **Centre — Travail** | soit un prompt (mode opérateur), soit la file de tâches (mode pilotage) | Cowork (§1), OpenHands (§2) |
| **Droite — État & livrables** | timeline d'exécution, traces, artifacts, approbations en attente | LangGraph Studio (§3), n8n (§5), Cowork (§1) |
| **Barre haute — Profil & routage** | mode d'autonomie, modèle planificateur/exécutant, backend (M5/M1/cloud) | DSH (§8), OpenHands (§2), Aider (§4) |

**Le Hub JCH actuel (`JCH_Inbox/01_DASHBOARDS/hub.html`) est une grille de cartes projets + une sidebar.** C'est un excellent écran d'**atterrissage**, mais ce n'est pas un écran de **pilotage** : aucune des quatre zones ci-dessus n'existe. La refonte ne consiste pas à redessiner les cartes — elle consiste à ajouter **un onglet « Pilotage »** à côté.

## S2. Le geste central : « assigner », pas « discuter »

La découverte la plus nette de cette veille : les produits qui servent un opérateur (Cowork, OpenHands, Super Agent, AutoGPT, n8n) ont tous **déplacé l'unité d'interaction du message vers la tâche**. Le chat reste une modalité, jamais l'écran principal.

Conséquence pour le Hub : la page d'accueil du pilotage doit être une **liste de tâches avec statut**, pas une zone de saisie. Le champ de saisie est un **bouton « + Nouvelle tâche »** qui ouvre un formulaire court (quoi / périmètre / agent / mode).

## S3. L'état d'agent, en trois niveaux de détail

Les produits convergent sur une gradation, à reprendre telle quelle :

1. **Vue d'ensemble** (une ligne par tâche) : agent, statut, âge, dernier événement. → OpenHands, AutoGPT monitoring.
2. **Fil narré** (ce qui se passe, en français) : « lecture SOUL.md », « 3 sous-agents ouverts », « livrable écrit ». → Cowork.
3. **Trace technique** (sur clic) : outil, paramètres, résultat, durée, coût. → DSH, LangGraph Studio.

Le niveau 2 est celui qui manque le plus à PKA : les logs existent, la narration non.

## S4. Les cinq décisions à trancher (pour JC)

1. **Le Hub est-il un dashboard de lecture ou un poste de pilotage ?** Aujourd'hui : lecture. Recommandation : ajouter un onglet Pilotage, garder le reste.
2. **Une tâche = une carte persistante, ou un run éphémère ?** Les tâches durables existent déjà (`task_create`) ; il faut les **afficher**, pas les réinventer.
3. **Quel niveau de gate par défaut ?** Recommandation : mode **Production** par défaut (écrit localement, demande avant tout effet externe : mail, impression, git push, réseau sortant avec données perso).
4. **Le contexte est-il cochable ?** Recommandation : oui pour les *sources* (States, INDEX, livrables), non pour le *socle* (SOUL/AGENTS) qui doit rester obligatoire et non décochable — sinon on casse l'identité.
5. **Où vivent les approbations ?** Recommandation : file dans le Hub + notification Telegram, avec expiration (« si pas de réponse en 24 h → la tâche passe en `bloqué` »).

## S5. Ce que je ne copierais pas (anti-patterns observés)

- **Le canvas de nœuds comme écran principal** (AutoGPT, n8n, LangGraph mode *graph*). Excellent pour construire, toxique pour piloter : JC ne doit pas lire un DAG pour savoir si sa veille a tourné.
- **Le terminal habillé** (Aider). Les slash-commands sont géniales *comme raccourcis* ; comme unique interface, elles exigent de mémoriser une grammaire.
- **Le chat comme file de tâches** (beaucoup de wrappers). Un fil de chat ne montre ni l'âge, ni la priorité, ni ce qui est bloqué.
- **L'autonomie par défaut sans contrat** (Cowork et son avertissement prompt injection adressé à des non-devs). Chez PKA, la réponse est le gate + le journal, pas un disclaimer.
- **La multiplication des modes** (DSH en a quatre, dont un à la transcription douteuse). Trois profils max, sinon l'opérateur ne sait plus lequel il utilise.

## S6. Priorisation proposée (effort / impact)

| # | Brique | Pattern source | Effort | Impact |
|---|--------|----------------|--------|--------|
| P1 | Onglet **Pilotage** : liste des tâches (agent, statut, âge) sur `task_list` | OpenHands §2 | M | 🔥🔥🔥 |
| P1 | **Bandeau narré** d'exécution + clic → détail outil | Cowork §1, DSH §8 | M | 🔥🔥🔥 |
| P1 | **Carte d'approbation** `decision-gate` dans le Hub + file | n8n §5 | S | 🔥🔥🔥 |
| P2 | **« Ce que Dobby voit »** : sources cochables + compteur tokens | Gemini Notebook §7, Aider §4 | M | 🔥🔥 |
| P2 | **Profils d'autonomie** (Veille / Production / Libre) | DSH §8, Super Agent §9 | S | 🔥🔥 |
| P2 | **Panneau livrables** à droite (au lieu d'aller dans `TEAM_Inbox/`) | Cowork §1 | M | 🔥🔥 |
| P3 | **Forker depuis une étape** de la timeline | LangGraph Studio §3 | L | 🔥 |
| P3 | **Rayon « ce que Dobby sait faire »** (skills + bin + MCP) | AutoGPT / DSH §10 | M | 🔥 |
| P3 | **Assignation externe** : inbox / Telegram → tâche | Super Agent §9 | L | 🔥 |

*(Effort : S < 1 j, M = 1-3 j, L > 3 j. Estimation à vue de nez, à recaler avec Forge.)*

---

## Annexe — sources consultées

| Produit | URL principale | Date de consultation |
|---------|----------------|----------------------|
| Claude Cowork | https://simonwillison.net/2026/Jan/12/claude-cowork | 2026-11-26 |
| Claude Cowork (connecteurs/plugins) | https://www.cnbc.com/2026/02/24/anthropic-claude-cowork-office-worker.html | 2026-11-26 |
| OpenHands Agent Canvas | https://www.openhands.dev/product/canvas | 2026-11-26 |
| OpenHands (architecture) | https://docs.openhands.dev/overview/introduction | 2026-11-26 |
| LangSmith Studio (ex-LangGraph Studio) | https://docs.langchain.com/langsmith/use-studio | 2026-11-26 |
| LangSmith Studio (analyse tierce) | https://benchclaw.io/langgraph-studio | 2026-11-26 |
| Aider (usage) | https://aider.chat/docs/usage.html | 2026-11-26 |
| Aider (git / commandes) | https://aider.chat/docs/git.html | 2026-11-26 |
| n8n (HITL outils) | https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools | 2026-11-26 |
| n8n (Chat node) | https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-langchain.chat | 2026-11-26 |
| AutoGPT Platform | https://agpt.co/docs/platform | 2026-11-26 |
| AutoGPT (canvas/blocs) | https://www.datacamp.com/tutorial/autogpt-guide | 2026-11-26 |
| Gemini Notebook | https://workspace.google.com/products/gemini-notebook | 2026-11-26 |
| Gemini Notebook (3 colonnes) | https://onlineteaching.umich.edu/articles/take-control-of-your-content-with-gemini-notebook | 2026-11-26 |
| DeepSeek Harness (repo) | https://github.com/deepseek-ai/deepseek-harness | 2026-11-26 |
| DeepSeek Harness (produit) | https://www.deepseek.com/en/harness | 2026-11-26 |
| DeepSeek Harness (architecture plugin) | https://www.mindstudio.ai/blog/deepseek-harness-plugin-architecture | 2026-11-26 |
| DeepSeek Super Agent (vidéo) | https://www.youtube.com/watch?v=OrcsMi2-IcM | 2026-11-26 |

**Réserves de fiabilité**
- Les captures d'écran n'ont pas été vues (pas de navigation visuelle) : la description des zones s'appuie sur les textes, docs et captures commentées des sources. Les **layouts exacts** (largeurs, ordre des panneaux) sont à re-vérifier si JC veut copier pixel par pixel.
- La liste des quatre modes DSH diverge entre deux sources (« PTC » vs « PGC ») — probablement une erreur de transcription. Le quatrième mode (creator) est confirmé par deux sources.
- Le pattern « productivité Cowork » s'appuie sur des articles de janvier-février 2026 ; le produit a probablement évolué depuis.

---

*Rapport Iris 🦅 — 2026-11-26 — veille web, 18 sources, 10 patterns, 4 natures.*

