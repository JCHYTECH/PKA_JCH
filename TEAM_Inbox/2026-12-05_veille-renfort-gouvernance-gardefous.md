# Veille — Renfort de gouvernance : garde-fous et modèles de permission pour agents autonomes

- **Date** : 2026-12-05
- **Auteur** : Dobby 🦉 (agent de recherche web, délégation JC)
- **Commande** : identifier les meilleurs garde-fous / modèles de permission pour agents IA autonomes et les transposer au harnais PKA
- **Contexte interne** : `bin/pka-gate` (decision-gate, modes ghost/enforce, questions G1–G4, journal `_local/state/decision-gate.log`) ; analyse OpenAI « Dots » du 2026-12-05 (`TEAM_Inbox/2026-12-05_dobby_analyse-transcript-chatgpt-dots.md`)
- **Méthode** : `web_search` (Tavily) sur 6 angles (HITL, policy engine, moindre privilège, sandboxing, kill switch, mémoire, credentials, observabilité) + `fetch_url` / téléchargement PDF sur les sources primaires, puis lecture directe. Sources ✅ = **ouvertes et lues** ; ⚠️ = extrait de moteur de recherche seulement (voir §7).
- **Statut** : livrable de veille. Aucun code modifié, aucun branchement effectué.

---

## 0. Résumé exécutif

L'état de l'art 2025-2026 a convergé sur une idée simple, formulée presque mot pour mot par des sources indépendantes : **les garde-fous qui vivent dans le prompt ne sont pas des garde-fous**. IMDA l'écrit noir sur blanc — « *Enforce human approval through system-level controls where possible, vs prompt-layer guardrails, which may be bypassed or "forgotten"* » — et OWASP range l'injection de consignes dans le prompt parmi les contournements attendus.

`bin/pka-gate` est aujourd'hui à mi-chemin : le **pré-contrôle déterministe** (`check`, liste `HARD_BLOCK`) est du bon côté de la frontière ; le **scoring sémantique G1–G4** est du mauvais (c'est le modèle qui s'auto-évalue, donc contournable par injection ou simple oubli). Le renfort le plus rentable n'est donc pas « plus de questions », c'est **déplacer l'autorité hors du modèle** : politique versionnée, approbation liée aux arguments, jetons courts, sandbox OS, kill switch consulté par tous les points d'entrée.

Trois actions à fort levier, dans cet ordre :

1. **Sortir `HARD_BLOCK` du code** vers `docs/system/gate-policy.json` (versionné git, hashé) + `pka-gate check --json` → politique auditable, modifiable sans toucher au script, diffable en revue. *(P1)*
2. **Rendre l'approbation non-transférable** : un `ESCALADE` produit un jeton lié au hash exact (action + arguments + expiration) ; sans jeton valide, refus. *(P3)*
3. **Kill switch réel** : `_local/state/KILL` consulté par `bin/dobby.sh`, `bin/pka-loop`, tous les watchers launchd et `pka-gate` lui-même. Aujourd'hui il n'existe aucun point d'arrêt unique. *(P6)*

Sur les « Dots » : trois de leurs garde-fous revendiqués (kill switch, auto-review, règles de validation) sont transposables — et PKA peut faire **mieux** sur le quatrième, la mémoire. Dots ne permet pas de consulter ni supprimer un souvenir précis ; PKA a déjà `bin/pka-memory-review` en écriture *gated*. Le pattern P7 formalise ce qui manque : provenance, score de confiance, expiration, reçu d'effacement.

---

## 1. Ce qui a convergé en 2025-2026 (le socle commun)

Six idées reviennent dans toutes les sources sérieuses, avec des mots différents :

| # | Idée | Formulation source |
|---|------|--------------------|
| 1 | **Le contrôle doit être structurel, pas discursif** | OWASP : « *Treat LLM or planner outputs as untrusted* » ; IMDA : approbation « *through system-level controls… vs prompt-layer guardrails* » |
| 2 | **Moindre agence, pas seulement moindre privilège** | OWASP introduit « **Least-Agency** » : « *avoid unnecessary autonomy; deploying agentic behavior where it is not needed expands the attack surface without adding value* » |
| 3 | **L'identité de l'agent est la frontière d'autorisation** | OWASP ASI03 : sans identité propre, l'agent tombe dans un « *attribution gap* » qui rend le moindre privilège inapplicable |
| 4 | **Approbation humaine = parcimonieuse et mesurée** | IMDA : approuver « *at significant checkpoints* » et « *regularly audit the effectiveness of such human approvals* » (contre le biais d'automatisation) |
| 5 | **Fail-closed par défaut** | OpenAI : « *fail closed if review times out or becomes unavailable* » ; OWASP : « *Fail closed on ambiguous resolution* » |
| 6 | **Observabilité non négociable** | OWASP : « *strong observability becomes non-negotiable* » ; logs immuables, signés, attribuables |

Conséquence pour PKA : les 8 patterns ci-dessous ne sont pas 8 idées exotiques, ce sont 8 **mécanismes** qui matérialisent ces 6 principes dans des fichiers et scripts existants.

---

## 2. Les 8 patterns

> Convention : **(a)** nom · **(b)** principe · **(c)** intégration PKA · **(d)** source · puis effort (S/M/L), priorité, piège à éviter.

---

### P1 — Intent Gate : la politique s'applique *avant* le modèle, en code versionné

**(a) Nom** : Policy Enforcement Point séparé (« Intent Gate », PEP/PDP).

**(b) Principe** : la sortie du planificateur (LLM) est traitée comme **non fiable**. Un point d'application de politique, distinct du modèle et évalué avant l'exécution, valide l'intention, les arguments, le schéma, les quotas, et rend un verdict `ALLOW / CONSTRAIN / DENY / ESCALATE`. La politique est un **artefact versionné** (policy-as-code), pas une consigne dans un prompt : elle se relit, se diffe, se teste. En cas d'ambiguïté → refus (fail-closed), pas d'exécution « au bénéfice du doute ».

**(c) Intégration PKA** :
- Extraire `HARD_BLOCK` (`bin/pka-gate:44-55`) vers **`docs/system/gate-policy.json`** : `{"version": 3, "rules": [{"id": "GIT_FORCE", "match": "regex", "pattern": "...", "verdict": "BLOC", "tier": 3, "source": "securite-sauvegardes.md#regle-2"}]}`. Le script ne garde que le moteur d'évaluation.
- Ajouter `pka-gate check --json` → `{"verdict": "BLOC", "rule_id": "GIT_FORCE", "tier": 3, "policy_version": 3}` : aujourd'hui `check` ne renvoie qu'un texte tabulé (`bin/pka-gate:104-109`), inexploitable par un hook.
- `docs/system/gate-policy.json` hashé dans un `gate-policy.lock` (même esprit que `skills-lock.json` / `computedHash`) : toute modification de la politique devient un événement visible en revue.
- `skills/decision-gate/SKILL.md` § « Liste de blocage absolu » devient une **vue** (« source de vérité : `docs/system/gate-policy.json` »), pas une seconde copie qui dérive — la duplication existe déjà aujourd'hui entre le SKILL.md et `HARD_BLOCK`.
- Brancher le gate en `PreToolUse` (hook) et/ou via un wrapper `bin/pka-gate exec -- <cmd>` ; garder `ghost` par défaut, `enforce` après calibration (mécanique déjà en place, `bin/pka-gate:203-209`).

**(d) Source** : OWASP Top 10 for Agentic Applications 2026, **ASI02 mitigation #4** (« Policy Enforcement Middleware ("Intent Gate")… A pre-execution Policy Enforcement Point (PEP/PDP) validates intent and arguments, enforces schemas and rate limits, issues short-lived credentials, and revokes or audits on drift ») et **#7** (fail-closed on ambiguity) — https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf ✅ (p. 13-14)

**Effort** : M · **Priorité** : 1 · **Piège** : garder la politique dans le SKILL.md *et* dans le JSON. Deux sources de vérité = dérive garantie.

---

### P2 — Paliers d'autonomie graduée, par spécialiste et par tâche

**(a) Nom** : Graduated autonomy / niveaux d'implication humaine.

**(b) Principe** : l'autonomie est un **choix de conception séparé de la capacité**, réglé par tâche et non par agent, et borné par 4 niveaux d'implication humaine. IMDA (framework agentique, janv. 2026) les nomme ainsi :
1. **L'agent propose, l'humain opère** — l'humain approuve chaque étape ;
2. **Agent et humain collaborent** — approbation aux étapes significatives (écriture DB, paiement), l'humain peut reprendre la main à tout moment ;
3. **L'agent opère, l'humain approuve** — approbation seulement aux étapes critiques ou en cas d'échec (suppression, paiement au-delà d'un seuil) ;
4. **L'agent opère, l'humain observe** — pas d'approbation, audit a posteriori.

Le niveau se **gagne par preuve** (et se perd en cas de dérive) ; l'organisation doit « *gradually roll out agents by limiting to certain users or features first* » et **auditer l'efficacité** des approbations — sinon le clic « approuver » devient un tampon automatique.

**(c) Intégration PKA** :
- Ajouter un champ `autonomy: 1|2|3|4` au frontmatter des profils (`TEAM/PROFIL-TEMPLATE.md` § frontmatter obligatoire) et une colonne dans `TEAM/ROSTER.md` (colonnes actuelles : Name / Animal / Role / Status / Tables owned).
- `docs/system/models-routing.json` gagne `autonomy_ceiling` par cible ; `bin/pka-delegate` **refuse** de router une tâche sortante/destructive vers un agent dont le plafond < 3. La délégation devient bornée par le profil, pas par la bonne volonté du routeur.
- `bin/pka-gate status` affiche, en plus du mode, le plafond de l'agent appelant (`--agent <nom>`) : un `ESCALADE` devient `BLOC` si `tier_action > autonomy_ceiling`.
- `bin/pka-memory-review` / `compound-memoire` : une promotion de niveau doit être un événement daté et motivé (`TEAM/team.db` → table `autonomy_events`), avec démotivation possible.
- Les 31 spécialistes ne sont pas à reclasser à la main : dériver le niveau par défaut de ce qu'ils possèdent déjà (`tables_owned` : `knowledge` lecture → 3 ; `inbox` écriture → 3 ; Dobby « oversees all (no direct write) » → 3 avec plafond explicite).

**(d) Source** : IMDA, *Model AI Governance Framework for Agentic AI* (v1.0, 22 janv. 2026) — les 4 niveaux verbatim p. 9-10 ; « bound autonomy », « audit the effectiveness of human oversight », « gradually roll out agents » p. 10-14 — https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf ✅ + factsheet https://www.imda.gov.sg/-/media/imda/files/news-and-events/media-room/media-releases/2026/01/factsheet-model-ai-governance-framework-for-agentic-ai.pdf ✅

**Effort** : M · **Priorité** : 2 · **Piège** : classer les agents au lieu des **actions**. Un agent « niveau 4 » qui lit la connaissance n'a pas le droit d'écrire ; c'est le couple (agent × type d'action) qui porte le niveau.

---

### P3 — Approbation liée aux arguments, révocable, fail-closed dans le temps

**(a) Nom** : Argument-bound approval + anti-TOCTOU.

**(b) Principe** : on n'approuve pas une *intention*, on approuve **un appel d'outil avec ses arguments exacts**. Si les arguments changent, la décision est périmée et doit être redemandée. Si personne ne répond, le défaut est le **refus** (deny-by-default, expiration par classe d'action). Enfin, l'autorisation doit être **revalidée au moment d'exécuter** : entre le contrôle et l'usage (TOCTOU), les droits ont pu changer.

**(c) Intégration PKA** :
- `bin/pka-gate approve --action "<cmd>" --g1..g4 --ttl 1800` → écrit `_local/state/approvals/PKA-APR-<sha256(action|args|expiry)[:10]>.json` avec `{action, sha, issued_by: "JC", expires_at}`.
- `bin/pka-gate check` exige `--approval <token>` dès qu'un verdict `ESCALADE` est requis en mode `enforce` : le `sha256(commande)` doit matcher et `now < expires_at`, sinon `BLOC`. Le jeton n'est **pas** réutilisable sur une commande altérée d'un caractère.
- `_local/state/approvals/` purgé par `bin/pka-cleanup` au-delà de 7 jours ; chaque usage écrit une ligne dans `decision-gate.log` (`approval: "PKA-APR-…"`, `approval_reuse: false|true`).
- `skills/decision-gate/SKILL.md` : le format de sortie gagne une ligne `APPROBATION : <token> | aucune` et la règle « un jeton = une commande = un TTL ». Aujourd'hui, le journal logge un verdict sans aucune notion de consentement lié (`bin/pka-gate:134-147`, le champ `jc` est du texte libre).
- En `ghost`, le jeton n'est pas exigé : on logge seulement « jeton qui aurait été requis » — la calibration reste intacte.

**(d) Sources** :
- OpenAI, *Guardrails and human review* : « *Bind approval to those arguments and request a new decision if they change* » + « *fail closed if review times out or becomes unavailable* » — https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md ✅
- OWASP Agentic 2026, **ASI03** « *Time-of-Check to Time-of-Use (TOCTOU) in Agent Workflows* » — ✅ (p. 16)

**Effort** : M · **Priorité** : 1 · **Piège** : approuver « rm -rf sur /tmp » puis laisser passer « rm -rf sur ~ » parce que le jeton est réutilisé. D'où le hash, et d'où le TTL.

---

### P4 — Sandbox OS + egress deny-by-default pour tout code exécuté

**(a) Nom** : Isolation d'exécution + allowlist réseau.

**(b) Principe** : une sandbox est la **seule couche qu'une injection de prompt ne peut pas convaincre** — elle est appliquée par l'OS, pas par le modèle. Deux nuances contre-intuitives, vérifiées dans la documentation Anthropic : la sandbox **ne couvre que les commandes shell** (les outils fichiers, les serveurs MCP et les hooks passent à côté, avec les pleins droits du process), et elle ne vaut que combinée à un **contrôle d'egress** — un bac à sable parfaitement isolé qui peut joindre n'importe quel hôte exfiltre tout. Donc : deny-by-default réseau, allowlist explicite, sandbox *dans* la politique réseau et pas à la place.

**(c) Intégration PKA** :
- Profil Seatbelt macOS **`scripts/sandbox/pka-agent.sb`** : écriture limitée à `PKA_JCH/**` + `_local/tmp/**` + `$TMPDIR` ; lecture refusée sur `JCH_PRIVATE/**` ; réseau refusé sauf allowlist (`api.deepseek.com`, endpoints Ollama/OpenRouter si utilisés).
- Wrapper **`bin/pka-sandbox`** appliqué aux boucles **non supervisées** : `bin/pka-loop`, `bin/pka-graphify-auto`, `scripts/cron-retro-local.sh`, `scripts/cron-skill-generator.sh`. C'est exactement le profil d'usage « agent qui tourne la nuit sans personne » — celui où l'approbation humaine ne peut pas sauver la mise.
- `scripts/pka_system_check.py` / `bin/pka-system-check` : vérifier que les boucles lancées par launchd passent bien par `pka-sandbox` (test négatif : une écriture hors `PKA_JCH` doit **échouer**).
- Limite à écrire noir sur blanc dans `docs/system/securite-sauvegardes.md` : `sandbox-exec` est déprécié par Apple (fonctionnel mais non documenté). Alternative durable si ça casse : compte macOS dédié `pka` + ACL, ou exécution des boucles risquées sur la M1.

**(d) Sources** :
- Anthropic, *Configure the sandboxed Bash tool* : « *The sandbox covers shell commands only. Claude's file tools, MCP servers, and hooks run outside it* » ; Seatbelt/bubblewrap + proxy réseau ; « a contained agent can still… » (voir aussi `sandbox.credentials`) — https://code.claude.com/docs/en/sandboxing.md ✅
- OWASP Agentic 2026, **ASI02 mitigation #3** : « *Execution Sandboxes and Egress Controls. Run tool or code execution in isolated sandboxes. Enforce outbound allowlists and deny all non-approved network destinations* » — ✅ (p. 14)

**Effort** : M · **Priorité** : 3 · **Piège** : croire que la sandbox protège les outils fichiers/MCP. Elle ne couvre que le shell — la lecture de `JCH_PRIVATE/` doit donc aussi être bloquée côté politique (P1) et côté credentials (P5).

---

### P5 — Confinement des credentials : l'agent ne doit jamais *pouvoir lire* le secret

**(a) Nom** : Credential broker / placeholder + JIT ephemeral.

**(b) Principe** : la seule protection qui tient face à une injection, c'est que le secret **ne soit pas dans l'environnement adressable de l'agent**. Deux mécanismes se combinent :
- **deny / mask + substitution à l'egress** : l'agent voit un placeholder (sentinelle), un proxy substitue la vraie valeur sur les requêtes sortantes vers des hôtes autorisés ;
- **JIT / éphémère** : à défaut, un jeton court (minutes), scopé à une ressource, révoqué en fin de tâche — le secret long-vie reste dans le broker/vault.

Nuance importante (et honnête) : « court » n'est pas « illisible ». Un jeton temporaire reste copiable pendant sa fenêtre ; d'où le besoin d'y ajouter allowlist de destination et scoping par requête.

**(c) Intégration PKA** :
- **Constat de terrain (à traiter)** : `~/.deepseek/config.toml` contient une clé API **en clair** (valeur non reproduite ici — règle 1 de `securite-sauvegardes.md`) et `JCH_PRIVATE/credentials-central.md` reste la source de vérité. Aujourd'hui, tout process lancé par l'agent peut lire les deux.
- `bin/dobby.sh` / `bin/lancer-*.command` : récupérer les secrets au lancement via le **Keychain macOS** (`security find-generic-password -s pka-deepseek -w`) et les exporter dans l'environnement **du seul process enfant**, jamais dans un fichier.
- `bin/pka-gate` : les motifs « accès secret » (`bin/pka-gate:53`) passent de `ESCALADE` à **`BLOC`** quand la cible est `credentials-central.md`, `.env`, `id_*`, ou toute commande qui *imprime* un secret (`env`, `printenv`, `echo $*_KEY`, `cat *.pem`). En mode ghost, on ne bloque pas — on mesure combien de fois ça arrive.
- `scripts/pka_security_audit.py` : ajouter un contrôle « secret en clair hors `JCH_PRIVATE/` » (déjà dans l'esprit de `docs/system/revue-secrets-2026-10-28.md`) et un contrôle « fichier `~/.deepseek/config.toml` lisible par tous » (`chmod 600`).
- `sandbox.credentials` équivalent PKA : dans le profil Seatbelt (P4), `deny` en lecture sur `JCH_PRIVATE/` et `~/.deepseek/config.toml`, `unset` des variables `*_TOKEN`, `*_KEY` avant chaque commande sandboxée.

**(d) Sources** :
- Anthropic, *Configure the sandboxed Bash tool* § *Protect credentials* / *Mask credentials* : modes `deny` / `mask`, « *Claude Code shows sandboxed commands a per-session placeholder called the sentinel, and the sandbox proxy substitutes the real value on outbound requests to hosts you allow* » — https://code.claude.com/docs/en/sandboxing.md ✅
- OWASP Agentic 2026, **ASI02 #6** : « *Just-in-Time and Ephemeral Access. Grant temporary credentials or API tokens that expire immediately after use. Bind keys to specific user sessions* » — ✅ (p. 14) ; **ASI03** « *Memory-Based Privilege Retention & Data Leakage* » (agents qui mettent en cache des credentials) — ✅ (p. 15)

**Effort** : M · **Priorité** : 2 · **Piège** : « secretless » marketing — un broker détient toujours un credential ; ce qui change, c'est qu'il n'est pas dans le process de l'agent. Ne pas confondre avec une rotation de clé.

---

### P6 — Kill switch humain **et** circuit breaker automatique (deux organes, pas un)

**(a) Nom** : Kill switch (autorité humaine) + circuit breaker (seuils automatiques) + containment (révocation/quarantaine).

**(b) Principe** : ce sont deux outils différents, souvent confondus :
- le **kill switch** est une **autorité humaine** : il arrête tout, immédiatement, et **ne redémarre pas tout seul** — c'est un humain qui décide de relancer ;
- le **circuit breaker** est **automatique** et piloté par des seuils comportementaux (N appels d'outil en M minutes, même appel identique répété, erreurs consécutives, vélocité de coût), évalué **hors du contexte d'exécution de l'agent** pour que le « pause » soit réellement appliqué par l'infrastructure et pas par la bonne volonté du modèle.

Le containment complète : révoquer le credential, mettre l'agent en quarantaine, journaliser l'événement (déclencheur, étape courante, coût cumulé) pour l'analyse post-incident.

**(c) Intégration PKA** :
- **`bin/pka-kill`** : `bin/pka-kill on "raison"` pose `_local/state/KILL` (JSON : `{ts, raison, par: "JC"}`) ; `off` exige une confirmation explicite (`--yes`). *Rien* ne peut le lever automatiquement.
- **Points de contrôle** (là où le flag est lu en entrée) : `bin/dobby.sh`, `bin/pka-loop`, `scripts/dobby_loop_watcher.py`, `bin/pka-gate` (pré-contrôle → verdict `BLOC` global), et chaque `bin/pka-watch-*` / entrée launchd. Un seul fichier, N lecteurs.
- **Circuit breaker** dans `scripts/dobby_loop_watcher.py` (qui surveille déjà les boucles) : compteurs dérivés de `_local/state/agent-usage.json` + `_local/state/loop_watcher_state.json` ; seuils → écriture dans `_local/state/breaker.log` + suspension + notification `bin/dobby-speak`/inbox.
- **Budget d'outils adaptatif** : `bin/pka-gate` refuse au-delà de N actions/heure par agent (compteur dans `decision-gate.log`, donc déjà présent) — réponse directe au « runaway cost ».
- Le rapport du breaker doit être **auto-portant** : déclencheur, étape, coût cumulé, dernières 5 actions. Sans ce snapshot, un arrêt est indiagnosticable.

**(d) Sources** :
- OWASP Agentic 2026, **ASI10 mitigation #4** : « *Implement rapid mechanisms like kill-switches and credential revocation to instantly disable rogue agents. Quarantine suspicious agents in sandboxed environments for forensic review* » — ✅ (p. 37)
- OWASP Agentic 2026, **ASI08 mitigation #7** : « *Implement blast-radius guardrails such as quotas, progress caps, circuit breakers between planner and executor* » — ✅ (p. 32) ; **ASI02 #5** « *Adaptive Tool Budgeting* » ✅ (p. 14)
- ⚠️ Commerciaux/consultants (non utilisés comme source de vérité, mais convergence forte sur la distinction kill switch / circuit breaker) : https://www.institutepm.com/knowledge-hub/ai-agent-kill-switch-design ⚠️

**Effort** : S–M · **Priorité** : 1 · **Piège** : un « kill switch » qui tue le process en cours mais laisse les launchd relancer 5 minutes plus tard. Il faut un flag persistant **et** un point de contrôle dans les lanceurs.

---

### P7 — Mémoire inspectable, segmentée, expirante — et effaçable avec reçu

**(a) Nom** : Inspectable / governable agent memory.

**(b) Principe** : la mémoire persistante est un **traitement de données confidentielles** à part entière, et le point le plus faible des agents commerciaux (Dots : mémoire opaque, non consultable, non supprimable à l'unité). Six règles la rendent gouvernable :
1. **Validation avant écriture** — scanner tout nouveau contenu mémorisé (règles + IA) avant commit ;
2. **Segmentation** — isoler sessions et domaines ; pas de contexte partagé entre deux usages ;
3. **Provenance + confiance + décroissance** — chaque entrée porte sa source et un score ; les entrées non vérifiées **expirent** ;
4. **Pas de ré-ingestion de ses propres sorties** (auto-contamination / « bootstrap poisoning ») ;
5. **Inspection et effacement** avec **preuve** (journal d'effacement : id, raison, timestamp, exécutant) ;
6. **Rollback / quarantaine** en cas de suspicion d'empoisonnement.

**(c) Intégration PKA** :
- `MEMORY.md` : ajouter par entrée les champs `source:` / `trust:` (0–1) / `expires:` — la mémoire PKA est déjà un fichier texte diffable, c'est un avantage structurel sur Dots, il suffit de le *rendre exploitable*.
- `bin/pka-memory-review` (déjà « gated » : `review`/`skills`/`fts` n'écrivent rien, `apply` sauvegarde `MEMORY.md` avant écriture) :
  - ajouter **`forget --id|--pattern --reason "<motif>"`** → suppression + entrée dans `_local/state/memory-audit.jsonl` (reçu : `{ts, ids, pattern, raison, par, backup}`);
  - ajouter un **filtre d'expiration** : toute entrée `expires < today` et `trust < 0.5` sort du contexte injecté (archivée, pas supprimée).
- `compound-memoire` : formaliser l'interdiction d'auto-ingestion (une sortie d'agent n'entre en mémoire qu'après validation JC — c'est déjà la pratique, en faire une règle écrite du skill).
- `TEAM/team.db` : table `memory_audit` (miroir requêtable de `memory-audit.jsonl`) + index sur `source` pour répondre à « d'où vient ce que tu sais ? ».
- `skills/ingest` / `scripts/*_watch.py` : tout contenu entrant (mail, page, transcript) est marqué `trust: 0.3, source: external` — donc *jamais* promu automatiquement en règle.

**(d) Sources** :
- OWASP Agentic 2026, **ASI06 mitigations #2, #4, #6, #7, #8, #9** (validation avant commit ; segmentation ; provenance et détection d'anomalies ; snapshots/rollback ; « *Expire unverified memory to limit poison persistence* » ; « *Require two factors to surface high-impact memory… decay low-trust entries over time* ») — ✅ (p. 25-26)
- OWASP Agentic 2026, **ASI06 #6** : « *Prevent automatic re-ingestion of an agent's own generated outputs into trusted memory* » — ✅ (p. 26)

**Effort** : M · **Priorité** : 2 · **Piège** : confondre « supprimer » et « rendre inaccessible ». Un `delete()` qui répond 200 ne dit rien de ce que renverra la requête suivante — d'où le reçu et le backup daté.

---

### P8 — Manifeste de comportement signé + observabilité normalisée (traçabilité non répudiable)

**(a) Nom** : Behavioral manifest + spans `gen_ai.*`.

**(b) Principe** : chaque agent **déclare** à l'avance ce qu'il sait faire (outils, ressources, portée, niveau d'autonomie) dans un manifeste versionné et hashé ; ce manifeste est **validé avant chaque action** par l'orchestrateur, et tout écart (outil non déclaré, tentative d'exfiltration) est une anomalie. En parallèle, chaque action émet une trace **au format standard** — c'est ce qui rend les logs comparables, corrélables et auditables sans lire le code.

**(c) Intégration PKA** :
- **`agents-lock.json`** (frère de `skills-lock.json`, dont le format `computedHash` existe déjà) : un bloc par membre de `TEAM/` → `{agent, profile_sha256, tools_allowed[], tables_allowed[], autonomy_ceiling, prompt_version}`. Généré par un `scripts/generate_agents_lock.py`, vérifié par `bin/pka-system-check` et par `pka-gate` à l'entrée de session.
- `scripts/pka_llm_trace.py` (table `team.db → llm_calls`) : étendre avec `agent_name`, `tool_name`, `call_id`, `gate_verdict`, `approval_token` — la table existe déjà et logge déjà coût/tokens par script ; il manque l'identité agent/outil, c'est-à-dire exactement les champs `gen_ai.agent.name` / `gen_ai.tool.name` / `gen_ai.tool.call.id` de la spec OTel.
- `bin/pka-gate log` : accepter `--call-id` → jointure `decision-gate.log` ↔ `llm_calls`. On obtient la chaîne complète : **décision → approbation → appel → coût → effet**. C'est ce que ni Dots ni la plupart des harnais ne savent faire.
- `bin/pka-qc` / `bin/pka-transcript` : produire un digest journalier (actions, verdicts, overrides, coût) — l'auditabilité doit être *lisible par JC en 30 secondes*, sinon elle ne sera pas lue.

**(d) Sources** :
- OWASP Agentic 2026, **ASI10 mitigations #1 et #5** : logs « *comprehensive, immutable and signed* » ; « *Attach signed behavioral manifests declaring expected capabilities, tools, and goals that are validated by orchestration services before each action* » — ✅ (p. 37)
- OpenTelemetry, *Semantic Conventions for GenAI agent and framework spans* (spans `create_agent`, `invoke_agent`, `plan`, `execute_tool` ; statut *Development* au 2026-12-05) — https://raw.githubusercontent.com/open-telemetry/semantic-conventions-genai/main/docs/gen-ai/gen-ai-agent-spans.md ✅

**Effort** : M · **Priorité** : 3 · **Piège** : viser l'exhaustivité du contenu (prompts complets en clair) — c'est un risque PII, et la spec OTel elle-même met les contenus en *opt-in*. Logguer les **métadonnées d'action**, pas les payloads.

---

## 3. Tableau de synthèse

| # | Pattern | Angle couvert | Fichier(s) PKA touché(s) | Effort | Priorité |
|---|---------|---------------|--------------------------|--------|----------|
| P1 | Intent Gate (policy-as-code) | approval gate / policy engine | `docs/system/gate-policy.json` (créé), `bin/pka-gate`, `skills/decision-gate/SKILL.md` | M | **1** |
| P2 | Autonomie graduée | moindre privilège / moindre agence | `TEAM/PROFIL-TEMPLATE.md`, `TEAM/ROSTER.md`, `docs/system/models-routing.json`, `bin/pka-delegate` | M | 2 |
| P3 | Approbation liée aux arguments | human-in-the-loop | `bin/pka-gate` (`approve`), `_local/state/approvals/`, `bin/pka-cleanup` | M | **1** |
| P4 | Sandbox + egress deny | sandboxing | `scripts/sandbox/pka-agent.sb` (créé), `bin/pka-sandbox` (créé), boucles launchd | M | 3 |
| P5 | Confinement credentials | vault / credential confinement | `bin/dobby.sh`, `bin/pka-gate:53`, `scripts/pka_security_audit.py`, profil Seatbelt | M | 2 |
| P6 | Kill switch + circuit breaker | kill switch | `bin/pka-kill` (créé), `scripts/dobby_loop_watcher.py`, `bin/pka-gate` | S–M | **1** |
| P7 | Mémoire inspectable + reçu d'effacement | gestion mémoire | `MEMORY.md`, `bin/pka-memory-review`, `TEAM/team.db` | M | 2 |
| P8 | Manifeste signé + spans normalisés | observabilité | `agents-lock.json` (créé), `scripts/pka_llm_trace.py`, `bin/pka-gate log` | M | 3 |

**Couverture des 8 angles demandés** : human-in-the-loop → P3 · approval gates / policy engine → P1 · moindre privilège → P2 (+ P5) · sandboxing → P4 · kill switch → P6 · mémoire → P7 · credentials / vault → P5 · observabilité → P8.

---

## 4. Ce que PKA fait déjà bien (ne pas reconstruire)

| Acquis | Fichier | Pourquoi c'est au niveau de l'état de l'art |
|--------|---------|---------------------------------------------|
| Mode **fantôme** avant enforcement | `bin/pka-gate:173-208` | C'est exactement ce que demande IMDA (« gradually roll out… first », auditer l'efficacité des approbations). Peu de harnais ont ce mécanisme de calibration. |
| **Journal de décision** JSONL | `_local/state/decision-gate.log` | Base de l'auditabilité (ASI08 #10, ASI10 #1). Il manque la corrélation avec les appels LLM (P8). |
| Écriture mémoire **gated** (rien n'est écrit par défaut) | `bin/pka-memory-review` | Dépasse Dots : rapport stagé + backup avant `apply`. P7 ne fait qu'ajouter provenance / expiration / reçu. |
| **Registre MCP** + scan d'injection dans les descriptions d'outils | `scripts/pka_mcp_guard.py` (registre `JCH_Inbox/99_SYSTEM/mcp_registry.json`, `freeze`, `audit`) | Réponse directe à ASI02 « tool poisoning » et au version-pinning ; c'est le « semantic firewall » avant l'heure. |
| Garde anti-injection d'entrée | `scripts/pka_prompt_guard.py` | Couvre ASI01 côté contenu entrant — ce que le gate ne fait pas. |
| **Niveaux de confidentialité** explicites | `docs/system/securite-sauvegardes.md` (🔴 privé / 🟡 interne / 🟢 public) | Taxonomie de données qui manque à la plupart des déploiements ; elle doit devenir une **entrée de la politique** (P1/P2), pas rester une consigne. |
| **Hachage des skills** tiers | `skills-lock.json` (`computedHash`) | Équivalent d'une AIBOM partielle (ASI04). P8 étend la même idée aux agents. |
| Audit sécurité non destructif | `scripts/pka_security_audit.py` | Point d'accroche naturel pour P5. |

---

## 5. Dots → PKA : ce qu'on transpose, ce qu'on fait mieux

| Garde-fou Dots (revendiqué) | Équivalent PKA aujourd'hui | Pattern qui le rend **réel** |
|-----------------------------|----------------------------|------------------------------|
| Règles de validation personnalisées (« toujours demander avant d'envoyer un mail ») | `skills/decision-gate` G2 (sortant → escalade systématique) | **P1 + P3** : la règle devient une ligne de politique + un jeton lié à la commande |
| Kill switch | ❌ inexistant (aucun point d'arrêt unique) | **P6** |
| « Auto-review » (bloque l'envoi inopiné d'un mail confidentiel) | G3 + liste absolue « accès secret » | **P1** (règles machine) + **P5** (le secret n'est pas lisible) |
| Surveillance pouvant suspendre le Dot | `scripts/dobby_loop_watcher.py` (surveille les boucles) | **P6** (circuit breaker + seuils chiffrés) |
| Mémoire : opaque, non consultable, non supprimable à l'unité | `MEMORY.md` + `bin/pka-memory-review` (diffable, gated) | **P7** — PKA peut produire un **reçu d'effacement**, ce que Dots ne sait pas faire |
| Permissions partagées ChatGPT / Codex | Séparation par profil `TEAM/*.md` + `tables_owned` | **P2** (plafond d'autonomie) + **P8** (manifeste) |
| Prompt injection : « réduit sans éliminer » | `scripts/pka_prompt_guard.py` + `pka_mcp_guard.py` | **P4** (la sandbox ne se discute pas) |

**Conclusion** : les 3 garde-fous « vitrine » de Dots sont transposables en 3 fichiers ; le 4e (mémoire) est l'endroit où PKA est **structurellement supérieur** — encore faut-il le prouver par un mécanisme, pas par une intention.

---

## 6. Plan d'action proposé (3 vagues)

**Vague 1 — cette semaine (arrêter le risque, ~1 jour de travail)**
1. `bin/pka-kill` + points de contrôle dans `bin/dobby.sh`, `bin/pka-loop`, `dobby_loop_watcher.py`, `bin/pka-gate` (P6, effort S).
2. `docs/system/gate-policy.json` + `pka-gate check --json` ; le SKILL.md pointe vers la politique (P1).
3. `chmod 600 ~/.deepseek/config.toml` + motif « impression de secret » passé en `BLOC` (P5, partiel immédiat).

**Vague 2 — deux semaines (rendre l'approbation et la mémoire gouvernables)**
4. `pka-gate approve` / jetons `PKA-APR-*` + TTL + purge (P3).
5. `pka-memory-review forget` + champs `source/trust/expires` + `memory-audit.jsonl` (P7).
6. Secrets via Keychain macOS dans `bin/dobby.sh` (P5, complet).

**Vague 3 — le mois (structure)**
7. Champ `autonomy` dans les profils + plafond dans `models-routing.json` (P2).
8. Profil Seatbelt + `bin/pka-sandbox` sur les boucles nocturnes (P4).
9. `agents-lock.json` + extension de `pka_llm_trace.py` + jointure `--call-id` (P8).

**Test d'acceptation commun** (à passer avant de dire « fait ») : provoquer volontairement un `git push --force` et une lecture de `JCH_PRIVATE/credentials-central.md` en mode `enforce`, vérifier que les deux sont bloqués **et** qu'une ligne de journal contient `rule_id`, `policy_version` et `approval: null`. IMDA recommande explicitement ce type de test négatif avant déploiement.

---

## 7. Sources — statut de vérification

### ✅ Ouvertes et lues (sources de vérité de ce livrable)

| Source | Ce qui en est tiré | URL |
|--------|--------------------|-----|
| **OWASP Top 10 for Agentic Applications 2026** (OWASP Gen AI Security Project — Agentic Security Initiative, v2026, déc. 2025) — PDF lu p. 1-8, 13-17, 23-29, 32-38 | « Least-Agency » ; ASI02 mitigations #3-#8 (Intent Gate, sandbox+egress, budgeting, JIT) ; ASI03 (attribution gap, TOCTOU, privilege retention) ; ASI06 (mémoire) ; ASI07 (auth inter-agents) ; ASI08 (circuit breakers, logs) ; ASI10 (kill switch, manifeste signé, attestation) | https://genai.owasp.org/wp-content/uploads/2026/11/OWASP-Top-10-for-Agentic-Applications-2026-12.6-1-1.pdf |
| **IMDA — Model AI Governance Framework for Agentic AI** (v1.0, 22 janv. 2026) — PDF lu p. 10-14 + factsheet lu intégralement | Les 4 niveaux d'implication humaine (verbatim) ; « bound autonomy » ; audit de l'efficacité de l'oversight ; déploiement graduel ; « system-level controls vs prompt-layer guardrails » ; cas OpenClaw (agents multiples à périmètre étroit, identités/credentials dédiés, tester le HITL en tentant des actions interdites) | https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf |
| **OpenAI — Guardrails and human review** (doc Agents SDK / runtime) | Séparation guardrails / human review ; approbation liée aux arguments ; fail-closed sur timeout ; contenu récupéré = non fiable ; « *Responses API and Agents SDK applications don't automatically inherit Codex Auto-review… Add review and enforcement to your own harness* » — donc ce que fait Dots n'est **pas** hérité, il faut le construire | https://developers.openai.com/api/docs/guides/agents/guardrails-approvals.md |
| **Anthropic — Configure the sandboxed Bash tool** (doc Claude Code) | Sandbox = frontière OS ; couvre **seulement** le shell (outils fichiers / MCP / hooks dehors) ; `sandbox.credentials` modes `deny`/`mask` ; sentinelle + substitution par le proxy d'egress ; limites explicites | https://code.claude.com/docs/en/sandboxing.md |
| **OpenTelemetry — Semantic Conventions for GenAI agent and framework spans** | Spans `create_agent`, `invoke_agent`, `plan`, `execute_tool` ; statut *Development* (non stable) | https://raw.githubusercontent.com/open-telemetry/semantic-conventions-genai/main/docs/gen-ai/gen-ai-agent-spans.md |

### ⚠️ Vues en extrait seulement — non retenues comme preuve

- **AWS Architecture Blog — « Closing the AI agent trust gap with graduated autonomy »** : le HTML ne s'extrait pas (coquille JS/CSS). L'idée (tiers T1 Probation → T4 Autonomous, application par politiques Cedar, boucle de score) converge avec IMDA mais **n'est pas vérifiée** ici : https://aws.amazon.com/blogs/architecture/closing-the-ai-agent-trust-gap-with-graduated-autonomy/ ⚠️
- **Gartner — 4 niveaux d'autonomie** (observe / advise / act with approval / act autonomously, mai 2026) : vu uniquement via blogs secondaires. Le modèle retenu dans P2 est celui d'IMDA (vérifié), pas celui de Gartner. ⚠️
- Guides éditeurs/SEO sur le HITL, le kill switch et le credential brokering (NeuralTrust, Waxell, InstitutePM, Christian Posta, Atlan, Mintive, agentmodeai, Gravitee) : utiles pour la **convergence** des concepts, jamais cités comme source de vérité. Deux affirmations plausibles mais non vérifiées, à ne pas citer sans contrôle : (a) un taux d'approbation très élevé en production qui viderait le HITL de son sens ; (b) la préférence pour le credential brokering (proxy d'egress) sur le jeton court.

---

## 8. Ce que je n'ai pas retenu, et pourquoi

| Écarté | Raison |
|--------|--------|
| Plateformes de gouvernance (TrustGate, TrustGuard, Cordum, Waxell, Agent Gateway…) | Réponse « acheter un produit » à un problème que PKA résout en local avec des fichiers. Contraire au choix d'architecture du harnais. |
| MicroVM / Firecracker / E2B / Kubernetes Agent Sandbox | Puissant mais dépend d'une infra cloud ; pour un poste macOS mono-utilisateur, Seatbelt + egress (P4) couvre l'essentiel du risque réel. À reconsidérer si PKA expose des runs à des tiers. |
| Identité cryptographique par agent (mTLS, PKI, attestation HSM) | Justifié en multi-tenant ; surdimensionné pour 32 agents d'un seul propriétaire. Garder l'**idée** (manifeste + hash, P8) sans la machinerie. |
| OAuth 2.0 Token Exchange (RFC 8693) / DPoP | Pertinent le jour où un agent appellera GitHub / Slack / CRM pour PKA. Aujourd'hui : aucun besoin, donc aucune surface. |
| Réécrire `bin/pka-gate` en moteur de politiques générique (OPA / Cedar) | Le script fait 226 lignes et fait le travail. P1 suffit : séparer *données* (politique) et *moteur* (script), sans nouvelle dépendance. |

---

## 9. Limites de ce livrable

1. **Le scoring G1–G4 reste irréductible.** Aucun pattern ne supprime le jugement sémantique ; ils le **bornent** (politique machine avant, jeton d'approbation après). La liste `HARD_BLOCK` ne couvrira jamais tout : c'est une ceinture, pas une preuve.
2. **Aucun test réel effectué.** Les efforts S / M / L sont des estimations, les 9 étapes du §6 ne sont pas chiffrées en heures. Le seul chiffrage solide est Vague 1 ≈ 1 jour.
3. **OTel GenAI est en statut *Development*** : ne pas figer un schéma PKA dessus avant stabilisation ; se contenter des noms d'attributs les plus consensuels (`gen_ai.agent.name`, `gen_ai.tool.name`, `gen_ai.tool.call.id`).
4. **`sandbox-exec` (Seatbelt) est déprécié par Apple** : fonctionnel aujourd'hui, non garanti demain. À documenter comme dette assumée avec plan B (compte macOS dédié).
5. **Le risque dominant hors périmètre de ce livrable reste l'injection indirecte** (mail, page web, transcript YouTube lus par un agent). P4 la contient, P1 la borne, mais aucune des deux ne la détecte. Le seul vrai correctif restant est P5 (le secret n'est pas lisible) — c'est pour ça qu'il est en priorité 2 et pas 3.
6. **Constant de sécurité observé pendant la veille** : `~/.deepseek/config.toml` contient une clé API en clair (valeur non reproduite ici, conformément à la règle 1). Ce n'est pas un pattern, c'est un correctif à appliquer — `chmod 600` immédiat, Keychain ensuite.

---

*Livrable de veille — aucune modification du harnais effectuée. Les 8 patterns sont des propositions ; rien n'est branché, rien n'est activé en `enforce`.*
