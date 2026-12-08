# Analyse transcript — DeepSeek Super Agent (Nerdy Kings, Short FR)

> Dobby 🦉 — 2026-12-08 — Projet 01_AI_IT_TOOLS
> Source : `2026-11-09_transcript-deepseek-lance-un-concurrent-de-claude-code.md` (YouTube Short, sous-titres auto)

## Nature

YouTube Short FR (1:44), chaîne **Nerdy Kings** (vulgarisation IA), publié 2026-11-09.
Positionnement : annonce de veille, ton promotionnel léger, avec une auto-nuance en fin.

## Thèse

DeepSeek lance **Super Agent**, un rival **open source** de Claude Code, porté par
l'infrastructure **DeepSeek Harness** : à modèle égal, il égalerait Claude Code sur un
benchmark de 30 tâches pour un coût **~5,6× inférieur**.

## Points clés

- **Super Agent** : récupère une issue GitHub, analyse le code, identifie le bug, propose
  un correctif — sans ouvrir de conversation pour expliquer chaque étape.
- **Architecture** : un **routeur** distribue le travail à **plusieurs agents en parallèle**,
  chacun avec son propre environnement (un corrige un bug, un développe une feature,
  un travaille sur l'interface).
- **Infra** : **DeepSeek Harness** (open source).
- **Benchmark** (30 tâches de programmation) : **63,3 %** de réussite, « exactement comme
  Claude Code avec le même modèle » ; coût médian par tâche réussie **3,8 $** (DeepSeek)
  vs **18,34 $** (Claude Code) → **~5,6×** moins cher.
- **Auto-nuance de l'auteur** : « Super Agent reste encore un prototype expérimental ».

## Confirmer (fact-check)

- ✅ **Établi** — déjà corroboré dans PKA (`TEAM_Inbox/2026-11-07_dobby_analyse-transcript-deepseek-superagent.md`) :
  benchmark **Frontier Harness Eval**, 9 harnais, 30 tâches, même modèle (DeepSeek V3).
  Codex 66,7 % ; DeepSeek Harness (Creator) = Claude Code = **63,3 %** (19/30).
  Coût médian **3,28 $** vs 18,34 $ ≈ 5,6×. La vidéo est cohérente sur 63,3 % / 18,34 $ / 5,6×.
- ⚠️ **Écart à réconcilier** : la vidéo annonce **3,8 $** pour DeepSeek, notre référence
  consignée donne **3,28 $**. Écart mineur (~16 %), probablement un arrondi ou une variante
  de calcul — ne change pas l'ordre de grandeur (5,6×). À noter, pas à corriger en aveugle.
- ⚠️ **Formulation ambiguë** : « Claude Code avec le même modèle d'IA » peut se lire comme
  « DeepSeek = Claude ». En réalité le benchmark isole le **harnais** (Codex / Claude Code /
  Harness) sur un même modèle (DeepSeek V3) — c'est un benchmark de harnais, pas de modèles.
- ❓ **Non prouvé** : fiabilité en production du Super Agent (bêta). La vidéo le reconnaît
  elle-même (« prototype expérimental »).

## Conseiller (usage PKA)

- **Redondance** : sujet déjà couvert par 3 analyses PKA (07/11, 08/11, 26/11) + dossier
  `99_REFERENCES/deepseek-superagent_2026-11-06/`. Cette vidéo n'apporte **rien de nouveau
  sur le fond** — reprise vulgarisée du même benchmark.
- **Seul apport net** : le chiffre **3,8 $** qui diverge de notre **3,28 $** consigné.
- **Impact croisé** : 01_AI_IT_TOOLS 🟢 (veille déjà capitalisée). Leçon « harnais ≠ modèle »
  déjà consignée (`USER.md`, archi harnais Dobby 26/11). Aucun projet à débloquer.
- **Actions** :
  - ⚪ **P2** : réconcilier le coût (3,28 $ vs 3,8 $) par une note dans l'analyse du 07/11.
  - Aucun P0/P1 — pure veille, déjà capitalisée.

## Livrable / routing

- **Livrable** : `TEAM_Inbox/2026-12-08_dobby_analyse-transcript-nerdy-kings-deepseek-superagent.md`
- **Transcript** : `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/deepseek-superagent_2026-11-09/`
