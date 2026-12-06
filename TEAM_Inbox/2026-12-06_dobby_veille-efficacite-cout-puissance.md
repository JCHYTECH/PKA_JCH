# Veille — Efficacité coût/puissance : tous les leviers qui font baisser le prix en montant la puissance

> **Date :** 2026-12-06 · **Auteur :** Dobby 🦉 · **Type :** veille large spectre (thème récurrent)
> **Thème :** réduction de coût + augmentation de puissance — tous types de modèles et de solutions techniques.
> **Contexte :** prolonge `TEAM_Inbox/2026-12-06_dobby_veille-minimax-m4.md` (silicium Huawei, open-weight, sparse attention).
> **Sources :** Tavily, NavoKit, Mohak Chugh, Ashwani Jha, devstarsj, Spheron, ClusterBid, report-ai, algorithmine, emergentmind, metrum, ertas, tooldirectory.

---

## TL;DR

Six leviers indépendants font baisser le coût tout en montant la puissance. Ils **s'empilent** (pas de substitution). Ordre d'impact potentiel :

1. **Serving** (prefix caching 50–80 %, speculative decoding, KV compression) — le plus rapide à déployer, ROI immédiat.
2. **MatMul-free / ternaire** (BitNet : ×10 mémoire, ~×71 énergie) — le plus radical, mais hardware encore absent.
3. **Silicium dédié** (ASIC Taalas ~0,0075 $/M tokens) — ordre de grandeur, mais flexibilité sacrifiée.
4. **Distillation de raisonnement** (R1 671B → 1,5B dans un navigateur) — le levier « petit modèle, grosse tête ».
5. **Précision** (MXFP4 : ×6,1 throughput, mémoire ÷2) — déjà en production, peu de perte.
6. **Test-time** (budgets adaptatifs : ×2–4 moins cher) — le levier le moins visible, le plus sous-exploité.

**Signal transversal :** le goulot est passé du **calcul** à la **bande passante mémoire** (HBM) puis à la **latence de serving**. Les prochains gains viennent de la mémoire, pas des FLOPS.

---

## 1. Architecture — changer le calcul lui-même

### 1a. MatMul-free / BitNet b1.58 (ternaire)

- Poids contraints à **{-1, 0, +1}** (1,58 bit/poids) → la multiplication matricielle devient **addition/soustraction pure** ; ~33 % des poids sont zéro (sparsité émergente apprise).
- Revendications : **×10 moins de mémoire, ×10 moins de bande passante, ~×71 moins d'énergie** sur la logique matricielle ; « un 40B tourne en 8 Go de RAM à 35 tok/s sur CPU ».
- **Ce qui bloque :** il faut **réentraîner from scratch** (QAT obligatoire — pas de conversion fp16→ternaire). Et surtout : les gains énergie/latence supposent un **hardware ternaire qui n'existe pas à l'échelle** (sur H100/A100, ça tourne encore en INT8 GEMM, la structure ternaire n'est pas exploitée).

*Lecture :* le levier le plus disruptif à long terme pour le local/edge — mais attendre le silicium. À suivre : premiers chips nativement ternaires.

### 1b. SSM / hybride (Mamba, RWKV, Jamba)

- **Mamba 2**, **RWKV 7 (Goose)** puis **RWKV-X**, **Jamba** (Transformer + Mamba + MoE) = coût **O(n) linéaire** au lieu d'attention quadratique.
- **RWKV-X** : entraînement linéaire, **inférence à coût constant**, décodage stable jusqu'à **1 M de tokens**, passkey retrieval quasi parfait à 64 K.
- **Les hybrides dominent la production** : le pur Mamba/RWKV sous-performe en contexte court ; Jamba (hybride) égale ou dépasse le Transformer pur à 256 K+.
- **Ce qui bloque :** mémoire longue distance fragile en linéaire pur ; écosystème (training/finetuning/serving) moins mature que le Transformer.

*Lecture :* c'est l'architecture qui rend le raisonnement possible **sur smartphone/edge** — pertinent pour le local-first de JC, mais l'outillage n'est pas encore au niveau.

---

## 2. Précision — réduire les bits

- **MXFP4 / NVFP4 / FP6** (microscaling) : un facteur d'échelle partagé par blocs. Les poids MXFP4 occupent **la moitié de l'espace FP8**, libérant la HBM pour le KV cache.
- **FP4 training natif** : Quartet (100 % FP4 sur Blackwell, **~×2 sur FP8**), GPT-OSS entraîné nativement en MXFP4. Écart qualité **< 0,3 %** vs FP16.
- **×6,1 de throughput** d'inférence mesuré (AMD MI355X) ; mémoire GPU 48 Go → 12 Go en entraînement.
- **Ce qui bloque :** les projections MLP up/down sont les plus sensibles au FP4 → précision mixte par couche nécessaire (FP8 sur l'attention, FP4 sur le MLP).

*Lecture :* déjà **en production**, c'est le gain « gratuit » le plus sûr. Directement utile pour compresser les modèles du M1.

---

## 3. Entraînement — fabriquer l'intelligence moins cher

### Distillation de raisonnement

- **DeepSeek-R1 (671B, 37B actifs) → distillats Qwen 1,5B / 7B / 8B** : quasi-parité sur les tâches de raisonnement (AIME 2024 52,7 au 7B).
- Le **1,5B tourne dans un navigateur à ~60 tok/s** ; le 7B = « single-GPU power ».
- Pattern généralisé : **un grand modèle RL produit la donnée de raisonnement, des petits l'héritent**. C'est le mécanisme de fond derrière la démocratisation.

### MoE (activation partielle)

- DeepSeek-R1 n'active que **37B sur 671B** par token → **~×5 moins de compute** qu'un dense 70B équivalent. Le MoE est le « 1-bit » du calcul : on ne paie que ce qu'on active.

*Lecture :* c'est LE levier pour JC — des **distillats mid-size (7B–32B)** qui raisonnent presque comme des géants, à héberger sur le M1 (Ollama). À surveiller dans `Vigilance M1` de `USER.md`.

---

## 4. Serving — servir l'intelligence moins cher (le plus rentable aujourd'hui)

Stack 2026 (vLLM / SGLang) : PagedAttention, continuous batching, **prefix caching**, FP8 KV, **EAGLE-2 speculative decoding**, prefill/decode disaggregation, LoRA multi-tenant.

ROI mesuré (empilable) :

- Quantisation INT4 → **×3–4 moins cher**
- Continuous batching → **×2–4 de throughput**
- Speculative decoding → **×1,5–2,5 de latence**
- **Prefix/prompt caching → −50 à −80 %** sur les préfixes répétés (system prompt, multi-tours)
- Nouveautés 2026 : **RefineKV** (compression KV query-adaptive, ×7,6 d'attention), **FrontierReplay** (prefix caching sans split, −16 à −89 % TTFT).

*Lecture :* c'est la réponse directe à la préoccupation « tokens/coût/latence » de JC. Le harnais Dobby (multi-tours, prompts répétés) est un cas idéal pour le prefix caching — un gain de 50–80 % sans changer de modèle.

---

## 5. Silicium — changer le hardware

- **Groq LPU** : ~0,05–0,27 $/M tokens, ~750 tok/s. **Cerebras WSE-3** (wafer-scale) : ~2 100–2 500 tok/s, ~0,10 $/M.
- **Taalas HC1** (model-on-silicon ASIC) : **~17 000 tok/s, ~0,0075 $/M tokens**, 2,5 kW — le plus extrême.
- **Etched Sohu** : ASIC transformer-only, « coût/token le plus bas si le Transformer reste dominant 5 ans ».
- Compression du marché : **1–3 $/M (début 2024) → 0,10–0,50 $/M (début 2026)**, soit **×5–10**. OpenAI a engagé 20 G$ chez Cerebras, NVIDIA a racheté Groq (20 G$).
- **Ce qui bloque :** plafond de catalogue — Groq/Cerebras ne servent ni GPT/Claude/Gemini ni DeepSeek/multimodal ; flexibilité sacrifiée ; le gain de throughput est en partie capté en marge vendeur.

*Lecture :* pertinence indirecte pour JC (API cloud, pas local). Mais c'est un **indicateur de bascule** : quand le serving spécialisé capte les flagships open-weight, la guerre du prix s'accélère pour tout le monde.

---

## 6. Test-time — penser moins cher (le levier sous-exploité)

- Les modèles de raisonnement dépensent **50–500× plus de compute** par requête (10 000–50 000 tokens de chaîne interne). Coût par requête ~0,10–0,25 $ sur H100.
- MAIS : **l'allocation compute-optimale** permet à un petit modèle + stratégie d'inférence de **battre un modèle 14× plus gros** à budget égal.
- **Budgets adaptatifs par difficulté → ×2–4 moins cher**, sans perte de précision.
- **« Overthinking »** : au-delà d'un seuil, les tokens de raisonnement supplémentaires font parfois **abandonner une réponse juste**. Les règles d'arrêt par difficulté deviennent une exigence, pas un luxe.
- Trajectoire : coût/token **÷ ~280** entre 2022 et 2024 (Stanford HAI) ; Gartner projette **>90 % de baisse** du coût d'inférence d'un modèle 1T d'ici 2030.

*Lecture :* c'est le levier le plus pertinent pour **routage intelligent** : ne pas payer le raisonnement long sur les tâches simples. À intégrer dans le harnais Dobby (choix du modèle + budget par type de charge).

---

## 7. Impact PKA

- **Actionnable maintenant :** prefix caching + quantisation dans le serving ; choix de **distillats mid-size** pour le M1 ; **budgets de raisonnement adaptatifs** dans le routage.
- **À surveiller (6–18 mois) :** silicium ternaire (BitNet) ; ASIC dédiés aux flagships open-weight ; hybrides SSM matures en serving.
- **Ne pas faire :** adopter un ASIC propriétaire (verrou catalogue) ; parier sur le pur linéaire (long-contexte fragile) avant maturité.
- **Récurrence :** ce thème est le fil rouge de `USER.md` (local-first, insight 31 « réduire tokens/coût/latence »). Fiche à mettre à jour à chaque sortie majeure d'un de ces 6 leviers.

---

*Fiche rédigée par Dobby 🦉 — à compléter quand l'un des 6 leviers franchit une étape (ex. premier chip ternaire, ASIC sur flagship open-weight, distillation d'un raisonneur frontier en ≤8B).*
