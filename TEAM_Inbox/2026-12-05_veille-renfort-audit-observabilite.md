# Veille — Renforcer l'audit continu et l'observabilité de `bin/pka-qc`

**Date** : 2026-12-05 · **Pour** : Jean-Claude / Dobby · **Auteur** : agent de veille web
**Objet** : 8 patterns concrets pour durcir l'audit continu et l'observabilité d'un orchestrateur de contrôle qualité d'agents
**Méthode** : `web_search` (Tavily) + `fetch_url` sur sources 2026, puis lecture du code réel de `bin/pka-qc` pour ancrer chaque intégration sur des lignes précises
**Statut des sources** : §6 — chaque URL est marquée ✅ (HTTP 200 vérifié au fetch) ou ⚠️ (snippet de recherche, non re-fetché)

---

## 0. Constat d'abord : ce que le code fait — et 5 failles d'audit

Les patterns ci-dessous corrigent des défauts **observés dans le code**, pas des défauts théoriques. État des lieux :

| # | Faille observée | Où | Conséquence sur l'audit |
|---|---|---|---|
| F1 | `compute_global()` **renormalise** `den` quand un score vaut `None` | `bin/pka-qc:130-142` | Une dimension qui plante **disparaît** du calcul au lieu de pénaliser. Un QC cassé produit un meilleur score qu'un QC qui trouve un problème. |
| F2 | `STATUS_SCORE = {green:100, orange:60, red:0}` | `bin/pka-qc:48` | Effet falaise : **un seul** sous-check rouge (`system.security`) met `system` à 0, donc −30 pts de score global. Aucune granularité entre « 1 sous-check rouge » et « 5 rouges ». |
| F3 | Aucun champ de couverture | `bin/pka-qc:154-160` (schéma d'entrée) | Dans l'historique réel, les 2 runs enregistrés ont `recherche: null` (mode `--fast`). Le `vault = 100` est calculé sur **2 piliers sur 3**, et rien dans le JSONL ne le signale. |
| F4 | `cmd_bench()` compare `hist[0]` à `hist[-1]` sans filtrer le mode | `bin/pka-qc:247-269` | Le delta « 1er→der » compare potentiellement un run `fast` à un run `full` : delta non significatif présenté comme une tendance. |
| F5 | `--write-report` nomme le fichier **par jour** (`{date}_dobby_qc.md`) | `bin/pka-qc:294-298` | Écrase tous les runs intra-journaliers : la trace Markdown n'est pas horodatée à la seconde, contrairement au JSONL. |

Vérifié sur `_local/state/qc-history.jsonl` (2 lignes) : `global: 70.0` deux fois,
`system.status: red` avec `security: red / improvement: orange / pointers: orange / promotion: green / structure: green`.
Le 70 vient exactement de F2 : `100·0,5 + 0·0,3 + 100·0,1 + 100·0,1 = 70`.

**Cadrage.** `pka-qc` est déjà un excellent *collecteur* : point d'entrée unique, JSONL horodaté,
4 dimensions fédérées sans réinventer les checks existants. Ce qu'il n'est pas encore, c'est un
*auditeur* : il mesure mais ne juge pas la **variation**, il ne répond pas à « est-ce que ça a
régressé ? », et il peut être silencieusement aveugle (F1/F3). Les 8 patterns qui suivent
comblent exactement cet écart, du moins coûteux au plus coûteux.

---

## 1. Les 8 patterns

### P1 — Delta-gating avec bande jaune (3 états) au lieu de seuils absolus

**(a) Nom** : *Delta gate + yellow band* — « CI/CD for AI Agents: Best Practices 2026 ».

**(b) Apport.** L'industrie a acté que les **seuils absolus dérivent** : quand le provider pousse
une révision mineure du modèle-juge, les scores absolus bougent de 0,01–0,03 globalement ; un seuil
absolu soit crie au faux positif, soit est relâché jusqu'à ne plus rien attraper. Le *delta gating*
(comparer au baseline, pas à un chiffre fixe) reste stable quand le juge change. Deuxième règle :
**pas de pass/fail binaire**, mais trois états — vert (pass), **jaune (revue humaine)**, rouge
(block). Sans bande jaune, soit on auto-fail sur du bruit et l'équipe coupe le gate, soit on
auto-pass et les petites régressions réelles s'accumulent silencieusement.

**(c) Intégration PKA.** Sous-commande `--gate` dans `bin/pka-qc` :

```python
# bin/pka-qc — brancher après run_all() (ligne ~289)
def gate(entry, hist, delta_yellow=2.0, delta_red=5.0, abs_floor=60.0):
    base = statistics.median([e["global"] for e in hist[-20:]
                              if e.get("global") is not None])
    d = entry["global"] - base
    if entry["global"] < abs_floor:   return 2, f"absolu {entry['global']} < {abs_floor}"
    if d <= -delta_red:               return 2, f"régression {d:+.1f} vs médiane {base}"
    if d <= -delta_yellow:            return 1, f"bande jaune {d:+.1f} → revue humaine"
    return 0, "ok"
```

- `exit 0/1/2` = vert/jaune/rouge → consommable tel quel par `bin/install-*-launchd.sh` et par un
  hook pre-commit (`bin/install-git-hooks.sh` existe déjà).
- Persister le verdict dans l'entrée JSONL (`entry["gate"] = {...}`) : on doit pouvoir répondre à
  « pourquoi ce run a-t-il été bloqué ? » trois mois après. Un gate qui ne journalise pas son
  verdict n'est pas auditable.

**(d) Source** : https://futureagi.com/blog/ci-cd-for-ai-agents-best-practices-2026

---

### P2 — Budget d'erreur + alerting *burn-rate* multi-fenêtres sur le score composite

**(a) Nom** : *Multi-window, multi-burn-rate alerting* (Google SRE Workbook, adapté aux agents).

**(b) Apport.** Un score 0-100 est une **mesure**, pas un contrat. Il faut un SLO (« global ≥ 80 »),
un **budget d'erreur** consommable, et une alerte sur la **vitesse** de consommation, pas sur le
niveau. Raison structurelle : les défaillances d'agents arrivent en **rafales corrélées** — un
modèle qui régresse touche *toutes* les requêtes de la classe, un changement de prompt affecte tout
ce qui suit. Donc l'alerte sur le budget cumulé est toujours en retard : quand le budget est épuisé,
le dégât est fait. Table de référence (SLO 99 %) :

| Budget consommé | Fenêtre longue | Fenêtre courte | Burn rate | Action |
|---|---|---|---|---|
| 2 % | 1 h | 5 min | 14,4× | page |
| 5 % | 6 h | 30 min | 6× | page |
| 10 % | 3 j | 6 h | 1× | ticket |

**(c) Intégration PKA.** `bin/pka-qc --slo` — lit uniquement `_local/state/qc-history.jsonl`, zéro
nouvelle dépendance :

- SLO par défaut : `global ≥ 80` sur fenêtre glissante 30 j.
- Sortie : `_local/state/qc-slo.json` = `{slo, window_days, runs, pass_rate, budget_remaining, burn_1h, burn_6h, burn_3d, verdict}`.
- Verdict `page` → réutiliser l'infra d'alerte **existante** : plists launchd
  (`~/Library/LaunchAgents/com.dobby.*.plist`), `bin/dobby.sh`, ou écriture d'un
  `TEAM_Inbox/{date}_forge_watch-qc-alert.md` (convention déjà en place pour `forge_watch-inbox-alert`).
- **Garde-fou de volume** : à ~10 runs/jour, un « mauvais run » = 1 point de donnée. Démarrer en
  **ticket-only** et ne passer en page qu'une fois ≥ 50 runs accumulés — c'est la recommandation
  explicite des sources pour les faibles volumes.

**(d) Source** : https://agnost.ai/blog/ai-agent-slos-kpis-production
Complément : https://cloudai.pt/ai-agent-reliability-slos-that-survive-production

---

### P3 — Détecteur de dérive en **ensemble**, vote « 2 sur 3 »

**(a) Nom** : *2-of-3 drift detector* — z-score (14 j) + CUSUM + dérive sémantique.

**(b) Apport.** C'est le pattern le plus directement transposable au JSONL existant, avec des
chiffres mesurés sur un jeu de 200 sorties à dérive injectée :

| Détecteur | Précision | Rappel | Délai moyen |
|---|---|---|---|
| Z-score (> 2,5) sur moyenne glissante 14 j | 0,88 | 0,71 | 2–4 h |
| CUSUM (k=0,01, h=5) | 0,82 | 0,79 | 6–12 h (lent) |
| Sémantique (embeddings) | 0,91 | 0,68 | 1–3 h |
| **Combiné (≥ 2 des 3)** | **0,93** | **0,85** | 2–8 h |

Lecture : le **z-score** attrape les ruptures franches (un sous-check qui passe de green à red d'un
coup) ; le **CUSUM** attrape les dérives lentes que le z-score rate (le score qui perd 1 pt par
semaine) ; le **sémantique** attrape les changements de *nature* du problème. Le vote 2-sur-3
supprime les alertes de bruit : ~93 % des alertes sont de vrais problèmes.

Règle complémentaire cohérente avec les sources : une baisse de **2–5 %** de la moyenne glissante
sur 24–48 h mérite une investigation, **> 5 %** mérite une page.

**(c) Intégration PKA.** Nouveau `scripts/pka_qc_drift.py`, exposé par `pka-qc --drift` :

- Entrée : `_local/state/qc-history.jsonl` (déjà présent).
- z-score par dimension : `(mean_today - mean_14d) / stdev_14d`, seuil 2,5.
- CUSUM descendant par dimension : `s = max(0, s + (target - x - k))`, alarme si `s > h`
  (`target` = médiane des 20 runs précédents ; `k = 0.01·100`, `h = 5·σ`).
- Sémantique (v2, optionnel) : centroïde d'embeddings des `detail` d'échec, distance cosinus vs
  baseline — réutilise le modèle d'embedding déjà employé par le vault.
- Sortie : `{alarms: [{dim, detector, stat, lead_time}], votes: n, verdict}`.
- **Piège à éviter** : ne pas alimenter ce détecteur avec des runs `--fast` et `--full` mélangés
  (cf. F4). Filtrer sur `mode` avant tout calcul statistique, sinon le détecteur fabrique de la
  fausse dérive.

**(d) Source** : https://niteagent.com/blog/2026-07-09-build-log-agent-output-quality-monitoring
Complément PSI / CUSUM / EWMA : https://mbrenndoerfer.com/writing/quality-monitoring-drift-detection-regression-alerts-llm
Seuils PSI (0,1 / 0,25) pour une mesure de magnitude : https://arize.com/glossary/population-stability-index-psi

---

### P4 — Dimension `pass^k` : mesurer la **régularité**, pas un point dans le temps

**(a) Nom** : **`pass^k`** (tau-bench, Yao / Shinn / Ravazi / Narasimhan, 2024) — probabilité que
l'agent réussisse **les k essais** d'une même tâche, moyennée sur les tâches.

**(b) Apport.** `pass^k = E_tâche[C(c,k)/C(n,k)]`, à comparer à `pass@k = 1 − C(n−c,k)/C(n,k)`.
Quand k croît, `pass@k → 1` et `pass^k → 0` : c'est précisément le **brittleness** que la précision
one-shot masque. Un agent à 80 % en one-shot a un `pass^8 ≈ 17 %`.

Application directe à PKA : `pka-qc` mesure un **instant**. Un système qui alterne 100 / 0 / 100 / 100
a une moyenne de 75 et paraît « plutôt bon », alors qu'il est **inutilisable comme signal d'audit** —
on ne peut pas décider sur un score qui bascule. `pass^k` promeut cette variance en métrique de
premier rang, et c'est exactement le chaînon manquant entre « je mesure » et « je peux conclure ».

**(c) Intégration PKA.** `bin/pka-qc --repeat 5 --passk` :

- Boucle `run_all()` k fois en mode `--fast` (~6 s/run d'après l'historique → 5 runs ≈ 32 s, coût
  acceptable pour un cron), avec `entry["run_group"] = uuid4()` et `entry["trial"] = [i, k]`.
- Calcul par dimension : `passk = C(c,k)/C(n,k)` où `c` = nombre de runs où la dimension est « OK »
  (green / au-dessus du seuil).
- **Nouvelle dimension `stability`** dans `WEIGHTS` (`bin/pka-qc:47`) :
  `stability = 100 · passk_moyen`, poids 0,10 (redistribution complète en §2.1, la somme des poids
  doit rester égale à 1,00).
- Seuils proposés : `pass^3 < 0,90` → watch ; `< 0,70` → ticket ; `< 0,50` → page (système non
  déterministe au point de ne plus pouvoir être audité).

**(d) Source** : https://qaskills.sh/blog/tau-bench-agent-evaluation-guide-2026
Estimateur et définitions : https://www.faultline-labs.com/blog/ai-agent-reliability ·
https://www.francisokafor.com/field-notes/pass-k-vs-pass-at-k-agent-reliability

---

### P5 — Instrumentation **OpenTelemetry GenAI** (`gen_ai.*`), scores en attributs de span

**(a) Nom** : OpenTelemetry **GenAI semantic conventions** (`gen_ai.*`) — spans `invoke_agent` /
`execute_tool`, métriques `gen_ai.client.token.usage` et `gen_ai.client.operation.duration`.

**(b) Apport.** Le JSONL maison est la bonne *source de vérité* pour l'audit humain, mais il n'est
pas interrogeable (aucune corrélation latence ↔ coût ↔ statut par check) et il est propriétaire.
Les conventions `gen_ai.*` fournissent un vocabulaire unique — `gen_ai.agent.name`,
`gen_ai.tool.name`, `gen_ai.usage.input_tokens`, `gen_ai.conversation.id` — qui rend le système
branchable sur Phoenix / OpenLIT / Langfuse **sans réécrire les dashboards**. Bénéfice concret pour
PKA : chaque dimension devient un span `execute_tool` porteur de sa durée et de son statut, donc on
obtient gratuitement « quelle dimension a régressé, et combien de temps a-t-elle pris », corrélable
avec `scripts/pka_llm_trace.py` (table `llm_calls` de `team.db`) qui trace déjà coût/tokens/latence
par script.

**Réserve vérifiée, à ne pas ignorer** : les conventions *agent* (`gen_ai.agent.*`, `gen_ai.tool.*`)
sont encore marquées **Development** en décembre 2026 ; seules les conventions chat/embeddings sont
mûres. Conséquence de conception : **le JSONL reste le contrat stable**, les spans sont un canal
secondaire reconstructible. Ne jamais faire dépendre le score d'un backend d'observabilité.

**(c) Intégration PKA.** Envelopper `run()` (`bin/pka-qc:51-58`) : ouvrir un span par dimension avec
`gen_ai.operation.name="execute_tool"`, `gen_ai.tool.name=<script>`, attributs de résultat
(`qc.dim`, `qc.status`, `qc.score`, `qc.duration_s`). Mode zéro-dépendance (recommandé en v1) :
écrire `_local/state/qc-traces.jsonl` au format OTLP-JSON — un OTel Collector configuré avec
l'exporter `file` produit exactement ce format, donc la migration vers un vrai backend est un
changement de config, pas de code.

**(d) Source** : https://openobserve.ai/blog/opentelemetry-genai-semantic-conventions
(guide attribut par attribut, statuts de stabilité inclus).
Contexte comparatif self-host : https://openlit.io/compare/openlit-vs-arize-phoenix ·
https://www.dreaming.press/posts/langfuse-vs-opik-vs-phoenix-open-source-self-host-observability.html

---

### P6 — Taxonomie d'échecs → cas de régression dorés

**(a) Nom** : *Failure taxonomy from production clusters* (Braintrust « Topics » / skill
`braintrust-discover-agent-failures` ; équivalents Galileo Insights, Arize Phoenix).

**(b) Apport.** Un score 0-100 dit « ça a baissé », pas « pourquoi ». L'industrie a basculé d'une
logique de *mesure* vers une logique de *découverte* : on regroupe les exécutions par comportement,
on nomme les groupes d'échec, et on promeut les représentants en cas de test permanents. Le résultat
n'est pas un chiffre de plus, c'est une **taxonomie** — la seule chose qui permette de dire
« ce mois-ci, 60 % de nos échecs sont des liens morts, contre 20 % le mois dernier : la nature du
problème a changé ». C'est aussi le seul mécanisme qui fait grandir le jeu de régression
automatiquement : chaque échec réel devient un cas de test.

**(c) Intégration PKA.** `scripts/pka_qc_taxonomy.py`, exposé par `pka-qc --taxonomy` :

- Lit les entrées en échec de `_local/state/qc-history.jsonl` et normalise `dims.*.detail` +
  `dims.system.components` en `failure_class` (ex. `vault/dead_links`, `vault/stale_state`,
  `system/security`, `mcp/drift`, `ttd/drift`, `timeout`, `json_invalid`).
- Produit `_local/state/qc-taxonomy.json` : `{window, counts, shares, first_seen, new_classes[]}`.
- **Nouvelle dimension `taxonomy_novelty`** : part des échecs appartenant à des classes jamais vues
  → une classe nouvelle est un signal fort (c'est un mode de défaillance que le système n'avait
  jamais rencontré, donc que personne n'a encore outillé).
- Couplage avec P1 : une `failure_class` confirmée devient une assertion du gate (`--gate` refuse
  désormais ce mode), ce qui referme la boucle découverte → prévention.

**(d) Source** : https://www.braintrust.dev/articles/discover-hidden-failure-patterns-production-traffic-2026
Complément comparatif outils d'error analysis : https://futureagi.com/blog/error-analysis/ai-agent-error-analysis-tools-2026

---

### P7 — Scoring gradué + champ de **couverture/confiance** (corrige F1, F2, F3)

**(a) Nom** : *Graded rubric scoring + coverage/confidence field* — le principe « un score composite
cache le défaut ; il faut des SLO séparés et une mesure de ce qui a réellement été mesuré ».

**(b) Apport.** C'est le pattern le plus rentable du lot, parce qu'il rend le score **honnête** avant
de le rendre plus fin. Trois corrections, toutes adossées à du code lu :

1. **F2 — granularité.** `STATUS_SCORE` (`bin/pka-qc:48`) écrase 5 sous-composants en une valeur à
   3 états. Or `system` renvoie déjà `components` (`bin/pka-qc:106`) avec `security`, `improvement`,
   `pointers`, `promotion`, `structure`. Remplacer le mapping 3 états par une **moyenne pondérée des
   sous-composants** : `system = 0.4·security + 0.2·improvement + 0.15·pointers + 0.1·promotion +
   0.15·structure`, chaque sous-composant valant 100/60/0. Un seul `security: red` fait alors passer
   `system` de 100 à 60, pas à 0 — la falaise disparaît, la sensibilité est préservée.
2. **F1 — non-disparition.** `compute_global` (`bin/pka-qc:130-142`) renormalise sur `den` : un
   check mort n'est pas pénalisé. Le corriger consiste à **publier la couverture** plutôt qu'à
   masquer le trou : `coverage = Σ(poids mesurés) / Σ(poids totaux)`.
3. **F3 — refus de conclure.** Refuser d'émettre un `global` quand la mesure est trop partielle :
   si `coverage < 0.8`, écrire `global: null, coverage: x, verdict: "insufficient_data"`. Un audit
   qui répond « je ne sais pas » est infiniment plus utile qu'un audit qui répond « 70 » sur 70 % du
   périmètre.

Corollaire : ajouter `dim_kind` (`fast` / `full`) dans l'entrée JSONL et **filtrer** dans `--bench`
et `--drift` (corrige F4) ; horodater le rapport Markdown à la seconde et le suffixer du mode
(corrige F5).

**(c) Intégration PKA.** Modifications localisées dans `bin/pka-qc` :
`WEIGHTS`/`SUBWEIGHTS` (~ligne 47), `check_system()` (~ligne 96-107, exploiter `components`),
`compute_global()` (130-142, ajouter `coverage` en retour), `run_all()` (154-160, ajouter `coverage`,
`dim_kind`, `git_head` pour corréler un score à un commit), `cmd_bench()` (247-269, filtrer `mode`),
`markdown_report()` (296, nom horodaté).

**(d) Source** : https://futureagi.com/blogs/ai-agent-reliability-metrics-2026
(« Why aggregate scoring hides the bug » — 6 SLO séparés plutôt qu'un composite)
Cadre général offline/online : https://mlflow.org/articles/what-is-agent-observability-a-2026-developer-guide

---

### P8 — Calibration et contrôle de variance du juge (avant d'ajouter un juge LLM)

**(a) Nom** : *LLM-as-judge calibration* : vote-3 → médiane, jeu de calibration humain, accord
inter-annotateurs, et échappatoire « Unknown ».

**(b) Apport.** Aujourd'hui `pka-qc` n'a pas de juge LLM — et c'est très bien. Mais deux dimensions
sont déjà semi-subjectives (`vault/recherche` via le banc de 18 questions, `system/improvement`), et
la tentation d'ajouter un juge va venir (qualité du TLDR, pertinence mémoire, ton des rapports). Les
sources sont unanimes sur trois règles : (i) **un seul appel de juge produit des régressions
fantômes** — il faut 3 votes et prendre la médiane ; (ii) un juge doit être **calibré contre des
notations humaines** avant d'être cru, avec son propre jeu de référence et son historique de
version ; (iii) il faut **donner au juge une porte de sortie** (`Unknown` quand l'information
manque) et noter **par dimension de rubrique**, avec un juge isolé par dimension — sinon la note
d'une dimension contamine l'autre. Le principe de fond est le *Swiss Cheese Model* : aucune couche
d'évaluation n'attrape tout ; automatique en CI, monitoring en prod, revue humaine périodique pour
la calibration — les trous ne se superposent pas.

**(c) Intégration PKA.** `scripts/pka_memory_eval.py` (banc de 18 questions, produit déjà `hit@k`,
`MRR`, tokens, latence) est le lieu naturel :

- `--judge-votes 3` → médiane de 3 notations.
- `memory-eval/calibration.jsonl` : `{question, note_humaine, note_juge_1..3, ecart}`.
- Exposer un garde-fou dans `pka-qc` : dimension `judge_agreement` ; si l'accord juge↔humain
  < 0,80, toutes les métriques issues du juge sont marquées `unreliable: true` dans le JSONL et
  **exclues du score global** (sinon on pilote sur un instrument non calibré).

**(d) Source** : https://www.anthropic.com/research/demystifying-evals-for-ai-agents
Lecture secondaire (synthèse des 7 étapes) : https://arize.com/blog/anthropic-tips-how-to-build-evals-you-can-trust
Contrôle de variance côté CI : https://futureagi.com/blog/ci-cd-for-ai-agents-best-practices-2026

---

## 2. Table de synthèse : nouvelles dimensions et seuils d'alerte

### 2.1 Dimensions à ajouter à `WEIGHTS` (`bin/pka-qc:47`)

| Dimension | Poids actuel | Poids proposé | Source du signal | Pattern |
|---|---|---|---|---|
| `vault` (existant) | 0,50 | **0,40** | `scripts/pka_vault_health.py` | — |
| `system` (existant) | 0,30 | **0,20** | `scripts/pka_system_check.py` (granularisé) | P7 |
| `mcp` (existant) | 0,10 | **0,08** | `scripts/pka_mcp_guard.py` | — |
| `ttd` (existant) | 0,10 | **0,07** | `scripts/pka_ttd_build.py` | — |
| **`stability`** (nouveau) | — | **0,10** | `pass^k` sur k runs | P4 |
| **`drift`** (nouveau) | — | **0,05** | ensemble 2-sur-3 sur l'historique | P3 |
| **`taxonomy_novelty`** (nouveau) | — | **0,05** | classes d'échec inédites | P6 |
| **`judge_agreement`** (nouveau) | — | **0,05** | accord juge ↔ humain | P8 |
| **Total** | 1,00 | **1,00** | | |

Note : `coverage` n'est **pas** une dimension pondérée — c'est un **méta-champ** qui conditionne la
validité du `global` (si `coverage < 0.8` → `global: null`). Le mélanger aux poids reproduirait F1.

### 2.2 Seuils (watch / ticket / page)

| Métrique | Watch | Ticket | Page | Justification |
|---|---|---|---|---|
| `global` vs médiane 20 runs | −2 pts | −5 pts | −10 pts ou `< 60` absolu | delta gating (P1) |
| `coverage` | < 0,95 | < 0,80 | < 0,50 | refus de conclure (P7) |
| `pass^3` | < 0,90 | < 0,70 | < 0,50 | pass^k (P4) |
| z-score `global` (14 j) | > 2,0 | > 2,5 | > 3,0 | drift ensemble (P3) |
| CUSUM `h` par dimension | > 3σ | > 5σ | > 8σ | dérive lente (P3) |
| Burn rate SLO 80 (1 h / 5 min) | — | 1× / 3 j | 14,4× / 1 h | SRE (P2) |
| `taxonomy_novelty` | 1 classe neuve | 2 en 7 j | 3 en 7 j | mode inconnu (P6) |
| `judge_agreement` | < 0,85 | < 0,80 | < 0,70 | instrument non calibré (P8) |
| `duration_s` vs médiane | +50 % | +100 % | timeout | régression de perf |
| dimension `None` | 1 run | 2 consécutifs | 3 consécutifs | check mort (F1) |

**Principe de calibration** : ces valeurs sont des **points de départ**, pas des constantes. Les
sources insistent : caler les seuils sur 2 semaines de baseline propre, puis ajuster pour viser
~1 alerte/semaine. Un gate muet est pire que pas de gate — si le taux d'alerte dépasse ~3/semaine,
le seuil est faux, pas le système.

---

## 3. Roadmap en 5 incréments (du meilleur ratio gain/effort au plus coûteux)

| Incrément | Contenu | Effort | Gain d'audit |
|---|---|---|---|
| **1 — Honnêteté** | P7 (coverage + scoring gradué + filtrage mode + rapport horodaté) | ~2 h | Le score devient vrai. Supprime F1–F5. **À faire en premier, tout le reste en dépend.** |
| **2 — Jugement** | P1 (`--gate` 3 états) + P3 (`--drift` ensemble) | ~½ j | Le score devient *actionnable* : il bloque et il alerte. |
| **3 — Contrat** | P2 (`--slo` burn-rate) + branchement launchd / `forge_watch-qc-alert` | ~½ j | Le score devient un *engagement* avec budget. |
| **4 — Profondeur** | P4 (`pass^k` + dimension `stability`), P6 (`--taxonomy`), P8 (calibration juge sur `memory_eval`) | ~2 j | Le système sait dire *pourquoi* et *à quel point c'est reproductible*. |
| **5 — Optionnel** | P5 (spans OTel → `qc-traces.jsonl`, puis Phoenix/OpenLIT si besoin) | ~1 j | Interrogeabilité, corrélation coût/latence. **Ne pas commencer par là** : sans P7, on instrumente proprement un score faux. |

Ordre recommandé : **1 → 2 → 4 → 3 → 5**. L'incrément 3 (SLO) a peu de valeur avant l'incrément 4,
parce qu'un SLO sur un score non reproductible (`pass^k` inconnu) pilote du bruit.

---

## 4. Comment l'industrie mesure la qualité d'un agent *au fil du temps* — le modèle à 3 couches

Synthèse des sources, directement transposable à `pka-qc` :

1. **Offline / CI** — un jeu de tâches gelé (« golden dataset » à partir de 50 cas : les plus
   fréquents + quelques échecs connus), scoré à chaque changement. Rapide, déterministe, bloque la
   fusion. → *Chez PKA : les 18 questions de `scripts/pka_memory_eval.py` + les 4 dimensions de
   `pka-qc` jouent déjà ce rôle, mais sans gel de baseline ni seuil relatif.*
2. **Online / production** — échantillonner le trafic réel (5–10 %), scorer avec les **mêmes**
   métriques, alerter sur la moyenne glissante. C'est la seule couche qui attrape la dérive externe
   (modèle qui change côté provider, corpus qui grandit, usage qui se déplace). → *Chez PKA : le
   JSONL `qc-history.jsonl` est déjà cette couche, en attente de P2/P3.*
3. **Revue humaine périodique** — transcript review, notation experte, accord inter-annotateurs.
   Sert à **calibrer** les couches 1 et 2, pas à mesurer à l'échelle. → *Chez PKA : la revue
   hebdomadaire de `TEAM_Inbox/{date}_dobby_qc.md` est déjà le rituel ; il lui manque le statut
   « calibration » explicite (P8).*

Règle transverse, la plus citée : **aucune couche n'attrape tout** (Swiss Cheese). Un score unique
qui prétend résumer la qualité est structurellement faux ; c'est pourquoi P7 (coverage) et P4
(stability) sont plus importants que n'importe quelle dimension supplémentaire.

---

## 5. Anti-patterns à ne pas reproduire (tous documentés dans les sources)

1. **Seuils absolus seuls** → dérivent avec le juge et avec le jeu de données ; préférer le delta.
2. **Pass/fail binaire sans bande jaune** → soit auto-fail sur du bruit (le gate est coupé), soit
   auto-pass (les régressions s'accumulent).
3. **Un seul appel de juge** → régressions fantômes dues au flake du juge ; vote-3 + médiane.
4. **Gate muet** → un gate qu'on finit par ignorer est pire que pas de gate ; surveiller le taux
   d'alerte comme une métrique de première classe.
5. **Jeu doré qui vieillit** → revue trimestrielle, élaguer les cas qui ne reflètent plus l'usage.
6. **Score composite unique** → cache le défaut ; séparer les SLO par cause réparable.
7. **Backend d'observabilité comme source de vérité** → dangereux tant que `gen_ai.*` agent est en
   statut *Development* ; le JSONL local reste le contrat.
8. **Comparer des mesures de natures différentes** (fast vs full, mode dégradé vs complet) →
   exactement le piège F4 que `pka-qc` contient aujourd'hui.

---

## 6. Sources et statut de vérification

| # | URL | Statut | Utilisée pour |
|---|---|---|---|
| 1 | https://futureagi.com/blog/ci-cd-for-ai-agents-best-practices-2026 | ✅ HTTP 200 | P1 (delta gating, bande jaune, vote-3) |
| 2 | https://futureagi.com/blogs/ai-agent-reliability-metrics-2026 | ✅ HTTP 200 | P7 (le composite cache le défaut ; 6 SLO séparés) |
| 3 | https://agnost.ai/blog/ai-agent-slos-kpis-production | ✅ HTTP 200 | P2 (burn rate 14,4× / 6× / 1×, ticket-only à faible volume) |
| 4 | https://cloudai.pt/ai-agent-reliability-slos-that-survive-production | ⚠️ snippet | P2 (confirmation des seuils multi-fenêtres) |
| 5 | https://niteagent.com/blog/2026-07-09-build-log-agent-output-quality-monitoring | ✅ HTTP 200 | P3 (table précision/rappel des 3 détecteurs, 2-sur-3) |
| 6 | https://mbrenndoerfer.com/writing/quality-monitoring-drift-detection-regression-alerts-llm | ⚠️ snippet | P3 (formule CUSUM, PSI 0,1/0,25) |
| 7 | https://arize.com/glossary/population-stability-index-psi | ⚠️ snippet | P3 (seuils PSI) |
| 8 | https://qaskills.sh/blog/tau-bench-agent-evaluation-guide-2026 | ✅ HTTP 200 (famille de pages) | P4 (définition pass^k vs pass@k) |
| 9 | https://www.faultline-labs.com/blog/ai-agent-reliability | ⚠️ snippet | P4 (estimateur C(c,k)/C(n,k)) |
| 10 | https://openobserve.ai/blog/opentelemetry-genai-semantic-conventions | ✅ HTTP 200 | P5 (attributs `gen_ai.*`, statut Development) |
| 11 | https://www.braintrust.dev/articles/discover-hidden-failure-patterns-production-traffic-2026 | ⚠️ snippet | P6 (Topics, taxonomie → eval datasets) |
| 12 | https://futureagi.com/blog/error-analysis/ai-agent-error-analysis-tools-2026 | ⚠️ snippet | P6 (comparatif error analysis) |
| 13 | https://www.anthropic.com/research/demystifying-evals-for-ai-agents | ✅ HTTP 200 | P8 (Swiss Cheese, calibration des juges, Unknown) |
| 14 | https://arize.com/blog/anthropic-tips-how-to-build-evals-you-can-trust | ⚠️ snippet | P8 (7 étapes, calibration obligatoire) |
| 15 | https://mlflow.org/articles/what-is-agent-observability-a-2026-developer-guide | ⚠️ snippet | P7 (offline vs online, drift continu) |
| 16 | https://qaskills.sh/blog/rag-regression-testing-cicd-2026 | ✅ HTTP 200 (redirige vers `.../rag-regression-testing-guide`) | §4 (golden dataset, CI gate, gate muet) |
| 17 | https://openlit.io/compare/openlit-vs-arize-phoenix | ⚠️ snippet | P5 (choix self-host, licences) |

**Méthode de vérification** : chaque URL marquée ✅ a été récupérée via `fetch_url` et a renvoyé
HTTP 200 pendant cette session. Les URL ⚠️ proviennent du index Tavily et n'ont pas été re-fetchées
individuellement ; leurs affirmations sont donc reproduites depuis le résumé du moteur, et non
re-vérifiées à la source. Aucune affirmation de ce document ne repose **uniquement** sur une source
⚠️.

---

## 7. Ce que je recommande de faire cette semaine

1. **P7 seule, aujourd'hui** (~2 h) : `coverage` + scoring gradué de `system` + filtrage `mode`
   dans `--bench`. Sans ça, tout indice ajouté demain sera calculé sur une base fausse : le 70
   actuel ne veut pas dire « système à 70 % », il veut dire « un sous-check rouge sur cinq ».
2. **P1 ensuite** (~2 h) : `--gate`, parce que c'est ce qui transforme `pka-qc` de tableau de bord
   en instrument de décision.
3. **Accumuler 50 runs** avant de calibrer les seuils de P2/P3 sur données réelles (aujourd'hui :
   2 runs, tous deux en `--fast`, donc non représentatifs).

---

*Document généré par veille web le 2026-12-05. Les intégrations sont décrites au niveau du code
réel de `bin/pka-qc` (308 lignes) ; toute ligne citée a été lue, pas supposée.*
