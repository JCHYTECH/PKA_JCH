---
date: 2026-12-08
project: VETALYX
type: recherche-strategique
status: v1 — synthèse sourcée (4 recherches expertes + cross-check)
owner: Dobby
destinataire: JC — réunion stratégique produits à commercialiser
scope: OEM Europe — santé animale « large spectre » (chiens, chats, NAC)
---

# VETALYX — Produits à commercialiser en OEM européen (santé large spectre)

> **Objet :** identifier des produits disponibles en OEM en Europe, fabriqués par des Européens, destinés au marché vétérinaire chiens/chats/NAC, positionnés « santé à large spectre » sans s'écarter de la stratégie VETALYX.
> **Méthode :** 4 recherches expertes indépendantes (sous-agents `deepseek-v4-flash`) + cross-check Dobby sur les points sensibles. **Aucun chiffre ni nom produit de mémoire : chaque affirmation est sourcée** (URL dans les 4 annexes).
> **Règle de lecture :** `[V]` = vérifié source primaire · `[V-2]` = vérifié source secondaire · `[C]` = à confirmer · `[D]` = cabinets divergents (citer la fourchette) · `[NON TROUVÉ]` = recherche négative explicite.

---

## 1. Verdict Gartner (réponse directe à ta question)

**Non — il n'existe aucune courbe ni rapport Gartner dédié au vétérinaire, au pet tech ou au pet care.**

- **14 requêtes + 10 fetch directs** n'ont trouvé **aucun** Hype Cycle, Magic Quadrant, Market Guide ou Cool Vendor Gartner sur le segment pet/vétérinaire. `[NON TROUVÉ]`
- Le seul objet public qui prétend le contraire est un **post LinkedIn** (« Gartner's *2025 Pet Tech Hype Cycle* Report ») : titre généré par IA, sans identifiant de document, sans analyste, non repris nulle part ailleurs. **À ne pas citer.** `[V]`
- **Preuve structurelle :** `gartner.com/en/industries/animal-health` renvoie **HTTP 404** — Gartner n'a pas de verticale « animal health ». `[V]`
- **Ce qui existe à la place :** des courbes « hôtes » où le pet tech n'apparaîtrait qu'en ligne, jamais en courbe dédiée — *Hype Cycle for IoT (2025)*, *Retail Technologies (2026)*, *Life Science R&D (2026)*, *AI (2025)*. `[V]` (existence) / `[C]` (contenu pet, paywall).
- **Pour la réunion :** s'appuyer sur les **cabinets de market research** (MarketsandMarkets, Grand View, Mordor, Fortune BI, Euromonitor, FEDIAF) dont les chiffres sont ci-dessous. C'est la vraie source de courbes utilisable.

---

## 2. Suggestions de produits (priorisées)

### 🥇 Tier 1 — Cœur de gamme immédiat (tests rapides, OEM européen confirmé)

**2.1 Gamme infectieuse canine/féline — « large spectre infectieux »**
- **Produits :** tests rapides immunochromatographiques — parvovirus, distemper (CDV), coronavirus canin, FeLV/FIV, giardiose, leishmaniose, leptospirose, maladie de Lyme.
- **Fournisseur OEM :** **Fassisi GmbH (Allemagne)** — le seul fabricant européen identifié qui revendique publiquement à la fois un catalogue complet chien/chat/**NAC** et une **OEM de produit fini**. `[V]`
- **Positionnement marketing :** extension naturelle du panel allergie IgE. VETALYX devient **« la marque du diagnostic compagnon de 1ʳᵉ intention »** — un seul fournisseur pour le dépistage infectieux + l'allergologie, au cabinet, en minutes.
- **Potentialité commerciale :** l'immuno/sérologie est la **technologie leader du diagnostic en Europe** `[V-2]` ; les consommables représentent **58 %** du marché POC (modèle récurrent) `[V]` ; le POC croît de **≈10 %/an** (3 cabinets convergents). C'est le segment **le plus accessible** à un distributeur OEM (faible capex, différenciation par le panel).

**2.2 Gamme hormonale / métabolique — récurrence forte**
- **Produits :** progestérone canine, T4, cortisol, CRP, pancréatite (cPL/fPL).
- **Fournisseurs OEM :** Fassisi (catalogue) **ou** CDMO sur cahier des charges — Abingdon Health / SureScreen (UK) si VETALYX veut créer ses propres tests. `[V]`
- **Positionnement :** suivi de reproduction + inflammation, prescriptions renouvelées → **panier annuel récurrent** par clinique, clé du modèle consommables.
- **Potentialité :** les **consommables = 58 %** du POC mondial (SNS) et **58,21 %** du diagnostic Europe (GVR) `[V]` — c'est là que se construit la marge de long terme.

### 🥈 Tier 2 — Extension instruments (moyen terme, marque distributeur)

**2.3 Biochimie point-of-care**
- **Fournisseur OEM :** **BPC BioSed S.r.l. (Italie, groupe BIOLABO)** — analyseurs « Made in Italy », plateformes déjà circulant sous marque vétérinaire **VITROVET / KEYLAB**. `[V]`
- **Positionnement :** « labo de paillasse accessible » — alternative prix aux IDEXX Catalyst/Zoetis.
- **Potentialité :** la biochimie clinique = **23,67 %** des services de diagnostic companion (2024) `[V-2]`, mais **marché mature** (IDEXX leader) → entrée par **prix + consommables**, pas par innovation.

**2.4 Hématologie**
- **Fournisseur OEM :** **Diatron MI Zrt. (Hongrie, groupe STRATEC)** — analyseur vétérinaire **Abacus Vet5**, modèle d'accès au marché par OEM revendiqué. `[V]`
- **Positionnement :** analyseur complet entrée de gamme en marque distributeur.
- **Potentialité :** équipement = capex + SAV, cycle long → **peu adapté à un OEM naissant** ; à considérer seulement en partenariat, pas en priorité.

**2.5 Lecteurs de tests (quantification)**
- **Fournisseur OEM :** **opTricon GmbH (Allemagne)** — « trusted OEM partner », lecteurs optiques pour tests à flux latéral/fluorescence, applications vétérinaires revendiquées. `[V]`
- **Positionnement :** objectiver les tests visuels (passage du qualitatif au semi-quantitatif), différenciation de gamme.

### 🥉 Tier 3 — Diversification prudentielle (compléments, hors diagnostic strict)

**2.6 Compléments santé / dermatologie à large spectre**
- **Fournisseur OEM :** **PLC Nutraceutic (France)** — compléments chiens/chats, marque blanche revendiquée. `[V]`
- **Positionnement :** produit d'appel / extension de panier, cohérent avec le volet « produits maison (compléments dermatologiques) » déjà prévu à l'executive summary.
- **Potentialité :** compléments Europe **259,8 M$ (2024), CAGR 6,4-8 %** `[V-2]` ; très accessible réglementairement (pas de statut DM), marges élevées — mais **hors cœur diagnostic**, donc à ne pas ériger en pivot.

---

## 2bis. Confort de santé — produits & fabricants OEM européens (extension)

### Produits de confort (hors diagnostic, hors médicament — « bien-être large spectre »)

| Segment | Produits types | Fournisseur OEM de référence | Preuve |
|---|---|---|---|
| Articulations / mobilité | glucosamine, chondroïtine, oméga-3 | Naturacare (IT/FR/BE/NL) · cdVet (DE) · PLC Nutraceutic (FR) | `[V]` |
| Digestion | probiotiques, prébiotiques, enzymes | AB7 (FR) · Canina pharma (DE) · Nutriliq (BE) | `[V]` |
| Peau / pelage | oméga-3/6, zinc, biotine | Naturacare · cdVet · NutraPet (DE) | `[V]` |
| Anti-stress / calme | L-théanine, tryptophane, plantes | PLC Nutraceutic (FR) · cdVet (DE) · Nutriliq (BE) | `[V]` |
| Dentaire / urinaire / immunité / vitalité | — | PLC Nutraceutic (FR, 9 axes) · Naturacare (8 axes) | `[V]` |
| Soins topiques / hygiène (oreilles, yeux, coussinets, bucco-dentaire) | — | AB7 (FR) · cdVet (DE) · Candioli (IT) · Dômes Pharma (FR) | `[V]` |
| **NAC** (oiseaux, rongeurs, reptiles) | compléments + soins | Candioli/Vetark (IT/UK) · cdVet (DE) · Canina (DE) · Nutriliq (BE) | `[V]` |

**Positionnement :** « le bien-être large spectre au cabinet » — extension du panier vétérinaire au-delà du diagnostic ; consommables récurrents, marges élevées, **entrée réglementaire plus légère** (aliment complémentaire, pas de statut dispositif/médicament).
**Potentialité :** compléments Europe **259,8 M$ (2024), CAGR 6,4-8 %** `[V-2]` ; Naturacare décrit les compléments animaux comme « *strategic driver* » du secteur santé animale `[V]`.

### Fabricants confort-santé identifiés (15)

- **11 OEM vérifiés sur leur site :** AB7 Group (FR) · Candioli Pharma (IT) · Teknofarma (IT) · Naturacare (IT+FR/BE/NL) · **Nutriliq (BE, Kortrijk)** · PLC Nutraceutic/Floralpina (FR) · cdVet (DE) · Canina pharma (DE) · NutraPet (DE) · Dômes Pharma Manufacturing (FR) · ReaVET (DE).
- **+3 à confirmer :** Andreotti Farmaceutica (IT) · Millpledge Veterinary (UK) · Duepipharma (IT) — **+1 fabricant NAC sans offre OEM publique :** Vetark Products (UK).

**Points durs à assumer en réunion :**
1. **Les marques vétérinaires connues ne sont pas des façonniers** : Vetoquinol, Clément Thékan (= Omega Pharma/Perrigo), MP Labo, Innovet (= Swedencare) sont des **marques**, pas des sous-traitants OEM. Les vrais façonniers sont peu visibles (AB7, Candioli, Teknofarma, Naturacare, Nutriliq, PLC, cdVet…). C'est là que se joue la marge.
2. **Aucun fabricant européen OEM de phéromones** identifié (Adaptil/Feliway = Ceva, Zenidog/Zenifel = Virbac — marques). `[NON TROUVÉ]`
3. **Guichets uniques recommandés** : AB7 (FR, compléments + soins + antiparasitaire, « clés en main ») · cdVet (DE, + NAC) · Naturacare (multi-pays, 8 axes, lancement ≈4 mois) · PLC Nutraceutic (FR, 9 axes, faibles MOQ) · Nutriliq (BE, proximité + NAC oiseaux, ≈6 semaines).

> Grille de **10 questions OEM** (statut réglementaire, exclusivité de formule, non-concurrence, MOQ, preuves d'allégation, traçabilité TSE…) dans l'annexe confort-santé.

---

## 3. Fournisseurs OEM européens identifiés (11)

| # | Fabricant | Pays | Catégorie | OEM | Preuve |
|---|---|---|---|---|---|
| 1 | **Fassisi GmbH** | 🇩🇪 Allemagne | Tests rapides LF chien/chat/NAC | **Confirmé** | `[V]` |
| 2 | **Abingdon Health plc** | 🇬🇧 UK | CDMO lateral flow (dont animal health) | **Confirmé** | `[V]` |
| 3 | **SureScreen Diagnostics** | 🇬🇧 UK | CDMO lateral flow | **Confirmé** (OEM/private label/white label) | `[V]` |
| 4 | **Biopanda Reagents** | 🇬🇧 UK | Tests rapides + ELISA vétérinaires | Fabrication pour tiers (private label non trouvé) | `[V]` |
| 5 | **Coris BioConcept** | 🇧🇪 Belgique | CDMO IVD (gamme vétérinaire non trouvée) | **Confirmé** (CDMO) | `[V]` |
| 6 | **Diatron MI Zrt.** (STRATEC) | 🇭🇺 Hongrie | Hématologie/biochimie (Abacus Vet5) | **Confirmé** | `[V]` |
| 7 | **BPC BioSed** (BIOLABO) | 🇮🇹 Italie | Biochimie/coagulation (VITROVET) | **Confirmé** (rebranding) | `[V]` |
| 8 | **opTricon GmbH** | 🇩🇪 Allemagne | Lecteurs LF/fluorescence | **Confirmé** | `[V]` |
| 9 | **Bio-X Diagnostics** | 🇧🇪 Belgique | ELISA/PCR/IFA vétérinaires | À confirmer (site bloqué) | `[C]` |
| 10 | **PRIMA Lab SA** | 🇨🇭 Suisse | Tests rapides humains + vétérinaires | À confirmer | `[C]` |
| 11 | **PLC Nutraceutic** | 🇫🇷 France | Compléments chiens/chats | À confirmer (marque blanche revendiquée) | `[V]` |

**Point dur à assumer en réunion :** la combinaison « catalogue chien/chat large spectre + OEM de produit fini + fabriqué en Europe » n'est publiquement revendiquée **que par Fassisi**. Tous les autres sont soit CDMO sur cahier des charges (Abingdon, SureScreen, Coris), soit OEM d'instruments (Diatron, BPC BioSed, opTricon). → **Dépendance mono-fournisseur à sécuriser dès le pilote.**

**Hors Europe (à ne pas confondre avec « européen ») :** Biogal (Israël), BioNote/GenBody (Corée), IDEXX/Zoetis/Heska (US), et surtout **Coretests (Chine**, contrairement à une hypothèse « Coretests UK »), Quicking, Laihe, SaberVet, PRISES, Progene (Chine), Vitrosens (Turquie). `[V]`

---

## 4. Cadre marché — les chiffres à retenir

| Indicateur | Chiffre | Source |
|---|---|---|
| Diagnostic vétérinaire mondial | **3,42 Md$ (2024) → 5,36 Md$ (2030), CAGR 7,8 %** | MarketsandMarkets `[V]` |
| Poids de l'Europe | **28,5 %** du marché mondial (2ᵉ région) | Grand View `[V-2]` |
| Diagnostic Europe (produits) | **2,37 Md$ (2024) → 4,51 Md$ (2031), CAGR 9,7 %** | The Insight Partners `[V-2]` |
| POC vétérinaire (segment le plus rapide) | **CAGR 10,1-10,4 %** ; 2,0 à 5,7 Md$ monde | FMI/GVR/SNS `[V]/[D]` |
| Santé animale Europe | **18,0 Md$ (2025)** | GlobeNewswire `[V-2]` |
| Pet care mondial | **197,6 Md$ (2024), +5,9 %** | Euromonitor `[V-2]` |
| Population animale Europe | **299 M** d'animaux · **139 M** foyers · **49 %** des foyers | FEDIAF 2025 `[V]` |
| Chiens / chats Europe | **89,6 M** chiens / **108 M** chats | FEDIAF 2025 `[V-2]` |
| Vétérinaires en Europe | **328 494** (+6 % depuis 2018) | FVE `[V-2]` |

**Concurrents (CA 2024) :** Zoetis **9,256 Md$** · Boehringer Ingelheim Animal Health **4 749 M€** · IDEXX **≈3,90 Md$** · Ceva **1,77 Md€**. `[V]/[V-2]` — IDEXX ≈ **la moitié du marché mondial du diagnostic** (à formuler ainsi, pas « 60 % »).

**Priorité pays :** Allemagne = **P1 volume** (1ᵉʳ marché diagnostic EU) · France = **P1 distribution** (5 centrales = 90 % des praticiens, 7 226 établissements) · Italie = **P2 différenciation NAC** (12,88 M d'oiseaux, 1ᵉʳ d'Europe) · Espagne = **P2 croissance** · Belgique = **P0 tête de pont réglementaire** (AFMPS/FAMHP).

---

## 5. Cadre réglementaire — les 2 verrous OEM à connaître

1. **Il n'existe pas de « produit de santé vétérinaire » générique mais 5 paniers juridiques** : médicament vétérinaire (règlement UE 2019/6), aliment/additif (767/2009 + 1831/2003), biocide (528/2012), **dispositif — sans aucun cadre UE** (le MDR 2017/745 et l'IVDR 2017/746 sont limités à l'**humain**), et droit commun GPSR. `[V]`
2. **La qualification dépend de la présentation/allégation plus que de la formule** → le positionnement « santé à large spectre » est **structurellement risqué** : une allégation thérapeutique bascule le produit dans le médicament. `[V]`
3. **Verrou OEM médicament :** l'art. 21 (lettre d'accès pour un private label) combiné à l'art. 5(4) (titulaire d'AMM établi dans l'UE) — et l'**exemption NAC de l'art. 5(6) n'est pas opérationnelle en Belgique** (« National regulation pending », tableau CMDv 16/10/2025). `[V]`
4. **Conséquence pratique :** la voie la moins risquée pour VETALYX est le **dispositif de diagnostic vétérinaire** (tests rapides) — non harmonisé UE, marquage CE en auto-déclaration de fait par les fabricants, mais à **faire valider par un conseil réglementaire avant toute allégation**. Les **compléments** passent par le droit de l'alimentation animale (pas d'allégation santé sans justification).

> La checklist détaillée de 40 points bloquants/à documenter est dans l'annexe réglementaire.

---

## 6. Garde-fous réunion — ce qu'il ne faut PAS affirmer

| À ne pas dire | Pourquoi | Formulation correcte |
|---|---|---|
| « Le marché du diagnostic vétérinaire pèse 17 Md$ » | Édition 2022 obsolète, périmètre flou | « ≈ 3,4 Md$ en 2024, +7,8 %/an (MarketsandMarkets) » |
| « Le POC pèse 5,7 Md$ » | Trois mesures : 2,0 / 4,6 / 5,7 Md$ | « de l'ordre de 2 à 5 Md$ selon périmètre, +10 %/an » |
| « IDEXX détient 60 % du marché » | Chiffre de blog, valable Am. du Nord | « IDEXX ≈ la moitié du marché mondial » |
| « Le test IgE diagnostique l'allergie alimentaire » | Contredit par la littérature clinique | « carte de sensibilisation allergénique pour appuyer la conduite clinique » |
| « Le marché du diagnostic NAC pèse X M€ » | Aucune source publique | « segment non dimensionné publiquement ; CAGR le plus élevé du companion (9,86 %, GVR) » |
| « Une courbe Gartner existe pour le pet » | Aucun rapport Gartner dédié n'existe | « pas de courbe Gartner dédiée ; chiffres Market Research (cabinets) » |

---

## 7. Recommandations

1. **Ouvrir le sourcing avec Fassisi GmbH** (Allemagne) comme fournisseur OEM de référence des tests rapides, et **désamorcer la dépendance mono-fournisseur** en qualifiant en parallèle un CDMO (Abingdon Health / SureScreen) pour un test maison différenciant (ex. progestérone ou CRP).
2. **Construire la gamme Tier 1 avant tout instrument** : le couple « infectieux + hormonal » est le seul aligné sur la stratégie VETALYX (diagnostic compagnon large spectre, consommables récurrents) **et** sur l'exigence « fabriqué en Europe + OEM confirmé ».
3. **Trancher la qualification réglementaire de chaque produit avant de le référencer** (dispositif vs médicament vs complément) — le positionnement « large spectre » doit être tenu par le **panel**, pas par des allégations santé.
4. **Ne pas intégrer l'assurance animaux ni le monitoring B2C au plan à 3 ans** (drivers différés ou hors modèle).
5. **Confort-santé : démarrer le pilote compléments par un façonnier français ou belge** (PLC Nutraceutic FR — 9 axes, faibles MOQ — ou Nutriliq BE — proximité + NAC), puis élargir au NAC via cdVet (DE) / Candioli (IT). Exiger l'exclusivité de formule et la non-concurrence dès le contrat.

## 8. Annexes (recherches complètes, sources URL)

1. `TEAM_Inbox/2026-12-08_vetalyx-oem-fabricants-europeens.md` — 11 fabricants UE + 12 hors Europe, fiches sourcées.
2. `TEAM_Inbox/2026-12-08_vetalyx-gartner-pet-tech.md` — verdict Gartner détaillé (14 requêtes, preuve 404).
3. `TEAM_Inbox/2026-12-08_vetalyx-marche-potentiel.md` — 45 sources, tags de fiabilité, concurrentiel, pays.
4. `TEAM_Inbox/2026-12-08_vetalyx-reglementaire-oem.md` — 5 paniers juridiques, verrous art. 21/5(4)/5(6), checklist 40 points.
5. `TEAM_Inbox/2026-12-08_vetalyx-oem-confort-sante.md` — 15 fabricants confort-santé, fiches sourcées, grille de 10 questions OEM.

*Document de synthèse. Ne remplace ni une due diligence fournisseur, ni un avis réglementaire, ni l'achat de rapports de marché pour les données par pays.*
