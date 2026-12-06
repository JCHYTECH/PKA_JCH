# Cartographie marché — les sociétés qui travaillent sur les 6 leviers d'efficacité coût/puissance

> **Date :** 2026-12-06 · **Auteur :** Dobby 🦉 · **Type :** audit marché (veille)
> **Objet :** identifier les sociétés actives sur chaque levier de la fiche `2026-12-06_dobby_veille-efficacite-cout-puissance.md`.
> **Sources :** Tavily, cea.ng, andrew.ooo, Refolk, labo-llm, vlsi.kr, startupfundraising, yahoo finance, cbinsights, pitchbook, arcee.ai, eliteai.tools, zylos.ai, emergentmind.

---

## 1. Serving / plates-formes d'inférence

> Le levier au ROI le plus immédiat. Se scinde en **frameworks open-source** et **plates-formes hébergées**.

**Frameworks open-source :**
- **vLLM** (UC Berkeley) — le standard de fait (PagedAttention, continuous batching, prefix caching).
- **SGLang** (Stanford) — RadixAttention, le challenger rapide.
- **TensorRT-LLM** (NVIDIA), **LMDeploy** (Shanghai AI Lab).

**Plates-formes hébergées (valo 2026) :**
- **Fireworks AI** — 17,5 G$ (juil. 2026), >40 T tokens/jour, moteur FireAttention (« 4× moins de latence que vLLM »), quantisation FP8/FP4 agressive. *Le speed specialist.*
- **Together AI** — 8,3 G$, catalogue open-weight large, recherche speculative decoding + FlashAttention, 50–70 % moins cher que Replicate.
- **Baseten** — 13 G$ post-Série F, **partenaire open-model d'OpenAI depuis le 29/09/2026**, bring-your-own-model + entreprise.
- **Modal** — 1,1 G$, serverless code-first. **Anyscale** — Ray. **Replicate / DeepInfra** — marketplaces API.

*Signal :* le marché n'est plus la location de GPU brute ; il se bifurque silicium custom ↔ plate-forme GPU ↔ marketplace.

---

## 2. MatMul-free / ternaire (BitNet b1.58)

> Le levier le plus radical, encore sans hardware dédié à l'échelle.

- **Microsoft Research** — l'origine : BitNet b1.58 + runtime `bitnet.cpp`. Seul le modèle 2B est public début 2026.
- **Cactus Compute** — modèle « Needle » 2-bit tool-calling (8–29 Mo), trending GitHub.
- **BitNetMCU** (open-source) — inférence ternaire sur microcontrôleurs RISC-V (CH32V003, ESP32-S3).
- **Communauté** — intégrations `bitnet.cpp` → Ollama / llama.cpp en cours.

*Signal :* **personne ne livre encore de silicium nativement ternaire à grande échelle.** C'est le champ libre : le premier à sortir un accélérateur ternaire capte le segment edge/local. À surveiller de près.

---

## 3. Silicium dédié / ASIC

> Le segment le plus capitalisé (top-20 ≈ 21 G$ cumulés). Concentration forte : le top-4 (Cerebras, Groq, Tenstorrent, SambaNova) = ~50 % du total.

**Livrés et en production :**
- **Cerebras** — wafer-scale WSE-3 (~2 500 tok/s), **IPO mai 2026**, en prod chez AWS + OpenAI (engagement 20 G$). Le seul avec des comptes audités.
- **SambaNova** — RDU dataflow, ~2,48 G$ levés ; **Intel a signé une term sheet pour l'acquérir**.
- **Groq** — LPU, **racheté par NVIDIA (déc. 2025)** — plus un challenger indépendant.

**Bet à risque :**
- **Etched** — ASIC transformer-only « Sohu » : ~1,8 G$ levés mais **zéro livraison client externe**.
- **Taalas** — model-on-silicon (HC1, Llama 3.1 8B) : ~17 000 tok/s, ~0,0075 $/M, mais mono-modèle.
- **d-Matrix** — a adopté NVLink Fusion (sept. 2026), joue *avec* NVIDIA.

**Autres :** **Tenstorrent** (RISC-V, stack open-source, 1,5 G$ oct. 2026, Jim Keller), **MatX**, **Positron**, **Rain AI**, **Fractile** (UK), **FuriosaAI** (Corée, ~866 M$), **Rebellions** (Corée, ~850 M$, fusion Sapeon), **Lightmatter** (interconnect photonique, ~4,4 G$), **Untether AI**, **DEEPX**, **Rivos**, **Graphcore/Celestial AI** (rachetés).

**Hyperscalers :** Google **TPU v6/v7**, AWS **Trainium 2/3 + Inferentia 3**, Microsoft **Maia**, Meta **MTIA** — 30–50 % des charges internes.

*Signal :* **le M&A s'accélère** (Groq→NVIDIA, SambaNova→Intel, SqueezeBits→Rebellions, Neural Magic→Red Hat). CUDA reste la barrière : les gagnants sont ceux qui rendent le déplacement d'un modèle trivial.

---

## 4. Distillation / petits modèles efficaces

> Le levier « petit modèle, grosse tête » — le plus pertinent pour le local-first de JC.

- **DeepSeek** — R1 (671B) → distillats Qwen 1,5B/7B/8B (la référence).
- **Arcee AI** (SF) — **DistillKit** (outil open-source de distillation), Virtuoso-Lite/Medium-v2 (distillés DeepSeek-V3), Arcee-Maestro-7B, Arcee-Blitz (24B). Le spécialiste SLM.
- **Databricks** (Mosaic) — pousse la distillation comme levier de compétition.
- **Lamini** — plate-forme LLM (memory tuning).
- **Moonshot / Alibaba Qwen / Zhipu** — publient leurs familles distillées.

*Signal :* la distillation est devenue le canal standard pour hériter du raisonnement sans le coût. C'est la filière à suivre pour les **distillats mid-size (7–32B)** du M1.

---

## 5. Précision / quantisation

> Le gain « gratuit » le plus sûr, déjà en production.

- **NVIDIA** — NVFP4, TensorRT, **Quartet** (entraînement FP4 natif), Blackwell.
- **AMD** — MI355X MXFP4, outillage **Quark** (précision mixte par couche).
- **Qualcomm** — **GPTVQ** (vector quantization), contributeur du standard MX.
- **OCP (MX spec)** — consortium : AMD, Arm, Intel, Meta, Microsoft, NVIDIA, Qualcomm.
- **Neural Magic** — (racheté par Red Hat) sparsification/quantisation.
- **SqueezeBits** — toolkit OwLite (Séoul), **racheté par Rebellions (juin 2026)**.
- **Hugging Face** — Optimum/transformers.

*Signal :* la consolidation est en cours (Neural Magic→Red Hat, SqueezeBits→Rebellions) ; le standard **MX (OCP)** s'impose comme le format commun de basse précision.

---

## 6. Test-time compute / budgets de raisonnement

> Le levier le moins « industrialisé » : encore un terrain de labs + recherche, pas de startup dédiée.

- **OpenAI** — reasoning models, allocation adaptative, Deep Research (budgets par workflow).
- **Anthropic** — extended thinking.
- **Google DeepMind** — Gemini thinking modes ; travaux fondateurs de Snell et al. (compute-optimal).
- **DeepSeek / Alibaba / Moonshot** — chaînes de pensée + budget forcing.
- **Recherche active (2026) :** allocation adaptative par optimisation contrainte, **CaTS** (arrêt précoce des requêtes faciles), **Best-of-Majority**, **RD-VLA** (raisonnement récurrent à mémoire O(1)), « When More Thinking Hurts » (sur-pensée).

*Signal :* **personne ne vend encore « le budget de raisonnement » comme produit.** C'est une opportunité ouverte — et le levier le plus directement intégrable au **routage du harnais Dobby** (ne pas payer le raisonnement long sur les tâches simples).

---

## Synthèse — qui tient quoi, et les trous

- **Serving** : marché mûr et concurrentiel (Fireworks/Together/Baseten/Modal + vLLM/SGLang).
- **Silicium** : très capitalisé, en pleine consolidation M&A, mais peu de sorties rentables (sauf Cerebras).
- **Ternaire/MatMul-free** : **trou** — personne ne livre de hardware natif. Champion à désigner.
- **Test-time** : **trou** — pas de startup produit. Terrain des labs.
- **Distillation + quantisation** : filières ouvertes, très actionnables pour le local-first.

**Deux « champs libres » à surveiller** : le **silicium ternaire** (levier 2) et le **routage par budget de raisonnement** (levier 6). Ce sont les deux endroits où un acteur (ou le harnais Dobby) peut encore créer l'avantage.

---

## Impact PKA

- **Actionnable via les plates-formes** : Fireworks/Together/Baseten pour servir des distillats open-weight à coût réduit ; vLLM/SGLang en self-host pour le prefix caching.
- **Actionnable en local** : suivre **Arcee** (distillats), **bitnet.cpp/Ollama** (ternaire), **Qualcomm GPTVQ / MX** (quantisation) pour le M1.
- **À ne pas faire** : s'adosser à un ASIC propriétaire (verrou catalogue) ; parier sur Etched (zéro livraison).
- **Veille ciblée à créer** : les deux « champs libres » (silicium ternaire + budget de raisonnement) méritent une alerte dédiée.

---

*Fiche rédigée par Dobby 🦉 — à mettre à jour à chaque événement de concentration (M&A) ou de première livraison (silicium ternaire, produit test-time).*

---

## Statut boursier (audit 2026-12-06)

**Cotées — pure-play (nouveaux listings 2026) :**
- **Cerebras Systems** — Nasdaq **CBRS** (IPO 14/05/2026, 185 $, ~6,38 G$) — silicium wafer-scale.
- **MiniMax** — HKEX **0100.HK** (IPO 09/01/2026, +109 % jour 1, ~4× depuis) — le labo M4.
- **Z.ai / Zhipu AI** — HKEX **2513.HK** (IPO 08/01/2026) — GLM, distillation/open-weight.

**Cotées — géants (incumbents) :** NVIDIA (NVDA), AMD (AMD), Qualcomm (QCOM), Intel (INTC), Microsoft (MSFT), Alphabet (GOOGL), Meta (META), Amazon (AMZN), IBM (IBM), Arm (ARM), Alibaba (9988.HK/BABA), Tencent (0700.HK), SoftBank (9984.T).

**Privées (non cotées) :** Fireworks, Together, Baseten, Modal, Anyscale, Replicate, DeepInfra, SambaNova, Tenstorrent, Etched, Taalas, d-Matrix, Lightmatter, FuriosaAI, Rebellions, DeepSeek, Moonshot, Arcee, Lamini, **Databricks (~190 G$, pas de S-1)**, OpenAI, Anthropic.

**Non coté et non investissable :** **Huawei** (Ascend) — employés-propriétaires.

## Veille active

- **Automation `veille-champs-libres-ia`** (id `195f67ca-f412-4d81-9b21-3b99d2002fd8`) — hebdo, lundi 09:30 CET — surveille **silicium ternaire** + **budget de raisonnement**, alerte dans `TEAM_Inbox/` si événement matériel. Prochaine exécution : 2026-12-07.
