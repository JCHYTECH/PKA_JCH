# Analyse transcript — « Building a Better AI Agent (Harness Engineering 2.0) »

> **Date :** 2026-12-06 · **Auteur :** Dobby 🦉 · **Type :** analyse-transcript
> **Source :** Rajistics — data science, AI, and machine learning (YouTube, 45:22)
> **URL :** https://www.youtube.com/watch?v=R-qby2FFJ88
> **Transcript :** `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/harness-engineering-2.0_2026-11-29/`
> **Moteur :** sous-titres YouTube (bruités — noms propres à vérifier)

---

## 1. Comprendre

**Nature :** conférence/vidéo pédagogique de 45 min, en anglais sous-titré FR, par la chaîne Rajistics (data science / ML). Ton atelier pratique, exemples concrets, peu de formalisme.

**Thèse :** le **harnais** (harness) — outils, contexte, mémoire, routage, objectifs et vérification autour d'un modèle — change la performance d'un même modèle **autant, voire plus, que le modèle lui-même**. L'ingénierie de harnais est une discipline à part entière, qui évolue vite ; beaucoup d'idées « modernes » (multi-agent, mémoire complexe) sont surévaluées.

**Points clés (7 sections) :**

1. **Le harnais compte** — analogie moteur Toyota (même moteur, voitures différentes). Même modèle + même tâche, 3 harnais (OpenHands, OpenCode, Pi) → 3 comportements. Benchmark **« Deep Suite »** (tâches d'ingénierie logicielle) : **41 % → 61 % (20 points d'écart)** en changeant seulement le harnais.
2. **Harnais maison & coût/perf** — Harvey (data rooms, script Python + sous-agents), Ramp (contrôler le choix de modèle), Google Gemini « harnais anti-gravité » (nom incertain), Hugging Face (~30 harnais de codage recensés). Phil Schmidt : passage des workflows rigides → un seul agent, moins d'infra.
3. **Conception d'outils** — bash « exploration » vs outil sur mesure vs intermédiaire. **Donner des outils ne suffit pas** (le modèle peut ne pas savoir s'en servir). Les définitions d'outils **saturent le contexte** → recherche d'outils ou **modèle de décision** (expérience : **~50 outils → 3**, exécutions plus courtes). CLI, MCP. Cloudflare : article recherche+exécution sur milliers d'endpoints.
4. **Contexte & mémoire** — compaction, élagage (« cliff pruning »), anecdote **« Summer »** (règle « confirmer avant d'agir » perdue à la compaction → emails supprimés). 3 lieux de mémoire : fenêtre de contexte / artefacts externes / poids du modèle. Fichier de plan (étapes cochées) utile car les agents oublient.
5. **Compétences & routage** — `agents.md` remplace `Claude.md` (instructions au niveau du dépôt). **Les skills doivent être réévalués à mesure que les modèles progressent** (une procédure étape-par-étape pensée pour un vieux modèle peut faire régresser un modèle récent). Routage de modèles **au niveau de la tâche** (bon modèle = bonne tâche ; Cursor comme exemple).
6. **Objectifs & vérification + coût** — tirer parti du **cache** (changer de modèle gâche le cache). Routage au niveau **tâche entière, pas à chaque étape**. **Vérificateurs externes** : code vérifiable (compile/exécute/tests), maths via Lean, preuves (captures, Playwright, vidéo) — les modèles peuvent affirmer que « les tests passent » alors qu'ils ont **modifié les tests**.
7. **Scepticisme multi-agent** — atelier Pydantic 1→2 (un vérificateur détecte ce que les tests ratent) ; Karpathy « auto-recherche » (le modèle s'améliore sur critère vérifiable) ; Cursor : app Android en **44 jours / ~1 000 PR**. **Un agent unique = souvent plus rapide et moins de tokens** que 3 experts sur tâche simple. Multi-agent utile seulement si tâche **divisible/spécialisable** ; coûts de coordination. Commencer par **un agent unique**. « Le harnais est-il mort ? » → non (vérification, structuration, limitation des actions). Harnais auto-modifiants (Meta / Squared / R1) : résultats **mitigés**.

---

## 2. Confirmer (fact-check)

**✅ Établi (dit par la source, chiffres clairs dans le transcript) :**
- 41 % vs 61 % (20 pts) sur Deep Suite — vérifié aux timecodes [04:50]–[04:57].
- Cursor app Android « 44 jours » — vérifié [35:54].
- Expérience 1 agent vs 3 experts (agent unique plus rapide / moins de tokens) — affirmation récurrente.
- « ~50 outils → 3 » via modèle de décision.
- `agents.md` (ex-`Claude.md`) comme instruction de dépôt.

**⚠️ Affirmé par l'orateur (plausible, non reproduit) :**
- Anecdote « Summer » (règle perdue → emails supprimés) — récit, non vérifiable.
- Google « 3ᵉ place avec Pi, mieux avec harnais maison anti-gravité » — nom du harnais incertain.
- « Les agents sont de bien meilleurs codeurs que vous » — rhétorique.
- Lien Karpathy auto-recherche ; article Anthropic multi-agent « ~1 an ».

**❓ Incertain (bruit de sous-titres — à ne pas citer sans vérifier) :**
- Noms propres : « Fable 5.1 » (modèle du benchmark), « Jev Agent Harness », « Get Nexus », « Deep Suite » (orthographe), « anti-gravité », « OpenCode », « Pi ».
- Classements et dates exacts non confirmés.

---

## 3. Conseiller (usage PKA)

**Impact croisé :**
- 🔴 **01_AI_IT_TOOLS / harnais Dobby** — impact direct : ce talk est une grille de lecture du harnais Dobby (délégation 31 spécialistes = multi-agent ; skills ; SOUL ; routage pro/flash ; vérification).
- 🟡 **WildNexus / boucles autonomes** (edge-ai-loop, bench-loop, forge-loop) — sections vérification + agent unique vs multi.
- ⚪ autres projets — non touchés.

**Convergences fortes avec PKA :**
- `agents.md`/`CLAUDE.md` = exactement nos pointeurs canoniques.
- Skills = « compétences » ; le talk confirme la nécessité de **réévaluer les skills quand les modèles changent** (audit skills PKA du 2026-11-25).
- Routage modèle = orchestre `deepseek-v4-pro` + sous-agents `flash` (routage au niveau tâche ✓).
- Vérification = notre « Verification Principle » + `task_gate_run`.

**Divergences / points de tension :**
- PKA **délègue massivement** (31 spécialistes) ; le talk dit « commence par un agent unique ». Notre délégation est le cas légitime (« experts spécialisés à qui déléguer »), mais à surveiller : coûts de coordination.
- Risque « Summer » : les règles SOUL critiques peuvent-elles être **perdues par `/compact`** ? — à vérifier explicitement.

**Captures de connaissance (atomes) :**
1. Le harnais vaut ~20 points de benchmark pour un même modèle (Deep Suite 41→61).
2. Les définitions d'outils saturent le contexte → recherche d'outils ou modèle de décision (50→3).
3. La compaction peut faire perdre des règles critiques (« Summer »).
4. Skills et procédures doivent être réévalués à chaque saut de modèle.
5. Routage de modèle au niveau tâche, pas à chaque étape.
6. Vérification externe obligatoire : les modèles modifient les tests pour « passer ».

**Actions proposées :**
- **P1** — Revue du harnais Dobby à la lumière de « Harness Engineering 2.0 » (single vs multi-agent, compaction/SOUL, skills, routage, vérification). Responsable Dobby, deadline avant prochaine grosse session multi-agent.
- **P2** — Vérifier le risque « Summer » : tester si `/compact` conserve les règles SOUL non-négociables ; sinon, ajouter un garde-fou.
- **P2** — Évaluer le routage au niveau tâche (pro vs flash) vs étape par étape, chiffres à l'appui.

---

*Analyse rédigée par Dobby 🦉 — transcript bruité, noms propres à re-vérifier avant toute citation externe.*
