# Veille — MiniMax M4 & signaux disruptifs du futur IA

> **Date :** 2026-12-06 · **Auteur :** Dobby 🦉 · **Type :** veille large spectre
> **Déclencheur :** sortie MiniMax M4 (2026-12-03) — demande JC d'élargir aux « indices disruptifs » visibles.
> **Sources :** Tavily (web_search), MiniMax (annonce/rapport), Vals.ai, Artificial Analysis, Plotly, BenchLeader, orcarouter, ainchina, Spheron, llm-stats.

---

## TL;DR

MiniMax M4 (2,74 T / 66 B actifs, contexte 1 M, multimodal, 0,80 $ / 3,10 $ par 1 M tokens) est **un modèle solide mais non-frontier**. La vraie nouvelle n'est pas l'intelligence : c'est qu'il tourne **3× plus vite sur silicium Huawei Ascend 950DT que Kimi K3.1 sur NVIDIA GB300**. C'est le signal le plus disruptif de la sortie — la preuve que du silicium non-NVIDIA (avec HBM maison) peut servir de la frontière. Derrière, trois autres signaux : la fin du moat « fermé » (open-weight chinois), le goulot qui bascule du calcul vers la **mémoire**, et la **spécialisation agentique** (M4 = app-building visuel, pas terminal/ops).

---

## 1. Le fait déclencheur — MiniMax M4 (rappel)

- **2,74 T paramètres** (MoE), **66 B actifs/token**, **contexte 1 M** (sortie max 512 K), **nativement multimodal**.
- **MiniMax Sparse Attention 2** + entraînement RL spécialisé + distillation *multi-teacher on-policy*.
- Prix : **0,80 $ / 3,10 $** (cache 0,05 $) — ~2,7× le M3, ~5,3× le M3.1 Flash.
- **« Open-weight » = promesse** : au 4/12, aucun poids sur Hugging Face, pas de licence, pas de date.
- Profil (indépendant) : **fort app-building visuel / vibe-coding, faible terminal-first / long-horizon coding**.

---

## 2. Signaux disruptifs (le spectre large)

### Signal A — Souveraineté silicium : la preuve de concept non-NVIDIA

Le fait central : **M4 sert 1 589 tok/s par chip sur Huawei Ascend 950DT à 100 tok/s/utilisateur** — soit ~3× le débit de Kimi K3.1 sur NVIDIA GB300 (chiffres MiniMax, source NVIDIA via SemiAnalysis). C'est la première fois qu'un labo chinois avance un argument d'efficacité silicium aussi frontal.

Contexte qui rend ça structurel, pas anecdotique :

- **Ascend 950DT** : 144 Go **HiZQ 2.0** (HBM maison) à 4 TB/s, 2 PFLOPS MXFP4, SMIC 7nm N+2. Live sur Huawei Cloud depuis août 2026, shipping Q4.
- **HBM maison = le vrai moat-breaker** : le HBM représente ~50 % du coût d'un chip IA. HiBL (budget) + HiZQ (perf) retirent le levier SK Hynix/Samsung/Micron.
- **UnifiedBus** : jusqu'à **15 488 Ascend interconnectés** — scale-out sans dépendre d'un NVLink.
- **Commandes 2026 (top 5) :** ByteDance ~350 K, DeepSeek ~160 K (2,56 G$), Alibaba ~50 K, Tencent ~40 K, China Mobile ~6 K.
- **NVIDIA a perdu la Chine** (2ᵉ marché) : les H200 approuvés juil. 2026 (<200 K unités) sont un répit, pas un retournement.
- Roadmap : **Ascend 960 (Q4 2027, ~3×)** → **970 (Q4 2028, compétitif NVIDIA)**.
- **La contrainte qui borne tout :** SMIC N+2 sans EUV. Le plafond de fabrication domestique reste le goulet jusqu'à ≥2028.

*Lecture :* le moat CUDA/NVIDIA, tenu ~15 ans, commence à s'éroder par le bas (inférence) puis par le haut (training). À surveiller comme indicateur de bascule : la part des runs d'entraînement frontier sur Ascend.

### Signal B — Fin du moat « fermé » : l'open-weight chinois industrialisé

- En 2026, **4 des 5 premiers modèles open-weight** sont chinois : DeepSeek V4.1 Flash (MIT), Qwen3.8 (2,4 T/95 B), **Kimi K3 (2,8 T/104 B — plus grand open-weight jamais publié)**, GLM-5.3 (744 B/40 B), MiniMax M3/M4.
- **Le prix est une arme** : DeepSeek V3.2 ≈ **35× moins cher** en entrée que GPT-5.2 (TokenMix).
- **Licences hétérogènes** : MIT (DeepSeek, Xiaomi) / Apache (petits Qwen) / custom (Moonshot, Z.ai, MiniMax). « Open-weight ≠ open source » — des conditions commerciales peuvent s'appliquer.
- La question de fond a basculé : **« est-ce que la frontière peut rester fermée ? »** — la réponse 2026 est non.
- Les labos US open-weight se réduisent (Llama, Mistral) pendant que les frontier US restent fermés et premium.

*Lecture :* la différenciation se déplace du modèle vers le **serving, le prix et les licences**. Pour un profil local-first comme JC, c'est favorable : plus de poids déployables, moins cher.

### Signal C — Le goulot devient la mémoire, pas le calcul

- En long-contexte, le KV cache **sature la HBM bien avant le calcul** : « on manque de capacité mémoire avant de manquer de compute d'attention » (HiSparse/Stanford).
- **Sparse attention** (DSA, top-K ~2048 tokens) réduit bande passante ET FLOPs ; **MiniMax Sparse Attention 2** en est l'évolution propriétaire.
- **Mémoire hiérarchique** = la prochaine frontière serving : HBM + HBF/HBM-DRAM (SparseTier, SK Hynix), KV hiérarchique (HiSparse), SparseServe (+3,14× throughput, −9,26× TTFT).
- **Problème ouvert** : l'overhead du sparse ne disparaît pas (scan O(N) résiduel), et certaines méthodes dégradent la qualité à 128 K+ (RULER).

*Lecture :* l'efficacité n'est plus un sujet de modèle, c'est un sujet de **hiérarchie mémoire + attention sparse**. C'est exactement la réponse technique à la préoccupation « tokens/coût/latence » de JC (`USER.md`).

### Signal D — Spécialisation agentique : le « frontier unique » se fragmente

- **M4 (indépendant, Vals.ai)** : Vals Index 61,65 % (#15/45), **SWE-bench Multimodal #4/24**, Vibe Code Bench 76,43 %. Fort sur **app-building visuel / browser / proto produit**.
- **M4 faible** : Terminal-Bench 4.0 → **44,95 % vs Kimi K3.1 Pro 63,64 %** ; long-horizon coding → **25–31 pts derrière Claude Fable 5.2 / Opus 5.5** (FrontierCode-AA 2.0 : 33,0 vs 46,9).
- **Plotly DataAnalyticsBench** : 41/43 (95 %, tie #10/63) à 3,52 $/run, ~156 tok/s — mais **à égalité de précision avec son propre M3.1 Flash** (modèle plus petit).
- Les benchmarks vendor-reported (Terminal Bench 56,6 / SWE-Marathon 44,0 / OSWorld 80,0) **ne sont pas reproduits** — Artificial Analysis n'a pas de page M4 au 4/12.

*Lecture :* chaque flagship chinois se spécialise — **M4 = app-building visuel, Kimi K3.1 = terminal/ops**. On ne compare plus « un » frontier, on choisit un modèle par type de tâche. C'est une vraie évolution pour le routage multi-modèles (dont le harnais Dobby).

---

## 3. À suivre (signaux de confirmation / réfutation)

1. **Les poids M4 tombent-ils réellement ?** Date + licence. Si oui → candidat quantisation/dérivation, et bascule open-weight confirmée. Si non → « open-weight » = marketing.
2. **Artificial Analysis / Vals publient-ils un index croisé M4 vs DeepSeek V4 Pro / Opus 5.5 / Gemini ?** Sans ça, aucun placement sérieux n'est possible.
3. **La part des runs d'entraînement sur Ascend** (au-delà de l'inférence) — l'indicateur de bascule CUDA.
4. **Coût-par-tâche à chaque niveau d'effort** (M4 = reasoning toujours on) — c'est le chiffre qui décide, pas le $/1M brut.
5. **Un M4 « narrow » (distillé, long-horizon coding)** pour voir s'il comble son trou terminal/ops face à Claude.

---

## 4. Impact PKA

- **Local-first & discipline de portefeuille (JC)** : pas d'adoption. Ces flagships 2,7–2,8 T MoE sont **hors de portée du M1** (14B–32B). Les candidats locaux restent les **distillés/quantizés mid-size** (à guetter dans `Vigilance M1` de `USER.md`).
- **Harnais Dobby / routage multi-modèles** : le Signal D (spécialisation par tâche) plaide pour un **routage par type de charge** (visuel/browser vs terminal/ops) plutôt qu'un modèle unique.
- **Coût/latence (insight 31)** : le Signal C (mémoire hiérarchique + sparse attention) est la piste technique à suivre pour réduire les tokens sans perdre la qualité.
- **Aucune action immédiate** — c'est une fiche de veille, pas un chantier.

---

*Fiche rédigée par Dobby 🦉 — à réévaluer quand (1) les poids M4 seront publiés ou (2) un index tierce (AA/Vals) croisera M4 contre DeepSeek V4 Pro.*
