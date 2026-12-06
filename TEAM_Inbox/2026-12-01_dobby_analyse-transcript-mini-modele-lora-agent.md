---
title: Mini modèle IA entraîné sur 500 sites web par un agent (Alex DEW)
date: 2026-12-01
project: 01_AI_IT_TOOLS
source: https://www.youtube.com/watch?v=CV9Qqo-Nozc
auteur: Dobby 🦉
---

# Transcript — « J'ai fait entraîner un mini modèle IA sur 500 sites web par un agent »

## 1. Comprendre

**Nature** : vidéo YouTube tutoriel/démo, 16:15, français, chaîne « Alex DEW - Automatisation & IA ». Contenu de démonstration avec CTA final vers sa formation agents IA (positionnement marketing).

**Thèse** : on peut ré-entraîner (fine-tune) un mini modèle d'IA (< 2 Go) sur son PC, sans coder, en déléguant l'intégralité à un agent IA (Antigravity), pour le rendre plus performant qu'un modèle de 100 Md de paramètres sur une tâche précise.

**Points clés** :
1. **LoRA / QLoRA** — greffer un petit adaptateur (20-100 Mo) à un modèle de base gelé, sans toucher ses poids. QLoRA = sur modèle quantifié (matériel encore plus léger). Analogie : un livre de 1000 pages + 5 pages ajoutées.
2. Un petit modèle < 2 Go peut battre un 100 Md **sur une tâche étroite** (pas en général).
3. Pipeline 100 % agent : préparation des données, entraînement, benchmark, harnais — l'auteur affirme n'avoir regardé aucun code.
4. **« Méthode Caveman »** — réduire le contexte/tokens → ~50 % plus rapide ; combinée à un outil de navigation web.
5. **Distillation par démonstration** : un gros modèle entraîne un petit (il note que « les boîtes d'IA chinoises réentraînent sur Claude »).
6. **Benchmark** : LFM3 1.7B (le plus petit) gagne — 60 % de réussite sur 36 sites web, 76 % de respect de la méthode Caveman, moins de tokens, plus rapide. Un 2e entraînement → 70 %.
7. **Harnais spécialisé** : encadre le mini modèle (moins de tokens, moins d'erreurs, plus vite).
8. **Limites** : un mini modèle = une tâche ; trop d'outils le noie. Un LoRA par tâche (navigation, emails, montage…). Modèles 9B → meilleurs résultats. Qualité des données cruciale.

## 2. Confirmer

**Établi** ✅
- LoRA/QLoRA = technique réelle et standard (adaptateurs bas-rang, ~20-100 Mo, base gelée).
- Un modèle spécialisé peut battre un généraliste plus gros sur une tâche étroite.
- La distillation (gros modèle → petit) est une méthode établie.

**Affirmé par l'auteur** ⚠️ (non validé en externe)
- Benchmark maison : LFM3 1.7B à 60 % (puis 70 %) sur 36 sites, 76 % de respect Caveman.
- « +50 % de vitesse » par réduction de tokens.
- Pipeline no-code complet via Antigravity (aucun code vérifié).
- « Les boîtes IA chinoises réentraînent sur Claude » (affirmé en passant).

**Non prouvé / incertain** ❓
- La « méthode Caveman » n'est pas définie dans la vidéo (renvoi implicite à un contenu antérieur).
- Reproductibilité réelle par un non-technique sans accroc (argument de vente).

## 3. Conseiller

**Routing** : transcript → `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/mini-modele-lora-agent_2026-12-01/`

**Impact projets**
- 🟢 **01_AI_IT_TOOLS** — direct : pile IA locale (Ollama M1, gemma3/qwen2.5), fine-tuning possible des petits modèles locaux ; écho direct au « harnais Dobby ».
- 🟢 **03_WILDNEXUS** — edge AI / TinyML : le pattern « petit modèle spécialisé + LoRA » colle à la boucle `edge-ai-loop`.
- ⚪ **10_FUTURE_INVEST** — veille IA, impact faible.

**Captures de connaissance**
- LoRA/QLoRA = adaptateurs 20-100 Mo sur base gelée, un par tâche.
- Fine-tuning piloté par agent (dataset + benchmark + harnais) sans code.
- Réduire le contexte → gain de vitesse sur mini modèles.
- Petit modèle spécialisé > gros généraliste sur tâche étroite.

**Actions**
- **P1 · Dobby** — croiser avec `lfm3-liquid-ai_2026-11-08` (déjà référencé) : ce transcript est la suite applicative (fine-tune du LFM3 1.7B).
- **P2 · JC + Dobby** — évaluer un fine-tune LoRA d'un petit modèle local (M1/Ollama) sur une tâche PKA (ex. routage inbox) via `edge-ai-loop` / forge-loop.
- **P2 · Dobby** — note de veille : rapprocher « harnais spécialisé » de la veille « harnais Dobby ».
