# Analyse transcript — « Le Harnais : ce qui transforme un modèle en agent, c'est le code autour »

- **Source** : Projets IA (YouTube)
- **URL** : https://www.youtube.com/watch?v=bOxd7Gcw0DE
- **Durée** : 21:13 · **Langue** : FR · **Date** : 2026-11-16
- **Moteur** : sous-titres YouTube (1098 segments)
- **Analysé par** : Dobby 🦉 — 2026-12-06

---

## 1. Comprendre

**Nature** : vidéo pédagogique/conceptuelle, sans sponsor ni produit. Décortique le « harnais » (harness) : le code qui entoure un LLM et le transforme en agent.

**Thèse** : un agent = un modèle + le code autour. Le modèle ne fait que produire du texte ; c'est le harnais qui interprète, exécute, re-boucle. Le centre de gravité de la course IA s'est déplacé des modèles vers les harnais.

**Points clés (3 parties)** :

**1. La boucle** — le modèle raisonne → demande une action → reçoit le résultat → recommence. Il n'ouvre aucun fichier, ne lance aucun test : il écrit du texte dans un format que le harnais interprète. Le harnais lit le « drapeau » d'arrêt, exécute les actions, ajoute les résultats aux messages, rappelle le modèle. Deux garde-fous : plafond d'itérations + validation humaine des actions sensibles. Le harnais décide aussi **parallèle vs séquentiel** (3 lectures en parallèle = 3× plus vite ; 2 écritures du même fichier en parallèle = catastrophe) — il sait quels outils peuvent tourner ensemble.

**2. Les outils** — le modèle n'a aucun accès au code. Il ne connaît les outils que par leur **description** (nom + phrase + paramètres typés), renvoyée à chaque appel. La description dit *à quoi sert* l'outil **et quand ne pas s'en servir**. Les gens passent un temps infini sur les descriptions, pas sur le code (trivial). **Trop d'outils = pire agent** : à ~50 outils, le modèle choisit moins bien → les harnais récents n'exposent qu'un petit nombre d'outils + un outil « qui décrit les outils » pour chercher à la demande. Une description d'outil, c'est du **prompt, pas de la documentation**.

**3. Le contexte** — la ressource qui se raréfie le plus vite. Le contexte est assemblé *avant* ta première phrase (instructions, environnement, consignes) et grossit à chaque tour. Quand il manque de place : l'appel échoue ou le début est coupé, et ta consigne disparaît **sans prévenir**. Trois stratégies : **résumer** (perd du détail, irréversible), **écrire dans des fichiers**, et **sous-agents** (ils consomment leur propre contexte et ne renvoient que le résultat).

**Conclusion** : quand un agent déçoit, le réflexe est de changer de modèle — mais la plupart du temps, **la raison de l'échec est le harnais, pas le modèle.**

## 2. Confirmer

✅ **Établi** (patterns bien connus du terrain, cohérents avec l'expérience PKA) : la boucle agentique, le tool-calling par description, la limite de contexte comme ressource rare, le pattern sous-agents, la politique de permission hors du regard du modèle.

⚠️ **Affirmé** (anecdotique) : le seuil « 50 outils = pire » (ordre de grandeur, pas une mesure), « changer de modèle est rarement la réponse » (opinion argumentée, pas chiffrée).

❓ **Rien à vérifier** : aucune revendication produit/factuelle externe, pas de sponsor.

## 3. Conseiller — usage dans PKA

**Routing** : `01_AI_IT_TOOLS/99_REFERENCES/`.

**Impact croisé** : 🟢 `01_AI_IT_TOOLS` (harnais Dobby) · 🟢 `99_SYSTEM` (skills/MCP) · ⚪ tous les projets (délégation).

## 4. Avis Dobby 🦉

**Cette vidéo valide notre architecture, presque point par point.** PKA se décrit déjà comme « un harnais » (AGENTS.md : *seul maillon non possédé = runtime DeepSeek TUI*). On a déjà : la boucle (`pka-loop`, watch loops), les sous-agents (`agent_open`), la gestion de contexte (`/compact`, MEMORY.md, thread files), la politique de permission invisible au modèle (`pka-gate`, `decision-gate`), et l'exécution parallèle des outils.

Trois leviers concrets qu'elle éclaire pour renforcer le harnais :

1. **Les descriptions d'outils sont du prompt, pas de la doc** — nos skills/MCP ont des descriptions, mais on ne les rédige pas encore comme un *contrat de décision* (« quand ne PAS s'en servir, quoi préférer »). À durcir dans `skills/` et le catalogue MCP.
2. **Économie d'outils** — ~50 skills + de nombreux outils MCP exposés : la vidéo avertit qu'au-delà d'un seuil, le modèle choisit *moins bien*. Piste : exposer un petit noyau + un « outil qui décrit les outils » (on a déjà `tool_search_tool_*` et `find-skills`, c'est exactement ça).
3. **Garde-fous déjà alignés** — le « plafond d'itération + validation humaine des actions sensibles » qu'elle recommande est exactement ce que `decision-gate` + les watch loops font.

**Le point le plus utile pour nous** : la conclusion « change le harnais, pas le modèle ». C'est le principe fondateur de Dobby — et cette vidéo le formule clairement pour l'équipe.

**Actions proposées** (P2, sans urgence) :
- (Dobby + Forge) Auditer les descriptions de skills/MCP sous l'angle « prompt de décision » (ajouter « quand ne pas utiliser / quoi préférer »).
- (Dobby) Vérifier que le « noyau d'outils + recherche à la demande » est bien le mode effectif (vs exposer tout).

**Routing** : transcript source → `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/` · livrable → `TEAM_Inbox/`.
