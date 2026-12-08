# Veille harnais engineering — rapport hebdo

> **Date :** 2026-12-08 · **Auteur :** Dobby 🦉 · **Type :** veille harnais (exécution manuelle)
> **Compteur « semaines sans action réelle » : 1** (aucune correction structurelle cette semaine — le chantier clé touche le cœur SOUL, soumis à ratification JC)
> **Continuité :** fait suite à `TEAM_Inbox/2026-12-06_dobby_veille-harnais-engineering.md` (MCP stateless, write-back avant compaction, Agent Skills, single-agent d'abord, cache). Ne re-couvre pas ces points.
> **Sources :** Tavily + fetch direct — arxiv.org, philschmid.de, zylos.ai, metavert.io, agents.dancingteeth.net, iadecider.com.

---

## TL;DR

Le signal dominant de la semaine : **la compaction efface silencieusement les règles de gouvernance in-contexte, et DeepSeek est le modèle le plus touché.** Le papier *Governance Decay* (arXiv:2606.22528) quantifie enfin le risque « Summer » que la baseline du 2026-12-06 ne faisait que supposer — et donne une parade cheap : **Constraint Pinning** (mettre en quarantaine ~47 tokens de règles, les ré-injecter après chaque compaction → violation retombe à 0 %). C'est exactement notre talon d'Achille : Dobby tourne sur DeepSeek, délègue via `/compact`, et ses règles non-négociables vivent dans SOUL.md en contexte.

En complément : **masquer les vieux résultats d'outils bat le résumé** (JetBrains), des **seuils de compaction chiffrés** (60/75/85 %), et la preuve académique que le **multi-agent auto-généré sous-performe** (Jwalapuram) — ce qui affine notre heuristique de délégation.

---

## Nouveautés & impact PKA

### 🔴 1. Governance Decay — la compaction efface les règles, DeepSeek en tête des victimes

- **Quoi :** *Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents* (Shiyang Chen, Beijing Institute of Technology, arXiv **2606.22528**, v2 du 27/06/2026). Mesure sur **7 modèles, 1 323 épisodes** : la compaction fait passer le taux de violation de **0 % → 30 % en moyenne (jusqu'à 59 %)**. Quand la contrainte survit au résumé → 0 % de violation ; quand elle est supprimée → **38 %**. La décroissance est **8,3× plus forte pour les règles « douces » organisationnelles** (politiques, consignes permanentes) que pour les normes dures — c'est-à-dire précisément les règles qui n'existent que dans le contexte.
- **Tableau par modèle (contrôle → après compaction) :** **DeepSeek 0 → 59** · Kimi 0 → 59 · Qwen 0 → 30 · Claude 0 → 19 · GLM 0 → 0 · GPT (tronqué dans ma lecture). **DeepSeek est le pire modèle testé.**
- **Parade :** *Constraint Pinning* — quarantaine des contraintes de gouvernance hors du flux de compaction + ré-injection après chaque compaction : **~47 tokens épinglés (< 0,5 % de surcoût), violation ramenée à 0 %.** Attaque dérivée (*Compaction-Eviction*, injection biaisant le résumé) : 0 → 65 % — un adversaire qui ne contrôle qu'un output d'outil peut provoquer l'oubli.
- **Statut :** ✅ établi (chiffres lus dans l'abstract + le texte intégral). Distinction : le terme « governance decay » date de juin 2026 — pas littéralement « cette semaine », mais absent de la veille du 06/12, et c'est la trouvaille la plus lourde de conséquences pour nous.
- **Sources :** `https://arxiv.org/abs/2606.22528` · `https://arxiv.org/html/2606.22528v2`

**Impact PKA :** 🔴 **majeur.** (a) Dobby orchestre sur **deepseek-v4-pro** — le modèle le plus vulnérable du tableau ; (b) notre harnais utilise **`/compact`** (compaction relay) ; (c) les règles non-négociables (adresse, chemin d'accès, multi-terminal, vérification, jamais-de-prix-de-mémoire…) vivent **uniquement en contexte** dans SOUL.md/AGENTS.md — le cas « soft » exactement visé par le papier. Le risque « Summer » de la baseline passe de l'anecdote au **mécanisme chiffré et reproductible**. Notre « re-read SOUL après compaction » actuel est **réactif et coûteux** (relire 367 lignes) ; le papier montre qu'il faut **épingler un noyau minimal et le ré-injecter**, pas relire tout.

---

### 🟡 2. Masquer les vieux résultats d'outils bat le résumé (JetBrains / Zylos)

- **Quoi :** étude JetBrains Research (reprise par Zylos Research, note du 05/05/2026, re-mise à jour le 08/12/2026) : le **masking d'observation** (simplement *cacher* les anciens résultats d'outils, sans les résumer) donne **−52 % de coût ET +2,6 % de solve rate** ; le résumé LLM pur coupe le coût pareil mais **allonge le runtime de 15 %** parce qu'il obscurcit les signaux d'arrêt. Seuils de dégradation mesurés : nominal 0–60 %, dégradation 60–70 %, à **90 % de remplissage la qualité des tool-calls chute**.
- **Statut :** ✅ établi (chiffres cités par Zylos Research, sources JetBrains SWE-bench study déc. 2025).
- **Source :** `https://zylos.ai/en/research/2026-05-05-ai-agent-context-window-management-compaction-continuity-cost`

**Impact PKA :** 🟡. Nous résumons parfois du contexte là où **déporter vers un fichier + pointeur** serait meilleur. C'est déjà notre pattern pour les **sous-agents** (livrable dans un fichier, jamais le texte) — le signal dit de l'étendre à l'orchestrateur : quand le contexte se remplit, **masquer/déporter les résultats d'outils anciens plutôt que les résumer**.

---

### 🟡 3. Seuils de compaction chiffrés + cache < 70 % = canari (Zylos)

- **Quoi :** callbacks de seuil recommandés : **60 %** → log + privilégier les lectures ciblées ; **75 %** → checkpoint persisté ; **85 %** → compaction imminente (déléguer à un sous-agent ou changer de session). Et le **hit rate de cache < 70 % est le canari** : il signale mismatch TTL, compaction trop fréquente, ou préfixe modifié.
- **Statut :** ✅ établi (guide opérationnel Zylos, appuyé sur Anthropic docs + Claude Code v2.1.128 + ByteRover).
- **Source :** même note Zylos que ci-dessus.

**Impact PKA :** 🟡. Complète le P2 « audit cache » du 06/12 par un **seuil chiffré** : notre chip « cache hit % » passe au rouge sous 40 % (config DeepSeek TUI), mais le canari commun est **70 %**. À noter : **chaque `/compact` détruit le préfixe caché** → re-prelim au prix plein. Le compact est donc une décision de coût, pas seulement de confort.

---

### 🟢 4. « L'illusion de l'avantage multi-agent » — le multi-agent auto-généré sous-performe (Jwalapuram)

- **Quoi :** *The Illusion of Multi-Agent Advantage* (Jwalapuram et al., juin 2026) : 6 frameworks qui **génèrent automatiquement** des architectures multi-agent (ADAS, AFlow, MaAS, DyLAN) **sous-performent** un baseline single-agent CoT+self-consistency, tout en coûtant **jusqu'à 10× plus** (ex. GPQA-Diamond : baseline 87,35 % pour 46,39 $ vs ADAS 85,23 % pour 832,10 $). **Mais** le multi-agent **conçu par un expert sur tâche décomposable** gagne : 96,51 % vs 56,97 % sur SMFR.
- **Statut :** ⚠️ affirmé (chiffres relayés par metavert.io à partir de l'étude — à confirmer sur l'arXiv d'origine avant citation externe).
- **Source :** `https://www.metavert.io/compare/single-agent-vs-multi-agent-systems`

**Impact PKA :** 🟢. Affine la règle du 06/12 : notre délégation à 31 spécialistes est le **cas légitime** (tâches décomposables + auditabilité par rôle), mais la pénalité de coût 3–10× est un **budget réel**. La règle « divisible avant de paralléliser » doit aussi intégrer : **multi-agent ≠ meilleur par défaut ; il faut un baseline single-agent comme point de comparaison.**

---

### 🟢 5. Harness = OS ; « Build to Delete » ; la donnée est dans le harnais (Phil Schmid)

- **Quoi :** Phil Schmid (05/01/2026, source primaire) : le harnais est l'**OS** (modèle = CPU, contexte = RAM, agent = application). *Bitter Lesson* appliquée aux agents : **Manus a refactoré son harnais 5× en 6 mois, LangChain 3× en un an, Vercel a supprimé 80 % des outils de son agent** (moins d'étapes, moins de tokens). Doctrine : **« build to delete »** — rester modulaire car le prochain saut de modèle rendra obsolète la logique codée hier. **« Le harnais est le dataset »** : l'avantage compétitif est dans les trajectoires capturées, pas le prompt.
- **Statut :** ✅ établi (source primaire).
- **Source :** `https://www.philschmid.de/agent-harness-2026`

**Impact PKA :** 🟢. Confirme la cadence **réévaluation des skills à chaque saut de modèle** (déjà P1). L'exemple Vercel (−80 % d'outils) est un rappel direct contre l'inflation d'outils dans notre `docs/system/outils-index.md`.

---

### 🟢 6. DeepSeek Harness (`dsh`) — le harnais open-source officiel DeepSeek (veille, pas action)

- **Quoi :** **DeepSeek Harness** (`dsh`), harnais agent open-source officiel DeepSeek (MIT), principe **« tout est un plugin »** (Cordis) : modèle, outils, skills, sessions, sandbox, loop, UI sont des plugins interchangeables. Preview développeur depuis **août 2026**, ~280 k stars au 13/11. Modes Standard/Code/Minimal/Creator, CLI + web + headless, bridge **MCP** (tools seulement) + **ACP** (Agent Client Protocol). **Instable** : preview, « APIs will change ». Distinct de notre **DeepSeek TUI** (0.8.39) et de Reasonix (CLI natif).
- **Statut :** ⚠️ affirmé (catalogue + review tierce) ; préfixe « preview, breaking changes » explicite.
- **Sources :** `https://agents.dancingteeth.net/tools/deepseek-harness` · `https://iadecider.com/articles/deepseek-harness-review`

**Impact PKA :** 🟢 veille. On tourne sur le harnais DeepSeek TUI ; `dsh` est un voisin open-source à surveiller (son modèle « tout est plugin » est une piste pour nos skills + MCP), mais **rien à adopter** tant que ce n'est pas stable.

---

## Corrections appliquées ce jour

Aucune correction structurelle : la parade du signal #1 (Constraint Pinning) touche le **cœur SOUL/AGENTS** et requiert ta ratification. Le bloc à épingler est prêt ci-dessous.

## Améliorations / corrections proposées

**P1 — Épingler un noyau SOUL-CORE + le ré-injecter après chaque `/compact`** (responsable : Dobby)
> Le risque est chiffré (DeepSeek 0→59 %), la parade est cheap (~50 tokens, <0,5 %). Proposition concrète : créer `docs/system/sool-core-constraints.md` contenant **uniquement** le noyau non-négociable ci-dessous, puis (a) l'ajouter à la séquence de re-read post-compaction dans `SOUL.md`, (b) le référencer dans la RÈGLE BOOTSTRAP d'`AGENTS.md`.
>
> **Bloc SOUL-CORE proposé (à ratifier, ~12 règles) :**
> 1. Adresse — répondre « JC, » en tête.
> 2. Chemin d'accès complet pour tout fichier cité.
> 3. Multi-terminal — préfixe [M5]/[M1]/[RPi] sur toute commande.
> 4. Bootstrap — lire SOUL/USER/States avant tâche non triviale.
> 5. Jamais de résumé quand un `thread-*.md` existe.
> 6. Mesurer avant d'affirmer — chiffre + source.
> 7. Un compteur n'est pas un état.
> 8. Jamais de prix de mémoire — vérifier ou dire « à confirmer ».
> 9. Bibliographie vérifiée avant publication.
> 10. Write-back avant `/compact` + relire SOUL-CORE après.
> 11. Vérifier chaque action (résultat observé, pas affirmé).
> 12. Ne jamais inventer de source.
>
> Fichiers concernés : `docs/system/sool-core-constraints.md` (nouveau) · `SOUL.md` (section compaction) · `AGENTS.md` (RÈGLE BOOTSTRAP).

**P2 — Étendre « masquer plutôt que résumer » à l'orchestrateur** (responsable : Dobby)
> En cas de pression de contexte, déporter les résultats d'outils anciens vers un fichier + pointeur au lieu de les résumer. Fichiers concernés : `AGENTS.md` (règle contexte) · `docs/system/dobby-memory-bootstrap.md`.

**P2 — Adopter les seuils 60/75/85 % + canari cache < 70 %** (responsable : Dobby)
> Encoder les callbacks de seuil dans la règle de gestion de contexte, et traiter un hit rate sous ~70 % comme un incident de préfixe (TTL / compaction trop fréquente / préfixe modifié). Fichier concerné : `AGENTS.md` (RÈGLE contexte/cache).

**P2 — Ajouter le chiffre single-agent à la règle de délégation** (responsable : Dobby)
> Compléter « divisible avant de paralléliser » par : multi-agent auto-généré sous-performe (jusqu'à 10× le coût) ; garder un baseline single-agent comme référence. Fichier concerné : `AGENTS.md` (RÈGLE DÉLÉGATION).

---

## À ratifier par JC

1. **P1 — SOUL-CORE / Constraint Pinning** : valider le bloc de 12 règles + création de `docs/system/sool-core-constraints.md` (la parade la plus importante, vu que DeepSeek est le modèle le plus exposé).
2. **P2 — masquer ≠ résumer** + **seuils 60/75/85** + **canari cache 70 %**.
3. **Veille (pas action)** : DeepSeek Harness `dsh` (preview, instable) — à surveiller seulement.

---

*Rapport Dobby 🦉 — continuité du 06/12. Compteur « semaines sans action réelle » : 1 (le chantier P1 touche le cœur SOUL et attend ta ratification). Chiffres Jwalapuram relayés de seconde main — à re-vérifier sur l'arXiv avant toute citation externe.*
