# Revue harnais Dobby — « Harness Engineering 2.0 »

> **Date :** 2026-12-06 · **Auteur :** Dobby 🦉 · **Type :** exécution P1/P2/P3
> **Source :** transcript « Building a Better AI Agent (Harness Engineering 2.0) », Rajistics (45 min)
> **Références :** `docs/system/harnais-pka.md` (mapping) · `TEAM_Inbox/2026-11-26_dobby_synthese-harnais-dobby.md` (migration Hub) · `SOUL.md` (règles) · `TEAM_Inbox/2026-12-06_dobby_analyse-transcript-harnais-engineering-2.0.md` (analyse source)

---

## P1 — Revue du harnais (7 axes du talk vs PKA)

Verdict par axe : ✅ déjà en place · 🔧 correction appliquée · 📌 à surveiller.

1. **Le harnais compte (41 → 61 = +20 pts)** → ✅ déjà documenté : `harnais-pka.md` §1 « le verrouillage est dans le harnais, pas dans le modèle ». Rien à ajouter.
2. **Harnais maison & anti-lock-in** → ✅ carte de possession (`harnais-pka.md` §3) + règle « source canonique unique ». Le runtime TUI est le seul maillon emprunté, assumé.
3. **Conception d'outils — la saturation du contexte** → ✅ déjà traité : `SOUL.md` « Règle description d'outil » (2026-12-06) + outils de découverte différée (`tool_search_tool_*`, `find-skills`). 📌 discipline à tenir : noyau d'outils + outil-descripteur, pas d'exposition massive.
4. **Contexte & mémoire — risque « Summer »** → 🔧 **correction appliquée ce jour** (voir P2).
5. **Compétences & routage — `agents.md` + réévaluer les skills** → ✅ `AGENTS.md` pointer unique + audit skills du 2026-11-25. 📌 instaurer une **réévaluation des skills à chaque saut de modèle** (pas seulement un audit ponctuel).
6. **Objectifs & vérification + coût (cache, routage, verifiers)** → ✅ `task_gate_run` + Verification Principle + awareness prefix-cache. 📌 voir P3.
7. **Multi-agent — « commence par un agent unique »** → ⚠️ tension assumée : PKA délègue à 31 spécialistes. C'est le cas légitime du talk (« experts spécialisés à qui déléguer »), mais les **coûts de coordination** sont à surveiller. 📌 rappel opérationnel : ne pas paralléliser des sous-agents interdépendants (déjà encodé : « si B dépend de A, lance A d'abord »).

---

## P2 — Risque « Summer » (compaction / SOUL)

**Constat :** `SOUL.md` possédait une règle d'*alerte* de contexte (« Alerte compression de contexte », seuil 50 %) mais **aucun garde-fou post-compaction**. Or le risque « Summer » n'est pas l'alerte, c'est l'oubli : une règle non-négociable perdue dans le résumé de `/compact`.

**Correction appliquée :** nouvelle règle dans `SOUL.md` —

> « Règle après-compaction — relire SOUL avant de reprendre (2026-12-06) » : après tout `/compact`, avant une tâche non triviale, Dobby relit la section « Règles de comportement » de `SOUL.md`. Les règles critiques vivent sur disque, pas dans le transcript.

**Résiduel :** la règle est désormais canonique (disque). Le risque d'oubli en session est couvert par le bootstrap (relit SOUL) + cette règle (relit SOUL après compact).

---

## P3 — Routage de modèles (niveau tâche vs étape)

**Constat :** PKA route déjà **au niveau tâche** — l'orchestrateur `deepseek-v4-pro` délègue des tâches entières à des sous-agents `deepseek-v4-flash`. Conforme à la recommandation du talk.

**Implication cache (le point nouveau) :** changer de modèle **en cours de tâche gâche le prefix-cache** et coûte cher. La structure actuelle (un sous-agent = un modèle pour la durée de sa tâche) respecte déjà cela. 📌 à figer explicitement dans `models-routing.json` : le niveau de routage par défaut est **tâche**, jamais étape.

**Recommandation :** ajouter au routage une note « ne pas re-router à l'intérieur d'une même tâche » — mais aucun changement fonctionnel requis (déjà le comportement réel).

---

## Corrections appliquées ce jour

- **`SOUL.md`** : nouvelle règle « Règle après-compaction — relire SOUL avant de reprendre ». *(P2)*

## À ratifier par JC (recommandations, non appliquées)

1. **Réévaluation des skills à chaque saut de modèle** — transformer l'audit ponctuel (2026-11-25) en cadence liée aux mises à jour de modèles. *(P1, axe 5)*
2. **Routage « tâche, jamais étape »** explicitement dans `models-routing.json` + note anti-re-routage. *(P3)*
3. **Discipline « noyau d'outils »** : limiter les MCP servers exposés au strict nécessaire par session (le talk chiffre ~50 outils → 3 via un modèle de décision). *(P1, axe 3)*

---

*Revue exécutée par Dobby 🦉 — P1 revue, P2 appliqué, P3 constaté. Les 3 recommandations ci-dessus attendent ta validation.*
