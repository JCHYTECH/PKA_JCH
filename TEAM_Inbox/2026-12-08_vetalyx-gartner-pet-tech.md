# VETALYX — Veille analystes : existe-t-il des courbes / rapports Gartner « pet tech » ?

**Date** : 2026-12-08 · **Auteur** : analyste de recherche (sous-agent `explorer`) · **Destinataire** : JCH / réunion stratégique VETALYX
**Périmètre** : diagnostics vétérinaires chiens/chats/NAC, Europe
**Méthode** : 14 requêtes `web_search` (dont les 8 imposées), 10 `fetch_url` directs sur `gartner.com` et sur les sites d'analystes, 1 vérification croisée sur une source de sécurité primaire (Securelist/Kaspersky). Toutes les URLs citées ont été ouvertes ou vues en résultat de recherche le 2026-12-08.

**Niveaux de preuve utilisés dans tout le document :**
- **[DOCUMENTÉ]** = source primaire consultée (page Gartner, page éditeur d'étude, communiqué, PDF).
- **[À CONFIRMER]** = information plausible, reprise par un tiers, mais non recoupée sur la source primaire (paywall, 403, citation indirecte).
- **[NON TROUVÉ]** = recherche négative explicite après requêtes ciblées (absence de preuve ≠ preuve d'absence — voir §9).

---

## 0. Verdict en 60 secondes

1. **Aucun Hype Cycle, Magic Quadrant, Market Guide ou Cool Vendor Gartner dédié au vétérinaire, au pet tech ou au pet care n'a été trouvé.** L'hypothèse de départ est **confirmée** : Gartner ne publie pas de courbe sectorielle « animaux de compagnie ». **[NON TROUVÉ, 14 requêtes]**
2. **Le seul objet public qui prétend le contraire est un post LinkedIn** (« Gartner's *2025 Pet Tech Hype Cycle* Report ») : post d'un particulier, sans identifiant de document Gartner, sans lien vers gartner.com, dont le titre est explicitement généré par l'IA de LinkedIn. Il mélange un vrai travail de Kaspersky (2018) avec une attribution Gartner invérifiable. **À ne pas citer en réunion.** **[DOCUMENTÉ — §2]**
3. **Ce que Gartner publie réellement** : ~130 Hype Cycles/an, organisés par fonction IT, par industrie « enterprise » et par marché technologique (IoT 2025, Retail Technologies 2026, Life Science R&D 2026, Intelligent Health 2025, IA 2025…). Un pet tech n'y apparaîtrait qu'au mieux comme **ligne d'une courbe IoT / retail / consumer goods**, jamais comme courbe dédiée. **[DOCUMENTÉ §3]**
4. **Raison structurelle** : Gartner vend à des CIO/DSI d'organisations à fort budget IT. Une clinique vétérinaire est une TPE/PME ; Gartner n'a **pas de verticale « animal health »** (`gartner.com/en/industries/animal-health` → **HTTP 404**). **[DOCUMENTÉ §3.3]**
5. **Ce qui existe à la place, et qui est solide** : les cabinets de *market research* (MarketsandMarkets, Grand View, Mordor, Fortune BI, IMARC…). Chiffres sourcés au §5. **Attention : les périmètres et les montants divergent d'un facteur 1 à 5** — c'est le vrai piège de la réunion, pas l'absence de Gartner.

---

## 1. Les 8 requêtes imposées : résultat brut

| # | Requête | Ce qui remonte réellement | Verdict |
|---|---|---|---|
| 1 | `"Gartner Hype Cycle" pet` | 1 post LinkedIn (§2) + pages génériques expliquant la méthode + `gartner.de` (méthode). **Aucun document Gartner sur le pet.** | [NON TROUVÉ] |
| 2 | `"Gartner Hype Cycle" veterinary` | 1 article académique qui **cite la méthodologie** Hype Cycle pour situer l'IA vétérinaire (pas une courbe Gartner vétérinaire) + « Hype Cycle for Life Science R&D, 2026 » (doc Gartner réel, non-vétérinaire). | [NON TROUVÉ] (mention rhétorique seulement) |
| 3 | `"Gartner Magic Quadrant" veterinary` | Uniquement des MQ d'autres marchés (ex. IDV/Incode) + définitions du MQ. **Aucun MQ vétérinaire.** | [NON TROUVÉ] |
| 4 | `Gartner "pet tech" report` | Le post LinkedIn §2 + **études de marché non-Gartner** (Research and Markets, Mordor, GVR, World Pet Association). | [NON TROUVÉ] côté Gartner |
| 5 | `Gartner "animal health" industry report` | Aucun rapport Gartner animal health. Remontent : WittKieffer, Fortune BI, un profil d'analyste Gartner (Laura Craft, *Healthcare Industry*) sans lien animal health. | [NON TROUVÉ] |
| 6 | `"Gartner" "connected pet"` | Aucun résultat pertinent. | [NON TROUVÉ] |
| 7 | `"Gartner" "pet care"` | Aucun résultat pertinent (seul hit : une homonyme, Suzana Gartner, avocate). | [NON TROUVÉ] |
| 8 | `"Gartner" "companion animal"` | Aucun résultat pertinent. Une revue systématique MDPI (Animals, 2026) sur l'IA en soins des animaux de compagnie — pas Gartner. | [NON TROUVÉ] |

**Requêtes de contrôle supplémentaires** (toutes négatives côté Gartner) :
- `site:gartner.com "pet tech" OR "pet technology" OR "companion animal"` → uniquement du bruit (blog supply chain Hill's Pet Nutrition, Peer Community « pet peeve », comparateurs logiciels). **Aucun document de recherche pet.**
- `"Hype Cycle for Pet" OR "Pet Tech Hype Cycle" gartner.com documents` → le post LinkedIn §2 + pages méthode. Rien sur gartner.com.
- `"Gartner" "Market Guide" OR "Hype Cycle" "animal health" OR "veterinary" 2025 2026` → que des Hype Cycles santé/life-science, aucun vétérinaire.
- `Gartner 宠物科技 技术成熟度曲线 报告` (en chinois, pour capter une éventuelle déclinaison Asie) → uniquement des explications génériques de la méthode.
- `IDEXX OR Zoetis "Gartner" cited report digital` → **aucune citation de Gartner par IDEXX ou Zoetis** (voir §3.4).

---

## 2. Le cas « Gartner 2025 Pet Tech Hype Cycle » — analyse forensique

**Source unique** : post LinkedIn d'« Andy Liu », *Gartner's 2025 Pet Tech Hype Cycle Report: Challenges Ahead*, ≈1 an, 4 983 abonnés. **[S1]**

**Texte récupéré (extraits) :**

> « Gartner's "2025 Pet Tech Hype Cycle" Report Summary — According to Gartner's 2025 Pet Tech Hype Cycle report, the smart pet products industry is currently transitioning from the Technology Trigger phase to the Peak of Inflated Expectations. The report highlights several core challenges: 1. Insufficient Edge Computing Capabilities … The PetPace health monitoring collar demonstrates only 68% accuracy in AI-driven behavior recognition … 2. Data Fragmentation … FitBark's activity data cannot be read by the Pawfit health monitoring mat … 3. Network Security Vulnerabilities … Kaspersky Lab discovered that the Nuzzle Pet Tracker has a firmware update validation flaw, allowing malicious code injection via OTA. »

### 2.1 Pourquoi ce post n'est pas une source citable

| Indice | Constat | Portée |
|---|---|---|
| Aucun identifiant de document | Pas de `gartner.com/en/documents/XXXXXXX`, pas de référence `G00XXXXXX` | Un vrai Hype Cycle Gartner est toujours identifié par un ID de document et des analystes nommés (§3.2) |
| Titre généré par IA | LinkedIn affiche littéralement : « This title was summarized by AI from the post below » | Le titre « Gartner's 2025 Pet Tech Hype Cycle » **n'est pas de l'auteur** : il est fabriqué par le résumeur automatique de LinkedIn |
| Aucun analyste nommé | Les vrais Hype Cycles nomment 2 à 6 analystes | Incompatible avec la production Gartner |
| Aucun lien vers gartner.com | Le post ne renvoie vers aucune page de document | Un rapport réel est au minimum localisable par son ID public |
| Aucune reprise | 14 requêtes, y compris en chinois et sur `site:gartner.com` → **zéro** corroboration presse / fournisseur / agence | Un Hype Cycle réel génère systématiquement des communiqués « named in Gartner Hype Cycle » (§3.4) |
| Détails « trop précis » | « 68 % accuracy », « FitBark illisible par un tapis Pawfit », « faille Nuzzle » | Mélange de faits réels et d'inventions — signature d'un contenu génératif |

### 2.2 Ce qui est vrai dans ce post (vérifié indépendamment)

- **La faille Nuzzle est réelle** : Securelist/Kaspersky, *I know where your pet is* — le contrôle d'intégrité du firmware du collier Nuzzle était contournable (il suffisait de modifier le checksum CRC16 du fichier `.DAT`), plus absence de vérification du certificat serveur dans l'app Android ; **CVE-2018-7042 à CVE-2018-7045**. **[DOCUMENTÉ — S2]** Kaspersky a aussi publié des travaux sur les distributeurs automatiques (Dogness). **[DOCUMENTÉ — S3]**
- **PetPace, FitBark, Whistle, Tractive, Sure Petcare** sont bien des acteurs réels du pet tech (listés par Grand View Research). **[DOCUMENTÉ — S4]**
- **La formulation « Technology Trigger → Peak of Inflated Expectations »** est du vocabulaire Gartner correct… ce qui la rend d'autant plus crédible à un lecteur non averti.

### 2.3 Conclusion sur ce point

> **NON TROUVÉ (et non crédible)** : il n'existe **aucune preuve** de l'existence d'un rapport Gartner intitulé *Pet Tech Hype Cycle*. Le contenu du post est une **reconstruction générative** qui emprunte (a) la méthodologie Gartner, (b) des acteurs réels, (c) une recherche Kaspersky de 2018. **Ne jamais citer ce post comme source Gartner devant un partenaire, un investisseur ou un régulateur.**

---

## 3. Ce que Gartner publie réellement (catalogue vérifié)

### 3.1 Volume et logique de production

Gartner indique publier **plus de 130 Hype Cycles par an**, couvrant ~1 900 innovations, « par industrie, fonction, région et segment technologique ». **[DOCUMENTÉ — S5]** Les Hype Cycles sont des documents **payants, nominatifs, non redistribuables** ; leur existence publique se prouve donc via la page `gartner.com/en/documents/<id>` ou via les communiqués des fournisseurs qui y sont cités.

### 3.2 Hype Cycles réels vérifiés (échantillon, avec IDs)

| Document | ID / URL | Date | Statut |
|---|---|---|---|
| Hype Cycle for Life Science R&D, 2026 | `gartner.com/en/documents/7994037` | 2026 | **[DOCUMENTÉ]** page ouverte, HTTP 200 |
| Hype Cycle for Retail Technologies, 2026 | `gartner.com/en/documents/8076165` | Publié 30 juin 2026 | **[DOCUMENTÉ]** |
| Hype Cycle for IoT, 2025 | `gartner.com/en/documents/6772334` | 25 juillet 2025 (K. Chao, A. Velosa, P. Arriandiaga, S. Kim, E. Berthelsen) | **[DOCUMENTÉ]** |
| Hype Cycle for Intelligent Health, 2025 | `gartner.com/en/documents/6620502` | 2025 | **[DOCUMENTÉ]** |
| Hype Cycle for Artificial Intelligence, 2025 | communiqué BusinessWire du 08/08/2025 | Août 2025 | **[DOCUMENTÉ — S6]** |
| Hype Cycle for Real-Time Health System Technologies, 2026 | attribution complète (G. Pessin, B. Runyon, 19 mai 2026) | Mai 2026 | **[DOCUMENTÉ — S7]** |
| Hype Cycle for Consumer Goods, 2026 | cité par un éditeur tiers (E. Eichhorn, A. Saxena, 29 juin 2026) | Juin 2026 | **[À CONFIRMER]** (citation fournisseur) |
| Hype Cycle for Healthcare Providers | cité dans un communiqué de 2022 | 2022 | **[À CONFIRMER]** |

**Aucun de ces documents n'est vétérinaire.** Le plus proche serait « Life Science R&D » ou « Intelligent Health » — mais ces courbes traitent de pharma/biotech/santé humaine, pas de cliniques vétérinaires ni de diagnostics animaux.

### 3.3 Preuve négative structurelle

- `https://www.gartner.com/en/industries/animal-health` → **HTTP 404** (« We're sorry. We can't seem to find the page you've requested »). **[DOCUMENTÉ — fetch direct]**
- La navigation « By Industry » de gartner.com liste les verticales *enterprise* : Healthcare Providers, Life Sciences, Retail, Banking, Insurance, High Tech, Public Sector… **pas d'Animal Health** ; l'agro n'apparaît que via la supply chain (ex. Hill's Pet Nutrition). **[DOCUMENTÉ — S8]**
- `gartner.com/reviews/market/veterinary-practice-management-software` → **HTTP 403 (challenge Cloudflare)**, donc **non concluant** : je ne peux ni confirmer ni infirmer l'existence d'un marché Peer Insights « veterinary practice management software ». **[À CONFIRMER]** — c'est le seul angle par lequel Gartner pourrait toucher le secteur (Peer Insights est bien plus granulaire que les Hype Cycles).

### 3.4 Test « fournisseurs » : aucun éditeur vétérinaire ne revendique Gartner

Un Hype Cycle Gartner réel laisse toujours une **traîne de communiqués** (« X named a Sample Vendor in the Gartner Hype Cycle for Y, 20ZZ »). Exemples réels et datés : YOOBIC (6 Hype Cycles 2025), VERSES (IA 2025), Cohere Health (Healthcare Payers 2025), Elemental Machines (IoT 2025), Cedar Gate (4 Hype Cycles 2022 + un Market Guide). **[DOCUMENTÉ — S6, S7, S9]**

Pour le vétérinaire : **aucun** communiqué IDEXX, Zoetis, Heska, Covetrus, Digitail, ezyVet, Vetspire, Tractive, PetPace, Sure Petcare ne cite un Hype Cycle ou un MQ Gartner. **[NON TROUVÉ]** — preuve indirecte mais puissante : le silence des fournisseurs est difficile à expliquer si un tel rapport existait.

### 3.5 Où le pet tech pourrait apparaître (sans être nommé « pet »)

| Courbe hôte plausible | Pertinence pour VETALYX | Statut |
|---|---|---|
| Hype Cycle for IoT, 2025 | Technologies sous-jacentes : edge, eSIM/iSIM (SGP.32), BLE Ambient IoT, sécurité device | **[DOCUMENTÉ]** existence ; contenu pet **[À CONFIRMER]** (paywall) |
| Hype Cycle for Retail Technologies, 2026 | Canal : 70,8 % du pet tech US se vend encore offline (GVR) | **[DOCUMENTÉ]** existence ; pet **[À CONFIRMER]** |
| Hype Cycle for Consumer Goods, 2026 | Pet food / pet care produits | **[À CONFIRMER]** |
| Hype Cycle for Life Science R&D, 2026 | « One Health », santé animale côté pharma | **[DOCUMENTÉ]** existence ; pet **[À CONFIRMER]** |
| Hype Cycle for AI, 2025 | IA appliquée au diagnostic (imagerie, cytologie) | **[DOCUMENTÉ]** : AI agents & AI-ready data au Peak of Inflated Expectations — **aucune ligne vétérinaire publique** |

> **Ce qu'il faut retenir** : la bonne question n'est pas « où est la courbe Gartner du pet tech ? » mais **« quelle courbe hôte couvre mes technologies, et comment y être cité en Sample Vendor ? »**. Une inclusion en *Sample Vendor* dans le Hype Cycle for IoT ou Retail Technologies est un actif marketing réel, datable et vérifiable — contrairement à une courbe pet qui n'existe pas.

---

## 4. Lecture analytique : pourquoi ce trou est structurel (interprétation, non fait sourcé)

Cette section est une **interprétation de l'auteur**, cohérente avec les éléments du §3 mais non documentée par une déclaration publique de Gartner. À manier comme hypothèse de travail, pas comme preuve.

- **Gartner raisonne en « marchés IT avec acheteur CIO »**, pas en filières métier. Le Hype Cycle est un outil de priorisation budgétaire IT : il suppose un acheteur qui arbitre entre technologies concurrentes dans une même enveloppe.
- **La filière vétérinaire est fragmentée en unités économiques petites** : un cabinet libéral européen est une TPE ; le pouvoir d'achat IT est faible et non consolidé. Il n'existe pas d'acheteur « CIO vétérinaire » à l'échelle d'un marché adressable Gartner.
- **Le pet tech est un marché consumer**, pas un marché enterprise : il relève des courbes retail / consumer goods / IoT, où il n'occupe au mieux qu'un point parmi ~2 000 technologies profilées.
- **Conséquence commerciale pour VETALYX** : chercher une validation externe « type Gartner » sur ce segment est un **angle mort du marché de l'analyse**. Les validations disponibles sont (a) les études de marché quantitatives (§5), (b) la littérature académique (§9.3), (c) les données d'associations professionnelles (§6), (d) les rapports des fédérations et des banques d'investissement (Morgan Stanley, §6.3).

---

## 5. Les rapports d'analystes RÉELS sur le pet / vétérinaire (avec chiffres sourcés)

> **Avertissement de lecture.** Ces séries ne sont **pas comparables entre elles** : périmètres (produits seuls / produits + services / logiciels), zones (monde / Europe / US) et horizons diffèrent. Ne jamais moyenner deux séries. Toujours citer « cabinet + année + périmètre ».

### 5.1 Diagnostics vétérinaires — global

| Cabinet | Publication | Taille | CAGR | Extrait | Source |
|---|---|---|---|---|---|
| **MarketsandMarkets** | Juil. 2025 (rapport MD 2411) | 3,42 Md$ (2024) → 3,68 Md$ (2025) → **5,36 Md$ (2030)** | **7,8 %** (2025-30) | POC/in-house = segment à plus forte croissance ; drivers : possession animale, dépenses santé, maladies infectieuses & chroniques | **[S10]** |
| **MarketsandMarkets** (maladies infectieuses) | Août 2025 | 2,87 Md$ (2025) → 4,22 Md$ (2030) | 8,0 % | Sous-segment du précédent | **[S11]** |
| **MarketsandMarkets** (labos de référence) | Nov. 2025 | 4,48 Md$ (2024) → 4,75 Md$ (2025) → 6,46 Md$ (2030) | 6,3 % | Moléculaire = CAGR le plus élevé | **[S12]** |

### 5.2 Diagnostics vétérinaires — Europe (le plus pertinent pour VETALYX)

| Cabinet | Taille | CAGR | Extrait | Source |
|---|---|---|---|---|
| **Grand View Research** (Horizon) | **2 391,9 M$ (2025)** → 5 433,0 M$ (2033) | **10,9 %** (2026-33) | **L'Europe = 28,5 % du marché mondial en 2025** ; consommables/réactifs = 1er segment ; Danemark = CAGR pays le plus élevé | **[S13]** |
| **MarketDataForecast** | 2 890 M$ (2025) → 3 110 M$ (2026) → 5 650 M$ (2034) | 7,76 % (2026-34) | Périmètre proche, CAGR plus prudent | **[S14]** |
| **The Insight Partners** | 2 373,9 M$ (2024) → 4 514,2 M$ (2031) | 9,7 % (2025-31) | « produits » de diagnostic | **[S15]** |
| **IMARC** (santé vétérinaire Europe, pas seulement diagnostics) | 2,20 Md$ (2025) → 2,34 Md$ (2026) → 3,90 Md$ (2034) | 6,57 % (2026-34) | Diagnostics = **28,2 %** du marché vétérinaire européen en 2025 ; POC en accélération | **[S16]** |

### 5.3 Diagnostics animaux de compagnie & santé animale (contexte)

| Cabinet | Taille | CAGR | Extrait | Source |
|---|---|---|---|---|
| **Fortune Business Insights** — companion animal diagnostics | 5,87 Md$ (2024) → 6,42 Md$ (2025) → **14,47 Md$ (2034)** | 9,45 % (2025-34) | Amérique du Nord = **50 %** en 2024 ; US : 2,89 Md$ (2025) → 6,61 Md$ (2034) @ 9,61 % | **[S17]** |
| **Fortune Business Insights** — animal healthcare | 67,03 Md$ (2024) → 73,10 Md$ (2025) → 159,56 Md$ (2034) | 9,06 % | Périmètre large (médicaments + vaccins + aliments + diagnostics) | **[S18]** |
| **IMARC** — animal health | 40,1 Md$ (2025) → 51,6 Md$ (2034) | 2,73 % | **Divergence majeure** avec Fortune BI (40,1 vs 73,1 Md$ pour 2025) : périmètres incompatibles | **[S19]** |
| **Grand View Research** — animal health | 66,0 Md$ (2023) → 112,0 Md$ (2030) | 9,0 % (2025-30) | Le plus proche de Fortune BI | **[S20]** |

### 5.4 Pet tech — le « substitut » réel d'une hypothétique courbe Gartner

| Cabinet | Périmètre | Taille | CAGR | Extrait | Source |
|---|---|---|---|---|---|
| **Grand View Research** | Pet tech products, **mondial** | 9,2 Md$ (2025) → 10,3 Md$ (2026) → **23,5 Md$ (2033)** | **12,5 %** (2026-33) | Wearables & trackers = 1er segment ; smart feeders parmi les plus dynamiques | **[S4a]** |
| **Grand View Research** | Pet tech products, **US** | 3,17 Md$ (2025) → 3,51 Md$ (2026) → 7,59 Md$ (2033) | 11,6 % | Wearables & trackers **30,0 %** (2025) ; chiens **60,3 %** ; **offline 70,8 %** du canal | **[S4b]** |
| **Mordor Intelligence** | Pet tech, mondial | 12,47 Md$ (2025) → 14,17 Md$ (2026) → **26,32 Md$ (2031)** | **13,19 %** (2026-31) | Wearables **36,78 %** du revenu 2025 ; **health diagnostics & care management = produit le plus rapide (14,58 %)** ; Amérique du Nord 38,88 % | **[S21]** |
| **Mordor Intelligence** | Pet tech, communiqué | 12,5 Md$ (2025) → 23,8 Md$ (2030) | 13,87 % | **Version antérieure** des mêmes données — voir note de divergence ci-dessous | **[S22]** |
| **Mordor Intelligence** | Pet wearable | 3,14 Md$ (2025) → 3,56 Md$ (2026) → 7,23 Md$ (2031) | 15,21 % | Sous-segment le plus documenté | **[S23]** |
| **Research and Markets** | Pet tech | 6,29 Md$ (2024) → 13,6 Md$ (2029) | 13,5 % | 186 pages ; profil d'acteurs (GoPro, FitBark, Garmin, Tractive, Mars, Chewy…) | **[S24]** |
| **Verified Market Research** | Pet tech | 15,98 Md$ (2024) → **80,46 Md$ (2032)** | 24,7 % | **Valeur aberrante haute** — à écarter ou à citer avec réserve | **[S25]** |
| **Global Market Insights** | Pet tech | 15,6 Md$ (2025) → 19,1 Md$ (2026) → 52,9 Md$ (2035) | 12 % | Périmètre large | **[S26]** |
| **HTF Market Intelligence** | Pet tech | 6,3 Md$ (2023) → 17,1 Md$ (2032) | 11,7 % | — | **[S27]** |

**Deux constats de rigueur, à mettre en avant en réunion :**

1. **Divergence de périmètre, pas d'erreur** : pour 2026, les estimations vont de **10,3 Md$ (GVR)** à **19,1 Md$ (GMI)** — facteur ~1,9 ; sur 2032-2033, de **17,1 Md$ (HTF)** à **80,46 Md$ (VMR)** — facteur ~4,7. Toute présentation qui affiche un chiffre unique sans nommer le cabinet est trompeuse.
2. **Divergence interne à un même cabinet** : Mordor affichait en septembre 2025 « 12,5 Md$ (2025) → 23,8 Md$ (2030) @ 13,87 % » **[S22]** et affiche aujourd'hui « 12,47 Md$ (2025) → 26,32 Md$ (2031) @ 13,19 % » **[S21]**. Les séries sont révisées : **toujours dater la citation**, jamais « selon Mordor » sans année de consultation.

**Point le plus utile pour VETALYX** : Mordor identifie **« health diagnostics & care management » comme le segment produit à la plus forte croissance du pet tech (14,58 % de CAGR)** **[S21]**. C'est la seule phrase d'analyste privé qui positionne explicitement le diagnostic comme le cœur de croissance du secteur — utilisable en ouverture de réunion, avec la source.

---

## 6. Contexte Europe : taille du gisement et structure du marché

### 6.1 Population animale européenne (FEDIAF)

- **299 millions d'animaux de compagnie** en Europe (282 M hors aquariums) : **108 M de chats**, **90 M de chiens**, 48 M d'oiseaux, 25 M de petits mammifères. **[DOCUMENTÉ (repris) — S28a]**
- **139 millions de foyers** européens, **49 % possèdent au moins un animal** (26 % un chat, 25 % un chien). **[S28a]**
- Marché européen de l'aliment pour animaux : **29,3 Md€**, +9 % ; >400 entreprises, >500 sites. **[S28a]**
- Belgique (2023) : un peu moins de **7 M d'animaux** — 3,08 M de chats, 2,05 M de chiens, 939 000 rongeurs. **[S28b]**
- ⚠️ **Divergence FEDIAF à signaler** : un autre communiqué de la fédération annonce **340 M d'animaux**, 91 M de foyers UE, 127 M de chats et 104 M de chiens **[S28c]**. Écart probablement dû à un changement de méthodologie et/ou d'édition. **[À CONFIRMER]** — ne pas mélanger les deux jeux ; privilégier l'édition « Facts & Figures » citée avec son année.

### 6.2 Structure de la demande (lecture utile pour le positionnement)

- **L'Europe représente 28,5 % du marché mondial des diagnostics vétérinaires en 2025** (GVR) **[S13]** — cohérent avec un marché européen de ~2,4 Md$ sur un total mondial de ~8,4 Md$ implicite. C'est le seul ratio région/monde dont je dispose, et il est sourcé.
- **Les consommables et réactifs dominent** le marché européen des diagnostics **[S13]** : la valeur se capte autant sur le consumable récurrent que sur l'instrument — argument direct pour un modèle économique de type razor/blade.
- **Le point-of-care / in-house est le segment à la plus forte croissance** au niveau mondial **[S10]** et progresse en Europe avec l'adoption du POC **[S16]**.

### 6.3 Signal complémentaire : la banque d'investissement

Morgan Stanley Research (perspective 2026) estime que **les services (dont prescriptions, diagnostics et soins courants) représentaient plus de 40 % des dépenses du secteur animal en 2025** et que cette part devrait continuer à croître ; l'achat en ligne passerait de 35 % à 39 % des dépenses à six mois. **[DOCUMENTÉ — S29]**
→ Utilité : c'est une source **tier-1 bancaire**, plus crédible devant un investisseur qu'un cabinet de market research, et elle confirme la thèse « la santé (donc le diagnostic) est la catégorie la plus résiliente ».

---

## 7. Ce qu'il faut dire — et ne pas dire — en réunion

**À dire :**
1. « Il n'existe pas de courbe Gartner dédiée au pet tech ni au vétérinaire. Gartner publie ~130 courbes par an, mais aucune ne couvre l'animal health : la verticale n'existe pas dans leur organisation. »
2. « Ce qui existe, ce sont des courbes hôtes (IoT, retail, consumer goods, life sciences) dans lesquelles nos technologies peuvent apparaître comme *Sample Vendor* — c'est un objectif atteignable et datable. »
3. « La validation externe de ce marché vient des études quantitatives : ~2,4 Md$ de diagnostics vétérinaires en Europe en 2025, CAGR ~10,9 % jusqu'en 2033 (GVR), l'Europe pesant 28,5 % du marché mondial. »
4. « Le segment “health diagnostics & care management” est identifié comme le plus rapide du pet tech (14,58 % de CAGR, Mordor) : notre catégorie est la bonne. »
5. « Les chiffres du secteur varient d'un facteur 2 à 5 selon le cabinet : nous citons toujours cabinet + année + périmètre. »

**À ne pas dire :**
- ❌ « Selon le Hype Cycle Gartner du pet tech… » → **n'existe pas**.
- ❌ « Gartner classe le pet tech en phase d'expectations gonflées » → attribution fabriquée (issue du post LinkedIn §2).
- ❌ Un chiffre de marché unique sans nommer le cabinet.

**Recommandations opérationnelles (si un actif « type Gartner » est jugé nécessaire) :**
- **Option A — atteignable** : viser une citation *Sample Vendor* dans le Hype Cycle for IoT ou Retail Technologies via le processus de briefing fournisseur de Gartner. C'est un actif marketing vérifiable et le seul réellement accessible sans abonnement complet. **[À CONFIRMER : mécanique exacte et calendrier, non vérifiés ici]**
- **Option B — payante** : abonnement Gartner (tarif non vérifié) donnant accès à une consultation d'analyste et à une recherche sur mesure.
- **Option C — meilleur rapport coût/utilité à court terme** : acheter **une** étude Europe ciblée (MarketsandMarkets MD 2411, ou GVR Europe veterinary diagnostics) plutôt que de courir après un Hype Cycle inexistant. Prix à demander en devis (non vérifié ici).

---

## 8. Registre de preuve : documenté / à confirmer / non trouvé

| Affirmation | Statut | Base |
|---|---|---|
| Gartner ne publie pas de Hype Cycle pet / vétérinaire / animal health | **[NON TROUVÉ]** (14 requêtes + 3 vérifications directes) | §1, §3.3 |
| Gartner n'a pas de verticale « animal health » | **[DOCUMENTÉ]** | `…/industries/animal-health` → HTTP 404 |
| Un post LinkedIn affirme un « Gartner 2025 Pet Tech Hype Cycle » | **[DOCUMENTÉ]** | [S1], texte intégral récupéré |
| Ce post n'est pas une source Gartner crédible (titre IA, pas d'ID, pas d'analyste, zéro reprise) | **[DOCUMENTÉ]** (faisceau d'indices) | §2.1 |
| La faille Nuzzle/Kaspersky invoquée dans ce post est réelle | **[DOCUMENTÉ]** | [S2], CVE-2018-7042→7045 |
| Aucun fournisseur vétérinaire (IDEXX, Zoetis…) ne cite un Hype Cycle Gartner | **[NON TROUVÉ]** | §3.4 |
| Diagnostics vétérinaires Europe ≈ 2,39 Md$ (2025), CAGR 10,9 % | **[DOCUMENTÉ]** (GVR Horizon) | [S13] |
| Europe = 28,5 % du marché mondial des diagnostics vétérinaires (2025) | **[DOCUMENTÉ]** (GVR) | [S13] |
| Diagnostics vétérinaires monde : 3,68 Md$ (2025) → 5,36 Md$ (2030), 7,8 % | **[DOCUMENTÉ]** | [S10] |
| Pet tech mondial : 9,2→23,5 Md$ (GVR) vs 12,47→26,32 Md$ (Mordor) | **[DOCUMENTÉ]** — séries divergentes, non moyennables | [S4a], [S21] |
| « Health diagnostics & care management » = segment pet tech le plus rapide (14,58 %) | **[DOCUMENTÉ]** (Mordor) | [S21] |
| 299 M d'animaux / 139 M de foyers / 108 M de chats en Europe | **[DOCUMENTÉ]** (FEDIAF via reprises ; PDF non extrait) | [S28a] |
| Marché Gartner Peer Insights « veterinary practice management » | **[À CONFIRMER]** — HTTP 403 | §3.3 |
| Contenu exact des Hype Cycles IoT / Retail / Consumer Goods pour le pet | **[À CONFIRMER]** — paywall | §3.5 |
| Prix d'un accès Gartner ou d'un rapport MarketsandMarkets | **[À CONFIRMER]** — non recherché | §7 |

---

## 9. Limites méthodologiques (à assumer explicitement)

1. **Absence de preuve ≠ preuve d'absence.** Je n'ai **pas** d'accès à la base Gartner complète (documents payants, nominatifs, non indexés). Un rapport interne Gartner non publié ne serait pas détectable par `web_search`. La confiance dans le verdict est **élevée** — faisceau : 404 sur la verticale, zéro communiqué fournisseur, zéro reprise presse sur 14 requêtes (dont une en chinois), incohérences internes du seul post qui l'affirme — mais **pas certifiée**.
2. **Vérification binaire encore possible** (non réalisable dans cette session) : (a) demander à un client Gartner de chercher « pet », « veterinary », « companion animal » dans la recherche de son abonnement ; (b) interroger le service presse de Gartner ; (c) consulter `gartner.com/reviews/markets` depuis un navigateur (le 403 Cloudflare bloque le fetch programmatique).
3. **Pages bloquées** : `grandviewresearch.com` (pages produit) et `gartner.com/reviews/...` renvoient un challenge Cloudflare (403). Les chiffres GVR ont donc été lus via pages Horizon, PRNewswire et résultats de recherche — acceptable, mais un cran moins solide qu'une page ouverte.
4. **PDF FEDIAF non extrait** (page saturée de CSS) : les chiffres FEDIAF proviennent du résumé du PDF et de reprises spécialisées. À re-vérifier sur le PDF avant toute publication externe.
5. **Biais de disponibilité** : les cabinets qui publient leurs chiffres en clair (Mordor, GVR, IMARC, Fortune BI) sont surreprésentés ; les acteurs chers et discrets (Euromonitor, NIQ, S&P) ne sont pas couverts.
6. **Pistes non dépouillées, à signaler** : la revue systématique MDPI sur l'IA en soins des animaux de compagnie [S31] et l'article « Demystifying AI for veterinary professionals » [S30], qui mobilise la méthodologie Hype Cycle de façon rhétorique. Ce sont, avec les études de marché, l'alternative crédible à une courbe Gartner pour un dossier scientifique ou réglementaire.

---

## 10. Sources

| Réf | URL | Ce que la source établit | Statut |
|---|---|---|---|
| **S1** | https://www.linkedin.com/posts/andy-liu-aa9a67103_gartners-2025-pet-tech-hype-cycle-report-activity-7355895533468598272-m9Ju | Post « Gartner's 2025 Pet Tech Hype Cycle Report » (texte intégral, titre généré par IA) | **[DOCUMENTÉ]** |
| **S2** | https://securelist.com/i-know-where-your-pet-is/85600 | Kaspersky — collier Nuzzle, contournement firmware, CVE-2018-7042→7045 | **[DOCUMENTÉ]** |
| **S3** | https://www.kaspersky.com/blog/pet-feeders-vulnerabilities/48461 | Vulnérabilités des distributeurs connectés (Dogness) | **[DOCUMENTÉ]** |
| **S4a** | https://www.grandviewresearch.com/industry-analysis/pet-tech-products-market-report | Pet tech mondial 9,2 → 23,5 Md$, CAGR 12,5 % ; acteurs | **[DOCUMENTÉ]** (snippets) |
| **S4b** | https://www.grandviewresearch.com/industry-analysis/us-pet-tech-products-market-report | Pet tech US 3,17 → 7,59 Md$, 11,6 % ; wearables 30,0 %, chiens 60,3 %, offline 70,8 % | **[DOCUMENTÉ]** (snippets) |
| **S5** | https://www.gartner.com/cn/doc/gartner-hype-cycle | « plus de 130 Hype Cycles/an, ~1 900 innovations » | **[DOCUMENTÉ]** |
| **S6** | https://www.businesswire.com/news/home/20250808070139/en/Gartner-Hype-Cycle-Identifies-Top-AI-Innovations-in-2025 | Hype Cycle for AI 2025 (08/08/2025) | **[DOCUMENTÉ]** |
| **S7** | https://firstlinesoftware.com/blog/gartner-hype-cycle-real-time-health-system-technologies-2026 | Hype Cycle for Real-Time Health System Technologies 2026 (attribution complète) | **[DOCUMENTÉ]** |
| **S8** | https://www.gartner.com/en/industries | Navigation « By Industry » — pas d'animal health | **[DOCUMENTÉ]** |
| **S9** | PRNewswire / BusinessWire / Yahoo (YOOBIC 2025, VERSES 2025, Cohere Health 2025, Elemental Machines 2025, Cedar Gate 2022) | « Traîne de communiqués » d'un Hype Cycle réel | **[DOCUMENTÉ]** |
| **S10** | https://www.marketsandmarkets.com/Market-Reports/veterinary-diagnostics-market-26017452.html · https://finance.yahoo.com/news/veterinary-diagnostics-market-worth-us-143000374.html | Diagnostics vétérinaires 3,68 → 5,36 Md$, 7,8 % (MD 2411, juil. 2025) | **[DOCUMENTÉ]** |
| **S11** | https://finance.yahoo.com/news/veterinary-infectious-disease-diagnostics-market-141500886.html | Maladies infectieuses 2,87 → 4,22 Md$, 8,0 % | **[DOCUMENTÉ]** |
| **S12** | https://finance.yahoo.com/news/veterinary-reference-laboratory-market-worth-150100144.html | Labos de référence 4,75 → 6,46 Md$, 6,3 % | **[DOCUMENTÉ]** |
| **S13** | https://www.grandviewresearch.com/horizon/outlook/veterinary-diagnostics-market/europe | Europe 2 391,9 M$ (2025) → 5 433,0 M$ (2033), 10,9 % ; 28,5 % du mondial | **[DOCUMENTÉ]** (snippets) |
| **S14** | https://www.marketdataforecast.com/market-reports/europe-veterinary-diagnostics-market | Europe 2 890 → 5 650 M$, 7,76 % | **[DOCUMENTÉ]** |
| **S15** | https://www.theinsightpartners.com/reports/europe-veterinary-diagnostics-products-market | Europe 2 373,9 → 4 514,2 M$, 9,7 % | **[DOCUMENTÉ]** |
| **S16** | https://www.imarcgroup.com/europe-veterinary-healthcare-market | Europe santé vétérinaire 2,20 → 3,90 Md$, 6,57 % ; diagnostics 28,2 % | **[DOCUMENTÉ]** |
| **S17** | https://finance.yahoo.com/news/companion-animal-diagnostics-market-size-080700785.html | Companion animal diagnostics 5,87 → 14,47 Md$, 9,45 % | **[DOCUMENTÉ]** |
| **S18** | https://finance.yahoo.com/news/animal-healthcare-market-size-worth-140200861.html | Animal healthcare 67,03 → 159,56 Md$, 9,06 % | **[DOCUMENTÉ]** |
| **S19** | https://www.imarcgroup.com/animal-health-market | Animal health 40,1 → 51,6 Md$, 2,73 % ; Europe 25,8 % | **[DOCUMENTÉ]** |
| **S20** | https://www.prnewswire.co.uk/news-releases/animal-health-market-a-high-revenue-generating-industry-with-revenue-crossing-us-112-0-billion-by-2030--analyzed-on-horizon-databook-by-grand-view-research-inc-302188747.html | Animal health 66,0 (2023) → 112,0 Md$ (2030), 9,0 % | **[DOCUMENTÉ]** |
| **S21** | https://www.mordorintelligence.com/industry-reports/pet-tech-market | Pet tech 12,47 → 26,32 Md$, 13,19 % ; diagnostics 14,58 % CAGR | **[DOCUMENTÉ]** |
| **S22** | https://finance.yahoo.com/news/global-pet-tech-market-poised-094000283.html | Communiqué Mordor 09/2025 : 12,5 → 23,8 Md$, 13,87 % | **[DOCUMENTÉ]** |
| **S23** | https://www.mordorintelligence.com/industry-reports/pet-wearable-market | Pet wearable 3,14 → 7,23 Md$, 15,21 % | **[DOCUMENTÉ]** |
| **S24** | https://finance.yahoo.com/news/pet-tech-industry-report-2024-070400595.html | Pet tech 6,29 (2024) → 13,6 Md$ (2029), 13,5 % | **[DOCUMENTÉ]** |
| **S25** | https://www.gii.co.jp/report/veri1739570-pet-tech-market-size-forecast.html | VMR 15,98 → 80,46 Md$, 24,7 % | **[DOCUMENTÉ]** — valeur aberrante |
| **S26** | https://lanpdt.com/pet-tech-market-trends-2026 | Tableau croisé GVR / Mordor / GMI | **[À CONFIRMER]** (secondaire) |
| **S27** | https://www.htfmarketintelligence.com/report/global-pet-tech-market | HTF 6,3 → 17,1 Md$, 11,7 % | **[À CONFIRMER]** (secondaire) |
| **S28a** | https://theanimaleconomics.com/fediaf-statistics-europe-is-home-to-581-million-pets.html · https://www.nvg-diervoeding.nl/assets/files/fediaf-facts-figures-2025.pdf | FEDIAF : 299 M animaux, 108 M chats, 90 M chiens, 139 M foyers, 49 % | **[DOCUMENTÉ]** (repris) |
| **S28b** | https://www.petandgardenpro.be/fr/nouvelles/nouvelles/fediaf-devoile-son-rapport-facts-figures-2025-sur-la-population-d-animaux-de-compagnie | Belgique : <7 M d'animaux (3,08 M chats, 2,05 M chiens) | **[DOCUMENTÉ]** |
| **S28c** | https://europeanpetfood.org/_/news/new-fediaf-facts-figures-highlights-the-growth-of-european-pet-ownership | FEDIAF : 340 M animaux, 127 M chats, 104 M chiens (édition divergente) | **[À CONFIRMER]** |
| **S29** | https://www.morganstanley.com/insights/articles/pet-industry-growth-outlook-2026 | Services > 40 % des dépenses 2025 ; online 35 % → 39 % | **[DOCUMENTÉ]** |
| **S30** | https://pdfs.semanticscholar.org/0b46/f2dde2b4074aa6451a0864e588c0e461f26a.pdf | « Demystifying AI for veterinary professionals » — cite la méthodologie Hype Cycle sans courbe Gartner vétérinaire | **[DOCUMENTÉ]** (snippet) |
| **S31** | https://www.mdpi.com/2076-2615/16/7/1035 | Revue systématique « The Expanding Role of AI in Companion Animal Care » (Animals, 2026) | **[DOCUMENTÉ]** (snippet) |

> **S30 et S31** : ce sont les deux références où le mot « Gartner » ou la méthodologie Hype Cycle apparaissent dans un contexte vétérinaire — et dans les deux cas il s'agit d'une **citation du cadre conceptuel**, jamais d'une courbe produite par Gartner sur le secteur.

---

*Fin du livrable. Toute affirmation non sourcée dans ce document est explicitement étiquetée comme interprétation (§4) ou à confirmer (§8).*

