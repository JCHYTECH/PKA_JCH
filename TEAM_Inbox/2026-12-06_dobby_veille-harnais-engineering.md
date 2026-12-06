# Veille harnais engineering — rapport hebdo

> **Date :** 2026-12-06 · **Auteur :** Dobby 🦉 · **Type :** veille harnais (exécution manuelle, 1ʳᵉ édition)
> **Compteur « semaines sans action réelle » : 0** (une correction appliquée ci-dessous)
> **Sources :** Tavily — MCP blog, 200ok, Jupiter's Lab, dev.to, aimultiple, contracollective, knowlee, paperclipped, maviklabs.

---

## TL;DR

Trois signaux forts cette semaine : **MCP passe en architecture stateless** (spec 2026-07-28, gouvernance Linux Foundation), la **compaction devient proactive** (politique de write-back *avant* compaction, Letta), et **Agent Skills devient un standard ouvert** (Anthropic, mars 2026) — le même mécanisme que nos `skills/`. Une correction appliquée (write-back avant /compact), deux chantiers proposés (migration MCP + hygiène cache).

---

## Nouveautés & impact PKA

### 🔴 1. MCP 2026-07-28 : architecture stateless + gouvernance Linux Foundation

- **Quoi :** la spec MCP devient **stateless** (Streamable HTTP, cacheable, routable) — « faire fonctionner l'infra agent comme le reste du web ». Nouveautés : OAuth/OIDC (un agent → N serveurs), W3C Trace Context, Tasks (tâches async longues), MCP Apps (UI interactive), elicitations (approbations). **Rétro-incompatible** avec les serveurs antérieurs → revue de migration nécessaire.
- **Gouvernance :** depuis déc. 2025, la *Agentic AI Foundation* (Linux Foundation) gouverne MCP — cofondée par Anthropic, OpenAI, Block ; membres platinum AWS, Google, Microsoft, Cloudflare, Bloomberg.
- **Adoption :** ~20 % des requêtes mensuelles de honeycomb.io viennent d'agents ; Cloudflare Agents SDK supporte la spec jour 0.
- **Avertissement sécurité (récurrent) :** « surexposer les outils "pour être sûr" est l'inverse de la sûreté. »
- **Sources :** `blog.modelcontextprotocol.io/posts/2026-07-28` · `200oksolutions.com/blog/best-guide-to-the-model-context-protocol-mcp-in-2026`

**Impact PKA :** nous pilotons ~10 serveurs MCP (filesystem, git, github, gcalendar, ollama, plane, playwright, lightroom…). Le passage stateless + l'avertissement de scoping touchent directement notre config `~/.deepseek/config.toml` (qui vient d'ailleurs d'être réécrit le 5 déc — le bloc MCP `lightroom` y a été retiré).

**Amélioration proposée (P1, Dobby) :** inventaire des serveurs MCP exposés, **scoping strict de chaque accès**, et revue de migration vers la spec stateless. Chemin : `docs/system/outils-index.md` (section MCP) + `~/.deepseek/config.toml`.

---

### 🔴 2. Compaction proactive : write-back *avant* compaction (Letta/MemGPT)

- **Quoi :** la politique de write-back de Letta classe chaque état **avant** la compaction : (1) doit rester chaud → mise à jour de Block ; (2) utile basse-fréquence → archivage ; (3) preuve exacte → garder le message/fichier ; (4) progrès temporaire → résumé seul. Modèle d'utilité : `HotUtility = P(nécessaire) × Coût(manqué) − CoûtToken`.
- **Piège documenté :** « les contraintes de sécurité critiques mises en archival → l'agent peut oublier de les récupérer. »
- **Source :** `jupiter-ws.cn/posts/ai-coding/agent-memory-letta-deep-dive`

**Impact PKA :** notre garde-fou « Règle après-compaction » (relire SOUL) était **réactif**. Letta ajoute l'étape **proactive** : persister l'état critique *avant* de compacter, pas seulement relire après.

**Correction appliquée ce jour :** règle `SOUL.md` étendue — « **Avant** un /compact, persister l'état critique en cours (décisions, règles nouvelles, bloqueurs) dans le thread file / MEMORY / note ». *(c'est l'action réelle de ce rapport)*

---

### 🟡 3. Agent Skills ouvert en standard (mars 2026) = nos `skills/`

- **Quoi :** Anthropic a ouvert **Agent Skills** (instructions + scripts + ressources, chargés seulement quand la tâche les appelle) comme **standard partagé en mars 2026**, utilisable sur Claude.ai, Claude Code et l'API.
- **Source :** `aimultiple.com/building-ai-agents`

**Impact PKA :** c'est exactement notre mécanisme `skills/` (load_skill, ~40 skills). Convergence confirmée — aucune action, mais ça renforce la cadence de **réévaluation des skills à chaque saut de modèle** (déjà en recommandation P1 de la revue).

---

### 🟡 4. Heuristique « single-agent d'abord, split à >10 outils »

- **Quoi :** consensus 2026 (Anthropic + OpenAI) : maximiser un **agent unique** d'abord ; ne découper que quand la **surcharge d'outils dépasse ~10 outils qui se chevauchent** ou quand les domaines de tâche sont clairement séparés. Le multi-agent se justifie par **l'auditabilité par rôle / provenance / classification de risque**, pas par la mode.
- **Sources :** `dailydoseofds.com/p/the-anatomy-of-an-agent-harness` · `knowlee.ai/blog/single-agent-vs-multi-agent-decision-framework`

**Impact PKA :** nous déléguons à 31 spécialistes. C'est le cas **légitime** (domaines séparés + auditabilité par rôle). Rappel opérationnel à encoder : avant d'ouvrir N sous-agents en parallèle, vérifier si la tâche est **divisible** ; si interdépendante, un seul agent (déjà présent dans les règles, mais pas chiffré).

---

### 🟢 5. Évaluation : Goodhart sur SWE-bench, portefeuille de benchmarks

- **Quoi :** SWE-bench Verified est **saturé** (les agents ont « mémorisé » les patterns — Goodhart). Terminal-Bench (ICLR 2026) évalue l'état final de la machine, pas un patch ; l'ordre des classements **s'inverse**. Conseil : portefeuille de benchmarks + **benchmark sur son propre domaine**, jamais un leaderboard unique.
- **Source :** `contracollective.com/blog/terminal-bench-coding-agents-cli-tasks-ranked-2026`

**Impact PKA :** pour nos choix de routage (pro vs flash), ne pas se fier à un benchmark unique. À intégrer dans `docs/system/models-routing.json` (notes d'évaluation).

---

### 🟢 6. Hygiène de cache prompt : le tueur silencieux

- **Quoi :** le cache prompt est un **match de préfixe byte-stable**. « Un seul `datetime.now()` interpolé dans le system prompt invalide tout le cache à chaque requête » — cause n°1 d'un hit rate à zéro. Cached read ≈ 1/10ᵉ à 1/25ᵉ du prix d'entrée. Audit rapide : logger `cache_read_input_tokens` ; s'il est à zéro, un invalidateur silencieux est dans le préfixe.
- **Pipeline recommandé :** planificateur frontier + exécuteur bon marché + vérificateur ; « <10 % des appels ont besoin du tier frontier. »
- **Sources :** `dev.to/thekitbase/how-to-cut-your-aillm-costs-in-2026` · `paperclipped.de/en/blog/ai-agent-cost-optimization-token-spend`

**Impact PKA :** notre préfixe (system prompt + bootstrap-context) doit rester byte-stable. Le `bootstrap-context.md` est régénéré à chaque lancement → à vérifier qu'il n'embarque pas de contenu dynamique dans le préfixe. Le pipeline « pro (frontier) + flash (exécuteur) + task_gate_run (vérificateur) » est **déjà en place** — convergence confirmée.

---

## Corrections appliquées ce jour

- **`SOUL.md`** — règle compaction étendue : **write-back avant /compact** (persister l'état critique) en plus du re-read après. *(action réelle #1)*

## À ratifier par JC

1. **P1 — Migration MCP stateless + scoping strict** des serveurs exposés (sécurité + rétro-compatibilité).
2. **P2 — Audit cache** : vérifier la byte-stabilité du préfixe (bootstrap/system prompt), logger `cache_read_input_tokens`.
3. **P2 — Encoder l'heuristique « divisible avant de paralléliser »** dans la règle de délégation.

---

*Rapport Dobby 🦉 — 1ʳᵉ édition. Compteur « semaines sans action réelle » : 0.*
