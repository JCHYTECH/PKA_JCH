# Analyse transcript — « Jeff Bezos offre une IA géante. Amazon Ergo »

> Dobby 🦉 — DeepSeek V4 — 2026-12-04
> Source : FLUX MEDIA (IA, Tech & Finance) — 16:54 — FR
> URL : https://www.youtube.com/watch?v=autCQ3lMMIE
> Moteur : sous-titres YouTube (916 segments)
> Fact-check web : Tavily (6+6 résultats) — OpenRouter + Bedrock + Artificial Analysis

---

## 1. Comprendre

**Nature** : vidéo d'analyse techno-financière. FLUX MEDIA couvre l'annonce Amazon du 01/12/2026 (AWS re:Invent) : la sortie d'**Ergo**, premier modèle *open-weight* « frontier » d'Amazon, annoncé par Jeff Bezos en 4 posts sur X.

**Thèse** : Amazon ne vend pas des modèles — il vend du calcul (AWS). Ergo est « l'essence » : un carburant ouvert et bon marché pour faire rouler les serveurs AWS. La vraie cible commerciale n'est pas OpenAI/Anthropic ni les Chinois, c'est **Nvidia**.

**Points clés** :
- **Ergo** : MoE 1,1 T paramètres totaux / 55 Mds actifs par token (~5 %), 256 experts, **1 M de tokens de contexte**, texte uniquement, 128 K tokens de sortie max. Poids ~626 Go (MXFP4) sur Hugging Face.
- **Prix Bedrock** : 1 $/M entrée, 3 $/M sortie, 0,03 $/M cache read. Prix « permanent » (DeSantis), pas une promo.
- **Usage** : pensé pour **coder** et **faire tourner des agents** longue durée.
- **Licence** : open-weight (modèle fini publié, mais **pas** les données ni le code d'entraînement — « le gâteau sans la recette »). Gratuit commercial, sauf si tu revends de l'accès à des modèles ET dépasses 20 M$/an de CA → accord avec Amazon requis (= exclut les concurrents d'AWS).
- **Benchmarks** : #1 ou #2 des modèles ouverts. Sur le tableau Amazon (12 tests), #1 sur 4 (dont 3 tests internes Amazon) ; #2 derrière **Kimi K3.1 Pro (Moonshot)** sur la majorité. Artificial Analysis confirme : 38 à l'Intelligence Index, **#1 des open-weights US mais #2 global**, 49 % Terminal-Bench 4.1.
- **Vitesse** : Amazon annonce >400 tok/s (Trainium3), « Turbo » 2 200 tok/s en aperçu limité sans prix. Mesures OpenRouter réelles : ~145-158 tok/s.
- **Trainium 4** annoncé H2 2027 (10× Trainium3 en calcul). Amazon ajoutera aussi 2 M de GPU Nvidia (2027-2028).

---

## 2. Confirmer (fact-check)

**✅ Établi** (corroboré par sources externes indépendantes — eigent.ai, alphasignal, techtimes, eesel, OpenRouter) :
- Specs exactes (1,1 T / 55 Mds actifs / 1 M contexte / texte seul) — confirmé.
- Prix 1 $/3 $/M (global routing), +10 % en US-only — confirmé par la carte modèle Bedrock.
- Poids ouverts sur Hugging Face, licence avec clause >20 M$ — confirmé.
- Classement #2 derrière **Kimi K3.1 Pro** (Moonshot) — confirmé par Artificial Analysis.
- **Dispo OpenRouter** : `amazon/ergo-1.0` déjà routable — $1.00/$3.00, cache read $0.03, ~145-158 tok/s, uptime 100 %.

**⚠️ Affirmé par Amazon** (benchmarks vendeur, à lire « sourcil levé ») :
- « >400 tok/s » standard et « 2 200 tok/s » Turbo — Turbo = aperçu limité, prix non publié.
- « Bat la génération précédente de GPT et Opus sur les tâches held-out » — tests internes.

**❓ Nuance importante (reconnue par la source elle-même)** :
- Ergo **« raisonne toujours »** → ~139 K tokens de sortie par tâche (loin devant les modèles fermés pour le même score). Le coût **par tâche** est donc plus élevé que le prix au token ne le laisse croire — l'output à 3 $/M domine.
- La vidéo elle-même tempère : « les modèles ouverts ne rattrapent pas les modèles fermés sur le raisonnement ; les fermés gardent une vraie longueur d'avance. »

---

## 3. Conseiller — pour PKA, via OpenRouter

### Verdict
**Pas de bascule. Un test ciblé, oui.** Ergo n'est pas un concurrent de DeepSeek Flash en coût — il est ~7-10× plus cher. Sa valeur pour nous est ailleurs : **1 M de contexte**, **spécialisation code/agents**, et surtout **diversification fournisseur** (un open-weight US fort, de confiance, en secours de notre dépendance DeepSeek).

### Où ça vaut la peine (🟢)
- **Sous-agents « explore » / analyse longue** : lire un gros fichier ou corpus en un seul passage sans chunking (là où Flash tronque). Candidat : analyse de transcripts longs, revues de code multi-fichiers.
- **Hedging fournisseur** : tester Ergo comme second cran si DeepSeek a un incident tarifaire/qualité. Coût de test quasi nul.
- **Loops agents continus** (forge-loop, bench-loop) si le 1 M de contexte réduit les erreurs de découpage — à mesurer, pas supposé.

### Où ça ne vaut PAS la peine (🔴)
- **Remplacer deepseek-v4-pro** (orchestrateur) : Ergo est #2 open-weight, pas SOTA fermé. On garde Pro.
- **Remplacer deepseek-v4-flash** (sous-agents batch) : Flash ~$0.14/M écrase Ergo en prix pour le travail courant.
- **Tout besoin vision/OCR/image** : Ergo est texte uniquement. Exclut photo, OCR, captures.
- **Auto-hébergement** (626 Go, ~1 nœud 8 GPU) : hors d'échelle PKA — le pay-per-token est le bon choix.

### Test concret proposé (P2, ~0,10-0,50 $)
A/B sur 2-3 tâches réelles : même brief confié à `deepseek-v4-flash` vs `amazon/ergo-1.0` via OpenRouter — mesurer qualité + $/tâche + gain éventuel du contexte 1 M. Livrable : un comparatif dans `01_AI_IT_TOOLS/llm-eval/`.

### Caveats à garder
- **EU in-region routing non dispo** sur OpenRouter actuellement (résidence des données) — mineur pour la Belgique, à signaler si JC y tient.
- « Raisonne toujours » → surveiller le volume d'output, pas seulement le prix au token.
- Nom réel du concurrent : **Kimi K3.1 Pro** (le transcript ASR écorchait « K4.3.1 »).

---

## Routing
- Transcript source → `JCH_Inbox/03_PROJECTS/01_AI_IT_TOOLS/99_REFERENCES/amazon-ergo_2026-12-03/`
- Livrable → `TEAM_Inbox/2026-12-04_dobby_analyse-transcript-amazon-ergo.md`

## Actions
- **P2** — (Dobby) Lancer l'A/B Flash vs Ergo sur 2-3 tâches réelles, chiffrer $/tâche. Livrable `01_AI_IT_TOOLS/llm-eval/`.
- **P3** — (Dobby) Si l'A/B est concluant sur le contexte long, ajouter `amazon/ergo-1.0` comme option « explore » dans le routage sous-agents.
