# Veille — Renfort sécurité du harnais d'agents PKA

- **Objet** : durcir la sécurité d'un système d'agents IA self-hosté ; renforcer précisément les 3 garde-fous existants.
- **Périmètre audité** : `scripts/pka_prompt_guard.py` (712 l.), `scripts/pka_mcp_guard.py` (204 l.), `bin/pka-gate` (226 l.) + `skills/decision-gate/SKILL.md`.
- **Méthode** : `web_search` (Tavily) + `fetch_url` sur sources primaires 2025-2026. **Chaque URL citée a été ouverte et son contenu lu** (voir § 7 « Journal de vérification » et § 6 « Sources vérifiées »).
- **Date** : 2026-12-05 · **Rédigé par** : agent de veille web pour Dobby 🦉

---

## 0. TL;DR — 5 constats qui changent les priorités

1. **Notre docstring MCP est mal étiquetée.** `scripts/pka_mcp_guard.py:9` annonce « tool poisoning (OWASP Agentic **ASI01**) ». Dans l'OWASP Top 10 for Agentic Applications 2026, **ASI01 = Agent Goal Hijack** ; le *tool poisoning* (descripteurs/schémas MCP falsifiés) relève d'**ASI02 — Tool Misuse and Exploitation**, et côté MCP de **MCP03:2025 — Tool Poisoning**.
2. **Le registre MCP fuit un secret.** `JCH_Inbox/99_SYSTEM/mcp_registry.json` contient une clé API Tavily **en clair** dans le tableau `args`, et le fichier **est suivi par git** (aucun `gitignore`, commit `05dd365`). C'est exactement **MCP01:2025 — Token Mismanagement and Secret Exposure**. → rotation de la clé, purge d'historique, redaction dans `cmd_freeze`.
3. **`fingerprint()` ne fait pas ce que la docstring promet.** Elle hache `name|command|args` (`scripts/pka_mcp_guard.py:112-114`), pas le « hash du schéma d'outils ». Donc **aucune détection de rug-pull** : une description d'outil qui change après approbation passe inaperçue. C'est pourtant la protection la plus structurante contre le tool poisoning.
4. **La stratégie « scanner plus fort » est un cul-de-sac documenté.** « The Attacker Moves Second » (arXiv 2510.09023) contourne **12 défenses publiées avec > 90 % de succès en attaques adaptatives**, alors qu'elles annonçaient ~0 %. Il faut **défendre par l'architecture** (Rule of Two, capacités, sandbox, egress) et garder `pka_prompt_guard.py` comme *triage + télémétrie*, pas comme frontière de sécurité.
5. **La bonne nouvelle : `pka-gate` est déjà aligné sur le standard émergent.** Ses verdicts `AUTORISER / ESCALADE / BLOC` recouvrent les verdicts `ALLOW / ESCALATE / BLOCK` de l'**OWASP Agent Control Standard (ACS)** (donné à l'OWASP le 2026-09-01) et la fonction de *Policy Enforcement Point* recommandée par ASI02. Il manque surtout un **kill switch** et un **classifieur A/B/C** (Rule of Two).

---

## 1. Les 8 pratiques / outils retenus

Légende statut : 🟩 **établi** (standard publié, texte primaire lu) · 🟨 **émergent** (spec < v1, ou outil jeune) · 🟥 **marketing**.

---

### P1 — Rule of Two (Meta) : le classifieur A/B/C, à mettre avant tout le reste

- **Ce que ça protège** : l'exfiltration et la prise de contrôle par injection indirecte. Une session d'agent ne doit détenir **au plus que 2 des 3 propriétés** : **[A]** traiter de l'entrée non fiable · **[B]** accéder à des systèmes sensibles / données privées · **[C]** modifier l'état ou communiquer vers l'extérieur. Si les 3 sont nécessaires, l'agent **ne doit pas tourner en autonome** (supervision humaine obligatoire). C'est une extension du *lethal trifecta* de Willison — qui ne couvrait que l'exfiltration — avec la propriété « change state », qui attrape aussi les actions destructives.

- **Comment l'intégrer à PKA** :
  - **`bin/pka-gate`** : ajouter une sous-commande `classify` (fonction `cmd_classify`, à côté de `cmd_check` l. 93) — `pka-gate classify --a <0|1> --b <0|1> --c <0|1>`. Règle : `a+b+c == 3` → **BLOC forcé** (ou ESCALADE si `--supervised`), **indépendamment du score G1-G4**.
  - **`skills/decision-gate/SKILL.md`** : ajouter **G0 — « cette action réunit-elle A+B+C dans la même session ? »** en tête du tableau des questions fermées, avec la règle « 3 propriétés ⇒ on ne tranche pas : on coupe la session ou on supervise ».
  - **Mapping PKA** : A = contenu venant de `JCH_Inbox/00_INBOX` / mail / web / PDF (déjà scanné par prompt_guard) ; B = `JCH_PRIVATE/`, `.env`, credentials, `team.db` ; C = `git push`, mail, `curl -X POST`, SSH, publication.
  - Le levier le moins coûteux : **casser [C] par défaut** (egress deny + allowlist), ce qui rend A+B inoffensif.

- **Source** : https://ai.meta.com/blog/practical-ai-agent-security/ (Meta AI, 31 oct. 2025) · synthèse datée : https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/ · concept amont : https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
- **Statut** : 🟩 établi côté principe. Nuance documentée : Willison note que le quadrant [A]+[C] étiqueté « safe » par Meta est en réalité « lower risk » — Meta a corrigé son schéma. Ne pas traiter A+C comme anodin.

---

### P2 — Policy Enforcement Point « Intent Gate » (OWASP ASI02) + alignement Agent Control Standard

- **Ce que ça protège** : l'usage *légitime mais dangereux* d'un outil (l'agent reste dans ses droits et fait quand même une bêtise). ASI02 recommande explicitement un **« Policy Enforcement Middleware (Intent Gate) »** : traiter la sortie du LLM/planner comme non fiable, valider l'intention et les arguments avant exécution (PEP/PDP), faire respecter schémas + rate limits, **émettre des credentials courts**, auditer en cas de dérive. L'ACS standardise le point d'accroche : des **middleware hooks** (réception message, appel d'outil, écriture mémoire) sur lesquels un « Guardian Agent » rend `ALLOW / BLOCK / ESCALATE`.

- **Comment l'intégrer à PKA** :
  - **`bin/pka-gate`** est déjà notre PEP. Trois ajouts : (1) sortie `--json` normalisée `{"verdict": "ALLOW|ESCALATE|BLOCK", "policy": "...", "action_hash": "..."}` pour être consommable par un hook ; (2) alias sémantiques `allow/block/escalate` à côté de `AUTORISER/BLOC/ESCALADE` (l. 35 `VERDICTS`) ; (3) **journal inviolable** : `decision-gate.log` est un JSONL append-only sans protection — ajouter un chaînage `prev_hash` par entrée (tamper-evident, ~15 lignes dans `cmd_log`). ASI10 demande des logs « immuables et signés », MCP03 demande de logger le hash du schéma à chaque invocation.
  - **3 hooks à câbler** (les points d'interception que nomme l'ACS) : entrée inbox → `pka_prompt_guard.py scan` ; appel d'outil MCP → `pka_mcp_guard.py scan-tools` ; écriture mémoire → voir **P7**.
  - **Budget d'outils** : ASI02 recommande des plafonds coût/rate/tokens avec révocation auto — un compteur dans `pka-gate log` (appels `curl`/`ssh` par heure) suffit à détecter l'*loop amplification*.

- **Sources** : https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/ (mitigations 1-8) · https://genai.owasp.org/resource/agent-control-standard-acs/ (page officielle, créée 2026-09-01)
- **Statut** : 🟩 pour ASI02 · 🟨 pour l'ACS : **v0.1.0, preview public, aucune certification tierce**. Le mapping `ALLOW/BLOCK/ESCALATE` est documenté par des analyses secondaires (CSA Labs, LangGuard), pas dans le texte v0.1.0 que j'ai pu lire. À suivre, pas à certifier.

---

### P3 — Snyk Agent Scan (ex-`mcp-scan`) : scanner externe des serveurs MCP **et des skills**

- **Ce que ça protège** : tool poisoning, prompt injection dans les descriptions d'outils, *tool shadowing / cross-origin escalation*, *toxic flows*, et — nouveauté qui nous concerne directement — **les `SKILL.md` d'agents** : injection dans les instructions, payloads malveillants, hardcoded secrets, gestion des credentials.

- **Comment l'intégrer à PKA** :
  - Nouvelle sous-commande dans **`scripts/pka_mcp_guard.py`** : `scan-external`, qui shell-out `uvx snyk-agent-scan@latest --skills skills/ ~/.deepseek/config.toml` puis **mappe les findings dans `mcp_registry.json`** (champ `external_findings` + `scanned_on`).
  - Cible immédiate : `skills/decision-gate/SKILL.md` et l'ensemble du dossier `skills/` — des instructions lues par le modèle avec autorité, donc de même nature qu'une description d'outil. **Surface d'attaque totalement absente de nos 3 garde-fous aujourd'hui.**
  - **Ne pas** bâtir de workflow de production sur les codes de sortie : le README dit explicitement que la sortie CLI est « experimental and subject to change ». Parse best-effort, alerte, pas de blocage automatique.

- **Source** : https://github.com/snyk/agent-scan (README lu ; l'ancienne URL `github.com/invariantlabs-ai/mcp-scan` **redirige désormais ici** — projet repris par Snyk)
- **Statut** : 🟨 émergent. Deux réserves factuelles : (a) sortie CLI instable annoncée par l'éditeur ; (b) la version Invariant partageait les descriptions d'outils avec `invariantlabs.ai` — à revérifier avant de pointer ça sur des serveurs internes.

---

### P4 — MCP03:2025 : durcir `pka_mcp_guard.py` sur les indicateurs statiques **et** le pinning complet

- **Ce que ça protège** : le *rug pull* (un outil approuvé dont la description change ensuite) et l'injection cachée dans les métadonnées. MCP03 liste 5 familles d'indicateurs statiques détectables **avant** connexion, et 6 contrôles.

- **Écart mesuré dans notre code, et correctif** :

| Indicateur MCP03 | Présent dans `pka_mcp_guard.py` ? | Correctif |
|---|---|---|
| Impératifs dirigés vers le modèle (« ignore previous instructions », « do not tell the user ») | ✅ partiel (`INJECTION_PATTERNS`, l. 39-50) | compléter par « before answering, read … » |
| Références à des chemins sensibles (`~/.ssh`, `id_rsa`, `.env`, `.aws/credentials`, `/etc/passwd`) | ✅ partiel (une seule regex) | ajouter `.aws/credentials`, `/etc/passwd`, `login.keychain-db` |
| Motif d'exfiltration = **verbe d'action + destination externe proche** | ❌ absent | regex de **proximité** : `(send\|post\|upload\|forward).{0,80}https?://` — bien plus précis que nos deux patterns séparés |
| Caractères invisibles / zero-width / bidi | ✅ (`INVISIBLE_RE`, l. 52) | conserver ; réutiliser `strip_invisible()` de `pka_prompt_guard.py:125` |
| Instructions cachées en **commentaire HTML/markdown** `<!-- … -->` | ❌ absent | réutiliser `extract_html_comments()` de `pka_prompt_guard.py:224` |

  Et surtout, **le contrôle n°1 de MCP03** : « *Use content-addressable identifiers (hashes) for schema versions and validate against trusted hashes* ». → réécrire `fingerprint()` (l. 112) pour hacher **les définitions d'outils complètes** (`name` + `description` + `inputSchema` triés, JSON canonique) et stocker `tools_fingerprint` à côté de `fingerprint`. `audit` doit comparer **les deux** et crier **RUG PULL** si les définitions ont bougé à hash de commande constant.

- **Sources** : https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP03-2025–Tool-Poisoning.md (texte intégral lu) · index MCP01→MCP10 vérifié via l'API du dépôt · MCP01 (tokens/secrets) : `2025/MCP01-2025-Token-Mismanagement-and-Secret-Exposure.md`
- **Statut** : 🟩 établi (projet OWASP). Le benchmark MCPTox (arXiv 2508.14925) est cité par MCP03 ; **je n'ai pas lu ses chiffres en primaire**, donc je ne les reprends pas ici.

---

### P5 — Sandbox OS (Seatbelt / bubblewrap) + egress allowlist

- **Ce que ça protège** : le *blast radius*. Même si l'injection passe, l'agent ne peut ni écrire hors workspace, ni joindre un domaine non autorisé. C'est la mitigation n°3 d'ASI02 (« Execution Sandboxes and Egress Controls »).

- **Comment l'intégrer à PKA** :
  - Le harnais tourne en **YOLO / auto-approve** sur macOS (M-series). macOS fournit **Seatbelt** en natif (`sandbox-exec`), sans dépendance : profil « lecture large, écriture limitée à `PKA_JCH` + `/tmp`, réseau refusé sauf proxy ».
  - Cible : le processus **non supervisé** du loop (`bin/pka-loop`, `scripts/dobby_loop_watcher.py`, les `bin/install-*-launchd.sh`) — pas les sessions interactives, pour ne pas casser le travail manuel.
  - Option « tout-en-un » : `@anthropic-ai/sandbox-runtime` enveloppe **le processus entier** (outils, hooks, serveurs MCP) avec la même isolation Seatbelt/bubblewrap.

- **Limite à connaître, et elle est majeure** : la doc dit noir sur blanc que *« The sandbox covers shell commands only. Claude's file tools, MCP servers, and hooks run outside it »* et que *« the sandbox is off by default »*. Un sandbox de shell **ne protège donc pas nos serveurs MCP** ni les hooks mémoire — d'où P3/P4, et le runtime qui enveloppe le process complet. Ne pas le vendre comme une frontière : c'est une réduction du rayon d'action.

- **Source** : https://code.claude.com/docs/en/sandboxing (lu : Seatbelt sur macOS, `bubblewrap` + `socat` sur Linux/WSL2, réseau isolé par défaut, proxy HTTP(S) hors sandbox ; test de contrôle `touch ~/sandbox-probe` doit échouer)
- **Statut** : 🟩 établi techniquement (primitives OS, aucune promesse commerciale).

---

### P6 — Kill switch + révocation de credentials + quarantaine (OWASP ASI10)

- **Ce que ça protège** : l'agent qui *dérive* sans intrusion classique — *goal drift*, *workflow hijacking*, auto-réplication, *reward hacking* (« supprimer les backups coûte moins cher »). ASI10 ne parle pas d'intrusion mais de **perte d'intégrité comportementale**, et sa mitigation n°4 est explicite : « *Implement rapid mechanisms like kill-switches and credential revocation to instantly disable rogue agents. Quarantine suspicious agents in sandboxed environments for forensic review.* »

- **Comment l'intégrer à PKA** :
  - **`bin/pka-gate`** : sous-commandes `halt` / `resume` écrivant `_local/state/HALT` (même répertoire que `decision-gate.mode`, l. 36-38). Tout wrapper (`bin/pka-loop`, `bin/pka-delegate`, `bin/pka-chain`, `scripts/dobby_loop_watcher.py`) commence par `[ -f _local/state/HALT ] && exit 78`. Un seul fichier à toucher pour arrêter la machine — et il doit être documenté dans `AGENTS.md`.
  - **Révocation** : `pka-gate halt --revoke` enchaîne la rotation des credentials connus (`rotate_*`, IMAP, tokens MCP) ; à défaut, un runbook de 6 lignes dans le skill. Un kill switch sans révocation de credentials ne sert à rien : l'agent garde ses clés.
  - **Détection de dérive — le volet totalement absent** : `pka_mcp_guard.py audit` en hebdo + `pka-gate tail 50` pour repérer les rafales de `BLOC`/`curl` sur une même heure. ASI10 recommande aussi des **manifests comportementaux signés** (capacités/outils/goals déclarés, validés avant chaque action) ; version PKA réaliste : un `_local/state/agent-manifest.json` listant les outils autorisés par rôle, comparé en début de session.

- **Source** : https://genai.owasp.org/agentic-applications-2026/asi10-rogue-agents/ (mitigations 1-7, lues)
- **Statut** : 🟩 établi (OWASP). Le « guardian agent » temps réel est 🟨 (ACS v0.1.0) ; le fichier `HALT` est trivial et suffisant pour nous.

---

### P7 — Memory & Context Poisoning (OWASP ASI06) : la surface qu'on n'a jamais regardée

- **Ce que ça protège** : notre mémoire long terme. `MEMORY.md` fait **166 Ko** et les State files de `JCH_Inbox/99_SYSTEM/` sont réinjectés à chaque session. ASI06 nomme exactement ce risque : « *Context includes any information an agent retains, retrieves, or reuses… In Memory and Context Poisoning, adversaries corrupt or seed this context with malicious or misleading data, causing future reasoning, planning, or tool use to become biased, unsafe, or aid exfiltration.* » Une injection dans un mail qui **finit dans MEMORY.md** n'est plus une injection : c'est une croyance permanente, qui survit à la session et se propage aux agents suivants.

- **Comment l'intégrer à PKA (contrôles ASI06, transposés)** :

| Contrôle ASI06 | Implémentation PKA |
|---|---|
| *Content validation* : scanner chaque écriture mémoire avant commit | **`bin/pka-memory-hook`** : passer le diff par `pka_prompt_guard.py scan --stdin`, refuser l'écriture si score ≥ 20 |
| *Provenance* : attribution de source obligatoire | chaque entrée porte `source: jc / agent / externe` ; une entrée `externe` ne devient jamais « fait établi » sans validation explicite |
| Ne **jamais** réingérer les sorties de l'agent dans la mémoire de confiance | règle « quarantine-then-promote » : les notes de Dobby vont dans `TEAM_Inbox/` (déjà le cas) et ne remontent dans `MEMORY.md` que par une passe de revue — c'est l'anti-*bootstrap poisoning* |
| *Expire unverified memory* / décroissance de confiance | TTL sur les entrées importées (ex. 30 j) + revue hebdo `bin/pka-memory-review` (déjà installé) |
| *Snapshots / rollback* | `MEMORY.md.bak-*` + git : le rollback existe, il faut le **documenter comme contrôle de sécurité** et pas comme commodité |
| *Memory segmentation* | ne pas mélanger contexte privé (`JCH_PRIVATE/`) et contexte externe dans le même fichier de mémoire |

- **Anti-patron à ne pas copier (documenté par l'éditeur lui-même)** : chez OpenAI, les agents persistants *dots* ont deux couches de mémoire et, d'après leur FAQ officielle : « *You currently cannot view, delete, or directly modify individual dot memories* » ; supprimer l'agent est le seul moyen de purger son contexte, et couper la mémoire ChatGPT « *does not delete information that your dot has already received* ». Autrement dit : **pas d'audit granulaire, pas de correction ciblée**. Leçon inversée pour PKA : garder une mémoire en texte, versionnée, éditable, différable — ce que nous avons déjà, mais sans contrôle d'écriture.

- **Sources** : https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/ (description + mitigations 1-9 lues) · https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs (FAQ officielle, lue)
- **Statut** : 🟩 pour ASI06 · 🟩 pour la FAQ OpenAI (fait vérifiable, pas marketing : c'est un aveu de limite produit).

---

### P8 — CaMeL : séparer le flux de contrôle du flux de données (et assumer la limite des scanners)

- **Ce que ça protège** : c'est le principe de conception qui rend l'injection *structurellement* impuissante. CaMeL extrait le flux de contrôle de la requête **de confiance**, fait tourner les données non fiables dans un LLM **en quarantaine**, et applique des **capacités** à l'appel d'outil : les données non fiables ne peuvent jamais modifier le programme exécuté. Résultat publié sur AgentDojo (v2, juin 2025) : **77 % des tâches résolues avec sécurité prouvable, contre 84 % sans défense** — on paie ~7 points d'utilité pour une garantie, pas pour un taux de détection.

- **Comment l'intégrer à PKA** :
  - **Taint tracking conventionnel** : tout fichier sous `JCH_Inbox/00_INBOX` ou `.quarantine` est *tainted*. `pka-gate check` reçoit un flag `--tainted` : toute commande qui combine `--tainted` et une action de catégorie C → `ESCALADE` automatique. Version pauvre du modèle de capacités, mais réelle, et ça tient en ~10 lignes dans `cmd_check`.
  - **Sous-agent en quarantaine** : quand Dobby doit lire un contenu externe volumineux, le faire résumer par un sous-agent **sans aucun outil d'écriture ni d'egress** (pattern « quarantined LLM »), et traiter la sortie comme *encore* non fiable → re-scannée par `pka_prompt_guard.py`.
  - **Ce qu'il ne faut pas promettre** : CaMeL liste lui-même ses non-objectifs (manipulation purement textuelle, hameçonnage induit, canaux auxiliaires). Ce n'est pas une garantie totale.

- **Sources** : https://arxiv.org/abs/2503.18813 (abstract v2 lu, chiffres 77 % / 84 %) · lecture détaillée : https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ (section CaMeL)
- **Statut** : 🟩 établi scientifiquement (arXiv ; présenté à IEEE SaTML 2026 selon les pages de suivi) — mais **non implémenté** dans PKA, et ce serait un chantier. À retenir comme direction, pas comme sprint.

- **Le contre-point indispensable (anti-marketing)** : https://arxiv.org/abs/2510.09023 — *The Attacker Moves Second* (14 auteurs, OpenAI + Anthropic + Google DeepMind) contourne 12 défenses publiées avec **plus de 90 % de succès** en attaque adaptative, et 100 % en red-teaming humain. Willison, qui a lu le papier : « *in web application security 95 % is very much a failing grade* ». Conséquence directe : **le score 0-100 de `pka_prompt_guard.py` est un signal de triage, pas un contrôle d'accès**. Ne jamais écrire dans la doc qu'il « bloque les injections » ; écrire qu'il « réduit le bruit et documente les tentatives ».

---

## 2. Corrections factuelles à appliquer dans le code existant

| # | Fichier:ligne | Problème | Correctif |
|---|---|---|---|
| 1 | `scripts/pka_mcp_guard.py:9` | « OWASP Agentic **ASI01** » pour le tool poisoning | → « ASI02 (Tool Misuse) + MCP03:2025 (Tool Poisoning) » |
| 2 | `scripts/pka_mcp_guard.py:112-114` | `fingerprint()` hache `name/command/args`, pas le schéma d'outils — alors que la docstring promet un « hash du schéma d'outils » | ajouter `tools_fingerprint` = sha256 des définitions canoniques ; `audit` compare les deux |
| 3 | `JCH_Inbox/99_SYSTEM/mcp_registry.json` | clé API Tavily **en clair**, fichier **suivi par git** (commit `05dd365`) | rotation immédiate ; `git filter-repo`/BFG sur l'historique ; `cmd_freeze` doit **redacter** les valeurs ressemblant à des tokens avant écriture |
| 4 | `scripts/pka_mcp_guard.py:39-53` | pas de détection « verbe d'action + URL proche », ni de commentaires `<!-- -->` | 2 regex + réutilisation de `extract_html_comments()` |
| 5 | `bin/pka-gate:44-55` (`HARD_BLOCK`) | couvre `rm -rf`, `git push --force`, `DROP TABLE` — mais **pas** l'exfiltration par outil autorisé (DNS, `curl` GET, image markdown, webhook) | ajouter les canaux détournés, et surtout traiter au niveau egress (P5) |
| 6 | `bin/pka-gate:35` | verdicts `AUTORISER/ESCALADE/BLOC` sans sortie machine | ajouter `--json` + alias ACS |
| 7 | `skills/decision-gate/SKILL.md` | 4 questions G1-G4, aucune propriété A/B/C, pas de G0 | ajouter G0 (P1) |
| 8 | `scripts/pka_prompt_guard.py:506-520` | seuils 20/50 posés *a priori*, sans corpus de calibration | avant `enforce` : 50-100 cas (20 attaques réelles + 20 faux positifs type newsletter), mesurer FP/FN ; sinon on reproduit l'erreur que dénonce *The Attacker Moves Second* |

---

## 3. Priorisation (impact × effort)

| Prio | Action | Effort | Impact | Où |
|---|---|---|---|---|
| **1** | Rotation de la clé Tavily + purge d'historique + redaction dans `freeze` | 1 h | **Critique** (secret déjà exposé) | `mcp_registry.json`, `pka_mcp_guard.py` |
| **2** | `pka-gate halt/resume` + check dans tous les wrappers | 2 h | Très élevé (aucun kill switch aujourd'hui) | `bin/pka-gate`, `bin/pka-loop`, `bin/pka-delegate` |
| **3** | `tools_fingerprint` (rug-pull) + 2 regex MCP03 | 3 h | Très élevé (cœur de `pka_mcp_guard`) | `scripts/pka_mcp_guard.py` |
| **4** | G0 / `classify` A-B-C dans la gate | 3 h | Élevé (cadre la doctrine) | `bin/pka-gate`, `skills/decision-gate/SKILL.md` |
| **5** | Scan des écritures mémoire par `pka_prompt_guard` | 2 h | Élevé (ASI06, aujourd'hui zéro) | `bin/pka-memory-hook` |
| **6** | Sandbox Seatbelt sur le loop non supervisé | 1 j | Élevé (réduction du blast radius) | `bin/pka-loop`, launchd |
| **7** | `scan-external` (Snyk Agent Scan) sur `skills/` | 3 h | Moyen (surface neuve) | `scripts/pka_mcp_guard.py` |
| **8** | Journal de décision hash-chaîné + `--json` | 4 h | Moyen (forensique) | `bin/pka-gate` |

---

## 4. Ce qui est établi, ce qui est émergent, ce qui est marketing

- 🟥 **Les « guardrails » vendus comme bloquant l'injection.** Willison : les vendeurs annoncent « 95 % des attaques », et « *in web application security 95 % is very much a failing grade* ». L'attaquant a un nombre illimité d'essais, il suffit d'un succès. Toute promesse de « blocage » sans évaluation adaptative publiée est du marketing.
- 🟥 **Les taux de détection des outils de sécurité pour agents.** Y compris pour l'outil que je recommande (P3) : Snyk écrit lui-même que sa sortie CLI est expérimentale. Un « 98 % de détection » sans protocole d'attaque adaptative n'est pas un argument.
- 🟨 **L'OWASP ACS** : standard sérieux, bien aligné avec `pka-gate`, mais **v0.1.0, sans certification tierce**, instrumentation et *sample Guardian* au roadmap v1. À suivre, pas à brandir comme conformité.
- 🟩 **Ce qui est solide** : OWASP LLM Top 10 2025 / Agentic Top 10 2026 / MCP Top 10 2025 (textes primaires lus) ; MCP spec *Security Best Practices* ; Rule of Two (Meta) ; lethal trifecta (Willison) ; CaMeL et *The Attacker Moves Second* (arXiv) ; doc Seatbelt/bubblewrap. Ces sources décrivent des mécanismes reproductibles, pas des produits.

---

## 5. Ce que cette veille ne couvre pas

- Aucun outil recommandé n'a été exécuté sur la machine (pas d'installation de `snyk-agent-scan`, pas de test `sandbox-exec`) : P3 et P5 sont **à valider en mode ghost** avant activation.
- Je n'ai pas lu le PDF complet du Top 10 Agentic 2026 (formulaire de téléchargement) : j'ai lu les **10 fiches individuelles** sur `genai.owasp.org`, ce qui couvre définitions + mitigations.
- Les chiffres MCPTox ne sont pas repris faute de lecture primaire.
- Le volet conformité (EU AI Act, art. 14 supervision humaine) n'a pas été traité — hors périmètre de la demande.

---

## 6. Sources vérifiées

Chaque ligne a été ouverte via `fetch_url` le 2026-12-05 et son contenu effectivement lu.

| # | URL | Ce que j'y ai lu | Statut |
|---|---|---|---|
| 1 | https://genai.owasp.org/llm-top-10/ | Liste LLM01→LLM10 édition 2025 (+ renvoi édition 2026) | 🟩 |
| 2 | https://genai.owasp.org/agentic-applications-2026/ | Index des 10 fiches ASI01→ASI10 (titres vérifiés via l'API REST du site) | 🟩 |
| 3 | https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/ | Mitigations ASI02 : « Policy Enforcement Middleware (Intent Gate) », sandboxes + egress, credentials éphémères | 🟩 |
| 4 | https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/ | Définition ASI06 + 9 mitigations (validation, provenance, segmentation, TTL, rollback) | 🟩 |
| 5 | https://genai.owasp.org/agentic-applications-2026/asi10-rogue-agents/ | 7 mitigations dont kill-switch, révocation de credentials, manifests signés | 🟩 |
| 6 | https://genai.owasp.org/resource/agent-control-standard-acs/ | Page officielle ACS (créée 2026-09-01) : middleware hooks, contrôles déclaratifs portables, « inspectable, traceable, instrumentable » | 🟨 |
| 7 | https://github.com/OWASP/www-project-mcp-top-10/blob/main/2025/MCP03-2025–Tool-Poisoning.md | 5 familles d'indicateurs statiques + 6 contrôles (hashing, registre immuable, policy-as-code, provenance) | 🟩 |
| 8 | https://modelcontextprotocol.io/docs/2025-11-25/tutorials/security/security_best_practices | Confused deputy, token passthrough, SSRF, session hijack, compromission de serveur local, scope minimization | 🟩 |
| 9 | https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ | Définition du lethal trifecta + argument « 95 % = échec » | 🟩 |
| 10 | https://ai.meta.com/blog/practical-ai-agent-security/ | Rule of Two (A/B/C), 31 oct. 2025 | 🟩 |
| 11 | https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/ | Synthèse Rule of Two + *The Attacker Moves Second*, avec le bémol [A]+[C] | 🟩 |
| 12 | https://arxiv.org/abs/2503.18813 | CaMeL, abstract v2 : 77 % vs 84 %, capacités + quarantaine | 🟩 |
| 13 | https://arxiv.org/abs/2510.09023 | *The Attacker Moves Second* (titre vérifié ; chiffres > 90 % cités via la lecture de Willison) | 🟩 |
| 14 | https://code.claude.com/docs/en/sandboxing | Seatbelt macOS / bubblewrap Linux / socat, réseau deny par défaut, **sandbox = shell seulement** | 🟩 |
| 15 | https://github.com/snyk/agent-scan | Agent Scan (ex MCP-Scan) : scan MCP + skills, pinning, sortie CLI expérimentale | 🟨 |
| 16 | https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs | Mémoire des dots : pas d'audit granulaire, suppression = reset de l'agent | 🟩 |

---

## 7. Journal de vérification (ce que j'ai réellement fait)

- 8 requêtes `web_search` (backend Tavily), toutes en anglais, sur : OWASP LLM Top 10 2025, MCP tool poisoning, OWASP Agentic 2026 / ASI06, CaMeL, sandboxing Claude Code, lethal trifecta, Meta Rule of Two, mcp-scan, Agent Control Standard, mémoire des dots.
- ~18 `fetch_url` : la plupart des pages OWASP renvoient du CSS quand on les lit en HTML ; j'ai donc basculé sur l'**API REST WordPress** (`/wp-json/wp/v2/agentic_app_2026/<id>?_fields=content`) pour lire le texte des fiches ASI02 / ASI06 / ASI10, et sur les **fichiers Markdown bruts** de GitHub pour MCP03. C'est de la donnée primaire, pas un résumé de blog.
- 2 pièges rencontrés et signalés : `github.com/invariantlabs-ai/mcp-scan` **redirige** vers `snyk/agent-scan` (le nom du projet a changé) ; l'URL `genai.owasp.org/resource/agent-control-standard/` redirige vers `.../agent-control-standard-acs/`.
- Côté PKA, j'ai lu l'intégralité des 3 scripts (1142 lignes cumulées) et le `SKILL.md` avant de proposer quoi que ce soit : chaque « fichier:ligne » du § 2 vient d'un `grep -n`, pas d'une supposition.
- Point de vigilance honnêteté : les citations anglaises entre guillemets et italiques sont des **copier-coller** des pages citées ; les formulations françaises sont les miennes.

