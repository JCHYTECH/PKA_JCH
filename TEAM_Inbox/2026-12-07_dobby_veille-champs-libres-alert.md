# Veille champs libres IA — alerte matérielle (2026-12-07)

> **Date :** 2026-12-07 · **Auteur :** Dobby 🦉 · **Type :** veille hebdo champs libres
> **Réf. :** `TEAM_Inbox/2026-12-06_dobby_cartographie-leviers-efficacite.md`
> **Objet :** deux événements matériels détectés (1 M&A silicium + 1 levée test-time compute), corrigeant deux trous de la cartographie du 06-12.

---

## Champ 1 — Silicium ternaire / MatMul-free

### M&A : AMD acquiert Taalas (~2,9 G$)
- **Événement :** AMD a signé un accord définitif le **6 août 2026** pour racheter **Taalas** (Toronto), startup de silicium d'inférence « model-on-silicon » (poids gravés dans le silicium ; HC1 = Llama 3.1 8B, ~17 000 tok/s).
- **Prix :** ~**2,9 G$** (dont jusqu'à ~1,4 G$ conditionnels), divulgué dans le **10-Q d'AMD du 4 nov. 2026**.
- **Statut :** non clôturé début déc. 2026 ; clôture attendue fin 2026, sous réserve d'approbation réglementaire.
- **Correction cartographie :** la fiche du 06-12 listait Taalas encore indépendant (« bet à risque »). C'est la **3e acquisition IA d'AMD en 9 mois** (après MK1 nov. 2025 et Mext juin 2026) — la consolidation du segment silicium s'accélère.
- **Nuance champ libre :** Taalas n'est **pas** ternaire (arithmétique standard, un modèle par puce). Le **silicium nativement ternaire reste sans première livraison à l'échelle** : le trou pointé dans la cartographie demeure ouvert.

### Seule preuve de ternaire sur silicium à date
- **TernaryCore** (open-source, licence CERN-OHL-S) : bring-up FPGA vérifié sur Arty A7 le **25 juil. 2026** (projection 768→768, 3,67× vs soft-CPU, 0 tranche DSP). Preuve de concept, pas un produit financé. → le « champion » ternaire reste à désigner.

### Signal faible, non confirmé
- **BitEnergy AI** : signal « shutdown » (site inaccessible depuis le 27 oct. 2026) via un seul agrégateur (StartupSeeker), en contradiction avec Dealroom/Crunchbase (toujours actif, seed 1,1 M$). **À confirmer** avant de l'acter.

---

## Champ 2 — Budget de raisonnement / test-time compute

### Levée : Adaption (Sara Hooker + Sudip Roy), menée par Emergence Capital
- **Événement :** **Adaption** — co-fondée par **Sara Hooker** (ex-Google DeepMind, ex-VP Research Cohere for AI) et **Sudip Roy** — premier pari venture explicitement bâti sur la thèse « **les retours viennent du test-time compute, des données adaptatives et des interactions réelles, pas de la taille du modèle** » (citation Hooker, entretien Emergence Capital).
- **Produit :** **Adaptive Data** — relier la donnée historique d'entreprise aux systèmes IA, en training ou en inference. Leur discours technique pointe explicitement le **compute adaptatif** (dépenser plus sur les exemples incertains) et l'**inférence décentralisée** sur petits appareils.
- **Financement :** tour mené par **Emergence Capital** (entretien officiel publié le **11 nov. 2026**) ; participation **Mozilla Ventures** évoquée en sources secondaires (montant ~50 M$ seed à confirmer).
- **Nuance champ libre :** Adaption vend du **compute/data adaptatifs**, pas encore un « budget de raisonnement » clé en main (arrêt précoce + budget par difficulté industrialisés). Le **produit « reasoning budget » pur reste à créer** — mais la thèse de Hooker valide la direction du routage du harnais Dobby.

---

## Impact PKA

- **Local-first M1 :** pas d'action directe. Taalas→AMD est un pari « un modèle par puce » (verrou catalogue) — exactement le piège à éviter pointé dans la cartographie. Le local-first M1 reste sur open-weight + quantisation/ternaire CPU/ANE.
- **Harnais Dobby :** la thèse d'Adaption confirme le signal le plus actionnable de la cartographie : **router le budget de raisonnement par difficulté** (ne pas payer le raisonnement long sur les tâches simples). À garder comme référence produit pour le routage du harnais.
- **À surveiller (prochain cycle) :** clôture effective AMD-Taalas (fin 2026) ; confirmation/infirmation du shutdown BitEnergy AI ; tout premier ASIC nativement ternaire.

---

## Sources

- **Taalas→AMD :** MarketScreener — https://www.marketscreener.com/news/advanced-micro-devices-inc-agreed-to-acquire-taalas-inc-ce7f50d2d189f32d ; Spheron — https://www.spheron.network/blog/amd-taalas-acquisition-model-specific-ai ; communiqué AMD du 06/08/2026 (réf. via presse : Reuters, The Register).
- **TernaryCore :** https://github.com/shepherdscientific/ternarycore (README, bring-up 25/07/2026).
- **BitEnergy AI (signal faible) :** https://startup-seeker.com/company/bitenergy~ai
- **Adaption :** https://www.emcap.com/thoughts/owning-intelligence-not-renting-it-adaption-sara-hooker-sudip-roy (Emergence Capital, 11/11/2026).
