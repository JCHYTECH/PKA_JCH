# VETALYX — Cadre réglementaire UE des produits de santé vétérinaire en montage OEM / private label

**Date** : 2026-12-08 · **Auteur** : analyste réglementaire (sous-agent `explorer`) · **Destinataire** : JCH / VETALYX
**Périmètre** : chiens, chats, NAC (lapins, rongeurs, furets, oiseaux de cage, reptiles, poissons d'ornement) — distribution dans l'UE, produits **fabriqués par des fabricants européens**, commercialisés sous marque de distributeur.
**Objet** : filtrer la faisabilité OEM avant référencement. Ce document n'est pas un avis juridique.

---

## 0. Méthode, niveaux de preuve, et une limite technique à connaître

**Niveaux de preuve utilisés dans tout le document :**

- **[V]** = **vérifié** ce jour sur une source officielle (texte de l'Union, agence ou autorité nationale, réseau CMDv/EMA).
- **[V\*]** = vérifié sur le **texte intégral du Journal officiel** (copie miroir du JO L 4 du 7.1.2019) et recoupé par des documents officiels d'autorités nationales ; lien canonique EUR-Lex en source.
- **[A]** = **à confirmer** : plausible et cohérent avec les sources, mais non recoupé sur la source primaire durant cette session. À ne pas utiliser en communication externe avant confirmation.
- **[N]** = **recherche négative** explicite (absence de preuve ≠ preuve d'absence — voir §12).

**Limite technique rencontrée (à connaître pour auditer ce document)** : l'accès automatisé à `eur-lex.europa.eu` a été **bloqué pendant toute la session** (challenge anti-robot AWS WAF, HTTP 202, y compris via `curl`). Les articles du règlement (UE) 2019/6 ont donc été vérifiés **mot pour mot sur une copie intégrale du JO** (`faolex.fao.org/docs/pdf/eur182870.pdf`, reproduction du JO L 4 du 7.1.2019), puis recoupés avec les documents du réseau CMDv/EMA et d'autorités nationales. Pour les autres règlements (2017/745, 2017/746, 767/2009, 1831/2003, 528/2012, 2023/988), les citations proviennent d'extraits EUR-Lex indexés et/ou de reproductions verbatim ; le statut de chaque citation est indiqué. **Aucun texte réglementaire n'a été inventé.**

---

## 1. Verdict en 60 secondes

1. **Il n'existe pas de « produit de santé vétérinaire » générique.** Il existe **cinq paniers** qui s'excluent ou se hiérarchisent : **médicament vétérinaire** (règl. (UE) 2019/6), **aliment / additif** (règl. (CE) 767/2009 et (CE) 1831/2003), **biocide** (règl. (UE) 528/2012), **dispositif / test de diagnostic** (… et c'est le piège : **aucun cadre UE**), et **« rien de tout cela »** (règl. (UE) 2023/988 + droit national). Le premier travail OEM n'est pas juridique, il est **de qualification** : dans quel panier tombe le produit, compte tenu de **sa présentation et de ses allégations**, pas seulement de sa composition.
2. **MDR (2017/745) et IVDR (2017/746) sont hors sujet pour les animaux.** Le MDR vise expressément les « medical devices **for human use** » (art. 1(1)) ; l'IVDR ne couvre que des échantillons « derived from the **human body** ». **Aucun marquage CE, aucun organisme notifié, aucun EUDAMED, aucune matériovigilance MDR ne s'applique à un dispositif ou à un test vétérinaire.** Il n'existe **aucun** règlement UE d'harmonisation des dispositifs médicaux vétérinaires ; ce qui s'applique est un empilement de **droit national + droit horizontal** (sécurité générale des produits, pratiques commerciales déloyales, responsabilité du fait des produits) **+ le contrat OEM**.
3. **Le risque de requalification vient du positionnement, pas de la formule.** Le règl. 2019/6 qualifie de médicament vétérinaire tout produit **« présenté comme ayant des propriétés curatives ou préventives »** (art. 4(1)(a)), **sans exiger d'effet pharmacologique**. La CMDv l'écrit : des shampooings/sprays d'hygiène ne sont **pas** des médicaments « *unless they list an indication, e.g. “treats pyoderma”* ». Un positionnement **« santé à large spectre »** est donc, en l'état, le scénario **le plus exposé** : il pousse mécaniquement vers le panier médicament.
4. **En médicament, le private label est possible mais verrouillé par deux articles** : **art. 5(4)** (AMM réservée à un demandeur/titulaire **établi dans l'Union**) et **art. 21** (« demande basée sur le consentement éclairé » : dispense de dossier si le fabricant donne une **lettre d'accès**). Sans lettre d'accès du fabricant européen, pas de marque propre sur un médicament — sauf dossier complet.
5. **En Belgique, la voie « petits NAC sans AMM » n'est pas opérationnelle.** L'art. 5(6) permet aux États membres d'exempter d'AMM les médicaments destinés aux animaux **exclusivement** gardés comme animaux de compagnie (poissons d'aquarium, oiseaux de cage, pigeons, animaux de terrarium, petits rongeurs, furets, lapins). Le tableau officiel CMDv du **16 octobre 2025** indique pour la **Belgique** : « *National regulation pending. Requirements to be decided.* » **[V]**
6. **Conséquence commerciale** : pour **chiens et chats** — qui **ne figurent pas** dans la liste de l'art. 5(6) — **aucune exemption n'est possible** : tout produit présenté comme soignant ou prévenant une maladie exige une AMM (ou un enregistrement homéopathique, art. 86). Pour les NAC, l'exemption dépend du pays et, en Belgique, n'est pas encore en place.

---

## 2. La carte : cinq paniers, un seul bon choix par produit

### 2.1 Les paniers

| # | Panier | Base juridique UE | Autorité (BE) | Acte d'entrée sur le marché |
|---|---|---|---|---|
| 1 | **Médicament vétérinaire** | Règl. (UE) 2019/6 | AFMPS | **AMM** (art. 5(1)) ou enregistrement homéopathique (art. 86) |
| 2 | **Aliment / additif / pré-mélange** | Règl. (CE) 767/2009 ; (CE) 1831/2003 ; (CE) 178/2002 ; (CE) 183/2005 | FAVV (AFSCA) | Pas d'autorisation produit ; **enregistrement/agrément d'établissement**, additifs **autorisés**, étiquetage conforme |
| 3 | **Biocide** (antiparasitaire d'environnement, répulsif, désinfectant) | Règl. (UE) 528/2012 | autorité biocide nationale **[A]** | **Autorisation de produit biocide** (art. 17(1)) |
| 4 | **Dispositif / test de diagnostic vétérinaire** | **Aucune base UE** (MDR/IVDR = humain) | pas d'autorité produit identifiée en BE **[N]** | **Rien à l'échelle UE** → droit national + horizontal |
| 5 | **Produit de soin « autre »** (shampooing d'hygiène, accessoire, complément « bien-être » sans allégation) | Règl. (UE) 2023/988 (sécurité générale) + droit national | SPF Économie / AFMPS selon les claims **[A]** | Mise sur le marché libre, responsabilités du distributeur |

### 2.2 Arbre de décision (à appliquer produit par produit, puis allégation par allégation)

```
Q1. Le produit contient-il une substance (humaine/animale/végétale/chimique) ?
    NON  -> ce n'est PAS un médicament vétérinaire (les objets/dispositifs sans substance
            sont exclus par la définition : art. 4(2) + FAQ CMDv). -> aller en Q4.
    OUI  -> Q2.

Q2. Est-il PRÉSENTÉ comme traitant/prévenant une maladie ; ou destiné à restaurer, corriger
    ou modifier une fonction physiologique ; ou à poser un diagnostic IN VIVO ; ou à
    euthanasier ?
    OUI (même sans effet pharmacologique démontré) -> MÉDICAMENT VÉTÉRINAIRE (art. 4(1)).
    NON -> Q3.

Q3. Est-il destiné à être ingéré par l'animal (ration, complément nutritionnel) ?
    OUI -> ALIMENT / ADDITIF (règl. 767/2009 + 1831/2003). Vérifier l'additif au registre UE.
    NON -> Q4.

Q4. Revendique-t-il de tuer ou repousser des organismes nuisibles (puces, tiques, acariens,
    moustiques) ou de désinfecter ?
    OUI -> BIOCIDE (règl. 528/2012, annexe V, PT 18/19) — sauf si le claim devient
           thérapeutique : retour en MÉDICAMENT (art. 3 du règl. 2019/6 : le règl. 2019/6
           PRÉVAUT en cas de conflit avec 528/2012).
    NON -> Q5.

Q5. Dispositif, instrument, test, accessoire ?
    OUI -> panier 4 (aucun cadre UE) : sécurité générale + droit national + contrat.
    NON -> panier 5 (« autre produit de soin »).
```

**Règle d'or** : la qualification se joue sur le **texte commercial** (packaging, notice, site, argumentaire vendeur, nom du produit) autant que sur la formule. Un même shampooing peut être « produit d'hygiène » (panier 5) ou médicament (panier 1) **à une phrase près**.

**Hiérarchie des conflits (à connaître par cœur)** : art. 3(1) du règl. 2019/6 **[V\*]** — lorsqu'un médicament vétérinaire relève **aussi** du règl. (UE) 528/2012 (biocides) ou du règl. (CE) 1831/2003 (additifs), et qu'il y a **conflit**, **le règlement 2019/6 prévaut**. L'art. 3(2) permet à la Commission d'adopter des décisions de qualification par actes d'exécution. La CMDv en tire la conséquence pratique : « *Meeting the definition of a biocidal product or feed additive does not rule out that the product may also be a VMP* » **[V]**.

---

## 3. Panier 1 — Le médicament vétérinaire : règlement (UE) 2019/6

### 3.1 Définition — le critère décisif

Art. 4(1) **[V\*]** — est un médicament vétérinaire « *toute substance ou combinaison de substances* » satisfaisant **au moins une** des conditions :

- (a) **présentée** comme ayant des propriétés curatives ou préventives à l'égard d'une maladie animale ;
- (b) destinée à être utilisée **chez** ou **administrée à** l'animal en vue de restaurer, corriger ou modifier des fonctions physiologiques par une action **pharmacologique, immunologique ou métabolique** ;
- (c) destinée à être utilisée chez l'animal **en vue d'établir un diagnostic médical** ;
- (d) destinée à l'**euthanasie** d'animaux.

Art. 4(2) **[V\*]** — « substance » = matière d'origine humaine, animale, végétale ou chimique. **Conséquence capitale, explicitée par la CMDv** : « *physical items and devices not containing such substances cannot be classified as veterinary medicinal products* » **[V]**. Un collier, une sonde, un lecteur, une bandelette **sans réactif** ne peuvent donc pas être des médicaments — mais dès qu'un réactif biologique est présent, la question (a)/(c) revient.

**Vigilance rédactionnelle** : la qualification par « présentation » (a) n'exige **aucune** démonstration d'effet. La CMDv : « *veterinary medicinal products by presentation do not need to have any pharmacological, immunological or metabolic effect on the animal body to be classified as such* » **[V]**. C'est le fondement juridique du risque « allégation ».

### 3.2 L'AMM : obligation, titulaire, voie OEM

| Règle | Contenu | Source |
|---|---|---|
| Obligation | Mise sur le marché seulement si une autorité compétente (ou la Commission) a délivré une **AMM** pour ce produit | art. 5(1) **[V\*]** |
| Durée | AMM valable **sans limite de durée** | art. 5(2) **[V\*]** |
| **Établissement UE** | AMM délivrée uniquement à un demandeur **établi dans l'Union** ; exigence identique pour le **titulaire** | art. 5(4) **[V\*]** |
| Denrées | Espèces productrices : substance active autorisée au titre du règl. (CE) 470/2009 (LMR) | art. 5(5) **[V\*]** |
| Publicité des décisions | Octroi/refus/suspension/retrait/modification **publiés** | art. 5(3) **[V\*]** |
| **Voie private label** | « Demande basée sur le **consentement éclairé** » : dispense du dossier qualité/sécurité/efficacité si le demandeur produit une **lettre d'accès** l'autorisant à utiliser le dossier du produit déjà autorisé | art. 21 **[V\*]** |

**Lecture OEM** : l'art. 21 **est** la mécanique du private label sur un médicament — mais elle ne supprime pas l'AMM, elle supprime la **duplication du dossier**. Schéma réel : *fabricant européen titulaire de l'AMM et du dossier → lettre d'accès → VETALYX (ou son partenaire établi dans l'UE) dépose une **seconde AMM** « informed consent » → VETALYX devient **titulaire** et porteur de **toutes** les obligations (art. 58, 77).*

Trois réserves :
1. La décision reste **nationale** : une lettre d'accès ne garantit pas l'octroi ; l'autorité peut exiger des adaptations d'étiquetage/RCP.
2. Le titulaire doit être **établi dans l'UE** (art. 5(4)) → point de structuration à valider.
3. Alternative fréquente en PET : **rester distributeur** (pas d'AMM, on distribue la marque du fabricant) — ce qui **exclut** le private label (voir §10).

### 3.3 Prescription ou non (art. 34)

Art. 34(1) **[V\*]** — l'autorité qui délivre l'AMM **classe d'office** comme **soumis à prescription vétérinaire** notamment : stupéfiants et psychotropes ; médicaments destinés aux animaux producteurs de denrées ; **antimicrobiens** ; médicaments nécessitant un diagnostic préalable précis ; **euthanasie** ; substance active autorisée depuis **moins de cinq ans** dans l'Union ; **médicaments immunologiques** ; substances hormonales, thyrostatiques ou bêta-agonistes.
Art. 34(2)-(3) **[V\*]** — l'autorité **peut** classer en prescription pour d'autres motifs et **peut déroger** (hors (a), (c), (e), (h)) pour classer en **non-prescription**.

**Conséquence produit** : tout **vaccin** (immunologique) et tout **antimicrobien** vétérinaire est **d'office** sous prescription → public **vétérinaire**, pas de vente directe au propriétaire. C'est un filtre OEM majeur : un « vaccin OEM grand public » est juridiquement impossible.

### 3.4 NAC : l'exemption de l'art. 5(6) et son statut réel

Art. 5(6) **[V\*]** — pour les médicaments destinés aux animaux **exclusivement gardés comme animaux de compagnie** (animaux d'aquarium/étang, poissons d'ornement, oiseaux de cage, pigeons voyageurs, animaux de terrarium, petits rongeurs, **furets**, **lapins**), les États membres **peuvent** prévoir des **exemptions à l'article 5** — sous deux conditions cumulatives : le produit **n'est pas soumis à prescription** et **toutes mesures utiles** existent pour empêcher un usage non autorisé sur d'autres animaux.

**Statut par pays (tableau CMDv du 16.10.2025, EMA/CMDv/329943/2025)** **[V]** :

| Pays | Statut art. 5(6) | Détail utile pour VETALYX |
|---|---|---|
| **Belgique** | **Non opérationnel** — « *National regulation pending. Requirements to be decided.* » | Ne pas bâtir de plan NAC Belgique sur cette base |
| **France** | Opérationnel, sous forme de **procédure d'enregistrement** (art. L. 5141-5-1 du Code de la santé publique), dossier en cours de rédaction | Voie d'entrée possible pour NAC |
| **Allemagne** | « *Exemption* » au sens des §§ 4-6 du Tierarzneimittelgesetz ; liste de documents au § 4 | Voie d'entrée possible |
| **Pays-Bas** | Enregistrement + **UPD** + **GMP** obligatoires | Voie d'entrée possible, mais conformité fabrication requise |
| **Irlande** | Guide HPRA dédié (AUT-G0169) | Voie d'entrée possible |
| **Italie** | Décret national n° 218/2023, art. 8 §1(b) + annexe III | Voie d'entrée possible |
| **Espagne** | Procédure simplifiée, art. 30-31 du RD 1157/2021 (mod. RD 767/2025) | Voie d'entrée possible |
| **Portugal** | Portaria n.º 1341/2008 (procédure simplifiée) | Voie d'entrée possible |
| **Luxembourg** | « *does not register* » les médicaments pour animaux de compagnie | Pas de voie nationale |
| **Suède, Chypre, Tchéquie, Danemark, Finlande, Islande, Croatie, Pologne** | « *National regulation pending* » ou en cours | À revérifier avant lancement |

**Conclusion opérationnelle** : l'art. 5(6) est une **faculté nationale**, pas un droit. Un même produit NAC peut être libre en Allemagne et soumis à AMM en Belgique. Pour un lancement Benelux, la Belgique est le point bloquant.

### 3.5 Distribution : qui peut vendre, et sous quel statut

| Règle | Contenu | Source |
|---|---|---|
| Grossiste | La **distribution en gros** est soumise à une **autorisation de distribution en gros** ; le titulaire doit être **établi dans l'Union** ; l'autorisation est **valable dans toute l'Union** | art. 99(1)(2)(3) **[V\*]** |
| Sources du grossiste | Ne peut s'approvisionner qu'auprès de titulaires d'une **autorisation de fabrication** ou d'une autre autorisation de distribution en gros | art. 101(1) **[V\*]** |
| Avals du grossiste | Ne peut livrer qu'aux personnes autorisées au **détail** (art. 103(1)), à d'autres grossistes, et aux autres personnes prévues par le droit national | art. 101(2) **[V\*]** |
| Personne responsable | Au moins une **personne responsable** de la distribution en gros, en permanence | art. 101(3) **[V\*]** |
| Bonnes pratiques | Respect des **bonnes pratiques de distribution** (art. 99(6)) | art. 101(5) **[V\*]** |
| Produits falsifiés | Information **immédiate** de l'autorité et, le cas échéant, du titulaire de l'AMM | art. 101(6) **[V\*]** |
| Détail | Les règles du **détail** sont **fixées par le droit national** sauf disposition contraire du règlement ; le détaillant s'approvisionne auprès d'un grossiste autorisé | art. 103(1)(2) **[V\*]** |
| Vente à distance | Possible via services de la société de l'information **uniquement pour les produits non soumis à prescription** (sauf système sécurisé autorisé par l'État membre, réservé aux personnes établies sur son territoire) | art. 104(1)(2) **[V\*]** |

**Traduction pour VETALYX** : si VETALYX achète à un fabricant européen et revend, il est **grossiste** → **autorisation de distribution en gros** requise (art. 99(1)) et **personne responsable** à désigner (art. 101(3)). Vendre un médicament **sous prescription** en ligne est interdit par défaut (art. 104(1)).

### 3.6 Étiquetage, notice et publicité

- **Étiquetage** : art. 10 (emballage immédiat), art. 11 (emballage extérieur), art. 12 (petites unités), art. 13 (informations additionnelles), art. 14 (notice), art. 15 (exigence générale sur l'information produit) — **intitulés vérifiés** ; art. 16 (notice des médicaments homéopathiques enregistrés). **[V]** (intitulés) / contenu détaillé **[A]** à extraire au cas par cas.
- **Mise à jour** : le titulaire doit maintenir RCP, notice et étiquetage **conformes à l'état des connaissances scientifiques** (art. 58(4)) **[V\*]**.
- **Publicité (art. 119)** **[V\*]** — points directement pertinents pour un positionnement « large spectre » :
  - (1) seuls les produits **autorisés ou enregistrés** dans l'État membre peuvent y être annoncés ;
  - (3) **la publicité ne peut pas être formulée de manière à suggérer que le médicament pourrait être un aliment ou un biocide** — c'est l'interdiction symétrique du §2.2 : on ne « glisse » pas un médicament vers l'aliment pour éviter l'AMM ;
  - (4) conformité au **RCP** ; (5) pas d'information **trompeuse** ; (6) usage responsable, **sans exagérer les propriétés**.
- **Publicité des produits sous prescription (art. 120)** **[V\*]** : réservée aux **vétérinaires** et aux personnes autorisées à délivrer ; dérogation possible pour les **éleveurs professionnels** limitée aux **immunologiques** et avec invitation expresse à consulter le vétérinaire.

### 3.7 Pharmacovigilance : l'obligation qui suit le titulaire

| Obligation | Contenu | Source |
|---|---|---|
| Enregistrement des effets indésirables | Le **titulaire de l'AMM** enregistre dans la base UE tous les effets indésirables suspectés portés à sa connaissance, **sans délai et au plus tard 30 jours** après réception | art. 76(2) **[V\*]** |
| Système de PV | Le titulaire établit et maintient un **système de pharmacovigilance** | art. 77(1) **[V\*]** |
| PSUR / master file | Un ou plusieurs **pharmacovigilance system master files** (un seul par produit) | art. 77(2) **[V\*]** |
| Représentant local | Désignation d'un **représentant local ou régional** pour recevoir les signalements, capable de communiquer dans les langues des États membres concernés | art. 77(3) **[V\*]** |
| Responsabilité | Le titulaire est **responsable** de la pharmacovigilance de son produit | art. 77(4) **[V\*]** |
| Responsabilité générale | Le titulaire est **responsable de la commercialisation** ; la désignation d'un représentant **ne le décharge pas** de sa responsabilité juridique | art. 58(1) **[V\*]** |
| Approvisionnement | Le titulaire assure un **approvisionnement approprié et continu** | art. 58(2) **[V\*]** |

**Point OEM critique** : dans un montage private label avec AMM « informed consent », **VETALYX devient titulaire** → la pharmacovigilance, le représentant local et l'approvisionnement **sont chez VETALYX**, pas chez le fabricant. Le contrat OEM doit répartir les **flux opérationnels** (collecte des cas, PSUR, base UPD) tout en sachant que la **responsabilité légale ne se délègue pas** (art. 58(1)).

### 3.8 Base de données et transparence

- **Base de données de l'Union sur les médicaments vétérinaires** : art. 55 (création), art. 56 (accès) **[V]** (intitulés). Les produits sous art. 5(6) doivent y être **enregistrés** (exigence rappelée par les Pays-Bas et l'Autriche dans le tableau CMDv) **[V]**.
- **Homéopathie** : enregistrement spécifique, art. 85-87 **[V]** (intitulés) — voie parfois utilisée en PET, mais **sans allégation thérapeutique**.

---

## 4. Panier 4 — « Dispositif médical vétérinaire » : un cadre qui n'existe pas au niveau UE

### 4.1 Ce que disent les textes (preuve négative)

| Texte | Champ d'application exact | Conséquence pour les animaux |
|---|---|---|
| **Règl. (UE) 2017/745 (MDR)** | Art. 1(1) : « *This Regulation lays down rules concerning the placing on the market, making available on the market or putting into service of medical devices **for human use** and accessories for such devices in the Union* » | **Hors champ** : aucun dispositif vétérinaire n'est un « dispositif médical » au sens du MDR **[V]** |
| **Règl. (UE) 2017/746 (IVDR)** | Définition du DMDIV (art. 2(2)) : produit destiné à l'examen **in vitro** d'échantillons « *derived from the **human body*** » | **Hors champ** : un test sur sang/urine/selles d'animal n'est pas un DMDIV **[V]** pour la notion d'échantillon humain ; **[A]** pour la formulation exacte de l'art. 1(1) |
| **Aucun autre acte UE** | Aucun règlement ou directive d'harmonisation des dispositifs médicaux vétérinaires n'a été identifié ; le réseau CMDv/EMA ne traite que des médicaments | **Absence de cadre UE** **[N]** (recherche négative documentée, §12) |

**Ce que cela signifie concrètement — la liste des « non-obligations »** (à connaître pour ne pas payer pour rien, et pour ne pas promettre ce qu'on ne peut pas tenir) :

- **Pas de marquage CE** au titre du MDR/IVDR. Un fabricant qui apposerait un **CE** sur un produit vétérinaire en laissant croire qu'il s'agit d'un dispositif médical au sens du MDR crée un **risque de tromperie** (pratiques commerciales) — point **[A]** à faire chiffrer par un conseil.
- **Pas d'organisme notifié**, pas d'évaluation de conformité, pas de déclaration UE de conformité MDR.
- **Pas d'EUDAMED**, pas d'enregistrement UDI obligatoire.
- **Pas de matériovigilance** au sens des art. 87-92 MDR : il n'existe **aucune** obligation légale UE de signalement d'incident pour un dispositif vétérinaire.
- **Pas de « fabricant » au sens légal UE** : la notion de fabricant du MDR (art. 2(1)(30)) ne s'applique pas. Ici, « fabricant » est une **notion contractuelle**.

### 4.2 Ce qui s'applique à la place — la pyramide réelle

1. **Droit national** : chaque État membre reste libre d'encadrer (ou non) les dispositifs et tests vétérinaires. **Aucune disposition nationale belge spécifique n'a été identifiée** **[N]**, mais l'absence de texte identifié ≠ absence de texte : voir la procédure de vérification au §12.
2. **Règlement (UE) 2023/988 sur la sécurité générale des produits (GPSR)**, applicable depuis le 13 décembre 2024 : il couvre les produits non couverts par une législation sectorielle. Son art. 2(2) **exclut** notamment les **médicaments à usage humain ou vétérinaire**, les **aliments**, les **aliments pour animaux** et les **sous-produits animaux** ; un dispositif vétérinaire, lui, **n'est pas exclu** → le GPSR s'applique **[V]** (liste d'exclusions citée à l'identique par plusieurs sources concordantes ; accès EUR-Lex direct bloqué).
3. **Directive 2005/29/CE** (pratiques commerciales déloyales) et **directive 85/374/CEE** (responsabilité du fait des produits défectueux) : socle horizontal, quel que soit le panier.
4. **Normes volontaires** : ISO 13485 (système qualité dispositifs médicaux), ISO 15189 / ISO/IEC 17025 (laboratoires), guides WOAH. **Ce ne sont pas des obligations légales UE** mais c'est ce qu'un acheteur professionnel (vétérinaire, distributeur, assureur) exigera en pratique.
5. **Le contrat OEM** : dans un univers sans régulateur, **le contrat est la réglementation**. C'est là que se définissent fabrication, contrôle qualité, traçabilité, gestion des réclamations, retrait de lot, responsabilité produit.

### 4.3 Le piège juridique n° 1 : le test « in vivo » est un médicament

Art. 4(1)(c) du règl. 2019/6 **[V\*]** — est un médicament vétérinaire le produit destiné « *to be used in animals with a view to making a medical diagnosis* ». La CMDv précise : « *Any substance or combination of substances to be used in animals with a view to making a medical diagnosis **in-vivo** … qualifies as a veterinary medicinal product* » **[V]**.

**Conséquence** : un test **administré à l'animal** (injection intradermique de tuberculine, test de provocation, réactif inoculé) = **médicament vétérinaire** → AMM. Un test **de laboratoire sur échantillon prélevé** (immunochromatographie sur sang, sérum, selle, écouvillon) n'est **pas administré à l'animal** → il ne tombe pas dans (c). **[Interprétation — raisonnement explicite à partir du texte et de la FAQ CMDv, non une citation]**.

---

## 5. Cas pratique — un test rapide immunochromatographique vétérinaire en OEM

### 5.1 Qualification

| Élément | Analyse |
|---|---|
| Nature | Réactif + support + tampon + lecteur éventuel = **contient des substances** → la porte de sortie de l'art. 4(2) ne joue pas |
| Usage | Analyse **in vitro** d'un échantillon prélevé → **pas** de diagnostic « in vivo » (art. 4(1)(c)) |
| Présentation | Si la notice revendique « **détecte l'infection à X avant les symptômes** » ou « **permet de traiter plus tôt** », on reste dans le diagnostic (pas de revendication thérapeutique) → **pas** de requalification en médicament. Si le marketing dit « **traite** » ou « **guérit** », on bascule en médicament par présentation. |
| Conclusion | **Panier 4** : pas de cadre UE, pas de CE, pas d'AMM. **[Interprétation argumentée, pas qualification officielle]** |

### 5.2 « Marquage » : ce qu'on peut écrire sur la boîte

| Mention | Statut |
|---|---|
| **Marquage CE (MDR/IVDR)** | **Interdit de fait / trompeur** — le produit n'est pas un dispositif au sens du MDR **[V]** + **[A]** sur la qualification de tromperie |
| **« Pour diagnostic vétérinaire in vitro »** | Licite et recommandé (précise l'usage) |
| **« RUO » (research use only)** | Licite, mais **réduit la valeur commerciale** et n'exonère pas du GPSR si le produit est vendu à des consommateurs |
| **ISO 13485** (mention du système qualité du fabricant) | Licite si certifié ; ne vaut pas conformité réglementaire |
| **Performances** (sensibilité, spécificité, limite de détection) | À publier **uniquement** si documentées par des données du fabricant ; sinon allégation trompeuse |
| **Nom du fabricant / du distributeur** | **Obligatoire en pratique** : le GPSR impose l'identification de l'**acteur économique** responsable dans l'UE (fabricant, importateur ou mandataire) **[A]** — vérifier la formulation exacte des art. 3 et 16 GPSR |

### 5.3 Qui est « fabricant », qui est « distributeur / importateur » dans un montage OEM ?

**Il n'existe pas de définition légale UE de ces rôles pour un dispositif vétérinaire.** Ce sont des **rôles contractuels**, à calquer sur la logique MDR (qui, elle, ne s'applique pas) pour des raisons de crédibilité commerciale. Grille recommandée :

| Rôle | Qui le porte (OEM classique) | Ce qu'il assume réellement |
|---|---|---|
| **Fabricant / *legal manufacturer*** | L'usine européenne (titulaire de l'ISO 13485, du dossier technique, des données de performance) | Conception, fabrication, contrôle de lot, dossier technique, *design change* |
| **Propriétaire de marque (VETALYX)** | VETALYX | Spécification, validation du packaging, allégations, prix, relation client ; **devient en pratique « responsable » aux yeux du marché** |
| **Importateur** | Entité UE qui fait entrer le produit d'un pays tiers | Conformité douanière, GPSR, traçabilité **[A]** |
| **Distributeur** | VETALYX ou son revendeur | Stockage, conditions de conservation, intégrité, traçabilité aval |
| **Mandataire** | Optionnel (souvent exigé par les acheteurs hors UE) | Interlocuteur unique, réception des réclamations |

**Le piège du white label intégral** : quand la marque de VETALYX remplace celle du fabricant, le marché **attribue à VETALYX** la responsabilité de fait (réclamation, retrait, mise en cause). Le contrat doit donc prévoir, noir sur blanc :
- la **répartition de la responsabilité produit** (qui indemnise qui, dans quel ordre) ;
- l'**accès au dossier technique** en cas de litige (sans accès, VETALYX ne peut pas se défendre) ;
- une **obligation de notification** d'incident et de **retrait de lot** avec délais ;
- une **clause de changement de formule** (un *silent change* du fabricant peut invalider les données de performance et les allégations) ;
- la **propriété et la durée de conservation des données de performance**.

### 5.4 Vigilance : comment on la construit sans obligation légale

Il n'y a **pas** de matériovigilance UE pour un test vétérinaire. Les clients (vétérinaires, laboratoires, groupements d'éleveurs) et les assureurs exigent pourtant une procédure. Le standard de fait :

1. **Fiche de réclamation** unique (produit, lot, date, client, résultat observé).
2. **Critère de décision** : faux positif / faux négatif / défaut de conformité / défaut d'usage.
3. **Délai d'analyse** (ex. 30 jours) et **délai de notification au fabricant**.
4. **Procédure de retrait** (qui décide, qui informe, qui récupère, quel sort pour les stocks).
5. **Registre** conservé, avec **traçabilité par lot**.
6. **Rapport annuel** de vigilance : c'est le document qui rassure un acheteur institutionnel.

---

## 6. Panier 2 — Compléments alimentaires et nutrition animale

### 6.1 Le vocabulaire réglementaire (à ne pas confondre avec le droit humain)

Il n'existe **pas** de notion UE de « complément alimentaire pour animaux » calquée sur la directive 2002/46/CE (qui est humaine). Le droit de l'alimentation animale raisonne en :

| Notion | Contenu | Base |
|---|---|---|
| **Aliment pour animaux (*feed*)** | Toute substance ou produit destiné à l'alimentation orale des animaux | Règl. (CE) 178/2002 (définition) — **[A]** sur la numérotation exacte de l'article |
| **Aliment composé** | Mélange d'au moins deux matières premières, avec ou sans additifs, sous forme d'**aliment complet** ou **complémentaire** | Règl. (CE) 767/2009 — **[V]** via la page « Feed marketing » de la Commission |
| **Aliment complémentaire** | Aliment composé à forte teneur en certaines substances, suffisant pour une ration journalière **seulement** en combinaison avec d'autres aliments | Règl. (CE) 767/2009 — **[V]** |
| **Additif** | Substance/micro-organisme/préparation ajouté à l'aliment, relevant des catégories autorisées | Règl. (CE) 1831/2003 |
| **Aliment diététique** (destiné à des fins nutritionnelles particulières) | Usages autorisés listés limitativement | Règl. (UE) 2020/354 (liste des usages autorisés pour pets et animaux de rente) — **[V]** |
| **Pré-mélange** | Mélange d'additifs ou d'additifs + matières premières servant à la fabrication d'aliments composés | Règl. (CE) 1831/2003 — **[V]** via audit DG SANTE |

**Point clé** : un « complément de nutrition » pour chien ou chat est un **aliment composé complémentaire** (ou un additif/pré-mélange s'il est vendu comme tel). Il relève donc du **droit de l'alimentation animale**, **pas** du droit des médicaments — **tant qu'il ne revendique pas d'effet thérapeutique**.

### 6.2 Allégations : le cœur du risque (art. 13 du règl. 767/2009)

L'art. 13 du règl. (CE) 767/2009 s'intitule **« Claims »** **[V]** :

- **13(1)** — l'étiquetage et la présentation peuvent attirer l'attention sur la présence/absence d'une substance, une caractéristique ou un processus nutritionnel spécifique, ou une fonction spécifique, **à condition** que : (a) l'allégation soit **objective**, **vérifiable par les autorités compétentes** et **compréhensible par l'utilisateur** ; (b) [conditions complémentaires] **[V]** (extrait EUR-Lex).
- **13(2)** — l'exploitant responsable de l'étiquetage doit pouvoir fournir, à la demande de l'autorité, la **justification scientifique** de l'allégation (références publiques ou recherche interne documentée), **disponible au moment de la mise sur le marché** ; à défaut, l'allégation est **trompeuse** au sens de l'**art. 11** **[V]**.
- **13(3)(a)** — l'étiquetage et la présentation **ne peuvent pas** revendiquer qu'un aliment **prévient, traite ou guérit une maladie** — exception pour les **coccidiostatiques et histomonostats** autorisés au titre du règl. 1831/2003 ; l'exception ne couvre **pas** les allégations relatives à des déséquilibres nutritionnels **dès lors qu'un symptôme pathologique y est associé** **[V]**.
- **13(3)(b)** — interdiction de revendiquer un **objet nutritionnel particulier** hors des usages listés (→ règl. (UE) 2020/354).

**Ce que cela implique pour VETALYX** : il n'existe **pas**, en alimentation animale, d'équivalent du règlement (CE) 1924/2006 sur les allégations de santé humaines (qui vise les denrées destinées à l'homme) **[A]** — donc **pas de liste positive UE d'allégations autorisées** pour l'aliment animal, mais une **obligation de substantiation à la demande** et une **interdiction absolue des allégations maladie**. C'est un régime plus souple en apparence, **plus dangereux en pratique** : la frontière n'est pas dans une liste, elle est dans la **formulation** et dans la **preuve** que l'on détient.

**Le test de formulation à appliquer** (trois questions) :
1. La phrase désigne-t-elle une **maladie** ou un **symptôme** (« dermatite », « arthrose », « insuffisance rénale », « diarrhée ») ? → **interdit** en aliment.
2. La phrase décrit-elle une **fonction physiologique normale** (« soutient la barrière cutanée », « contribue au confort articulaire ») ? → **licite si substantiée**.
3. La phrase promet-elle un **résultat thérapeutique** (« soulage », « soigne », « élimine ») ? → **requalification en médicament** par présentation (art. 4(1)(a) du règl. 2019/6), et non simple infraction d'étiquetage.

### 6.3 Additifs : autorisation préalable et registre

- **Art. 3(1) du règl. (CE) 1831/2003** : « *No person shall place on the market, process or use a feed additive unless: (a) it is covered by an authorisation granted in accordance with this Regulation; (b) the conditions for use … are met; and (c) the conditions on labelling … are met.* » **[V]**
- **Art. 16 du règl. (CE) 1831/2003** (étiquetage) : un additif ou un pré-mélange ne peut être mis sur le marché que si son emballage est étiqueté **sous la responsabilité d'un producteur, conditionneur, importateur, vendeur ou distributeur établi dans la Communauté**, avec les mentions exigées, dans la ou les langues nationales de l'État membre de commercialisation **[V]** (extrait verbatim).
- **Registre UE des additifs** : la Commission tient le registre ; **vérifier chaque additif, sa catégorie fonctionnelle, son espèce cible, son taux maximal et son délai de retrait** avant tout référencement **[V]** (existence du registre confirmée par la page Commission et les audits DG SANTE).
- **Point de vigilance OEM** : un fournisseur qui annonce « prébiotique/probiotique » sans que la souche soit **autorisée comme additif** pour l'espèce cible place VETALYX en infraction **par ricochet** (produit non conforme, retrait, responsabilité).

### 6.4 Codes de bonnes pratiques et documents de référence (utiles en OEM pet food)

- **Code de bonnes pratiques d'étiquetage des aliments pour animaux de compagnie** : titre et référence publiés au JO par la Commission conformément à l'**art. 26** du règl. 767/2009 (JO C 358, 2011, p. 49), **mis à jour et approuvé en septembre 2018** par le comité permanent (section nutrition animale), avec le « *Guide to good practice for the manufacture of safe pet foods* » et les « *Nutritional Guidelines for cats and dogs* » **[V]**.
- **Recommandation 2011/25/UE** de la Commission : lignes directrices pour **distinguer** matières premières, additifs, **produits biocides** et **médicaments vétérinaires** — document de référence à utiliser pour documenter une qualification **[V]** (renvoi officiel depuis la page « Feed marketing »).
- **Catalogue des matières premières** : règl. (UE) n° 68/2013 **[V]** (renvoi officiel).
- **Hygiène** : règl. (CE) 183/2005 (agrément/enregistrement des établissements) ; **contrôles officiels** : règl. (UE) 2017/625 **[A]** (à confirmer sur texte pour la formulation exacte).

### 6.5 Autorité compétente en Belgique

- **FAVV / AFSCA** (Agence fédérale pour la sécurité de la chaîne alimentaire) est l'autorité compétente pour l'**alimentation animale** : enregistrement/agrément des établissements, contrôles, certification à l'export. Ses pages « alimentation animale » et « exportation — aliments pour animaux » documentent le régime [pages consultées via index de recherche ; **accès direct partiellement bloqué par un challenge anti-bot ce jour — [V] sur l'existence et l'attribution, [A] sur le détail des procédures]**.
- **Conséquence pratique** : une usine européenne qui fabrique pour VETALYX doit être **enregistrée/agréée** comme exploitant du secteur de l'alimentation animale, et son numéro d'agrément doit figurer au dossier fournisseur.

---

## 7. Panier 3 — Biocides : le piège des sprays et shampooings antiparasitaires

Beaucoup de produits « santé large spectre » pour animaux sont, en réalité, des **biocides** ou des **médicaments**, jamais des « produits de soin neutres ».

| Règle | Contenu | Source |
|---|---|---|
| Autorisation | « *Biocidal products shall not be made available on the market or used unless authorised in accordance with this Regulation* » | art. 17(1) règl. (UE) 528/2012 **[V]** |
| Champ | Les produits sont classés par **types de produits** (annexe V) : **PT 18** = insecticides, acaricides et produits de lutte contre les autres arthropodes ; **PT 19** = répulsifs et attractifs | annexe V **[V]** |
| Demande | La demande d'autorisation est introduite par ou pour le compte du futur **titulaire de l'autorisation** | art. 17(2) **[V]** |

**Grille CMDv (à appliquer telle quelle)** **[V]** :

| Produit | Qualification CMDv |
|---|---|
| Désinfectant pour locaux/matériel, **sans contact** avec l'animal | **Biocide** |
| Désinfectant sur la peau de l'animal, **hygiène générale** | **Biocide** (528/2012) |
| Désinfectant pour **plaies** ou préparation de site opératoire | Peut être **médicament vétérinaire** (prévention d'infection) |
| **Shampooings, savons, sprays d'hygiène** (nettoyage, toilettage) | **Pas** médicament — **sauf s'ils mentionnent une indication** (« traite la pyodermite ») |
| Produit indiqué pour **traiter ou prévenir puces et tiques** | **Médicament vétérinaire** |
| Substance active **connue pour tuer** les ectoparasites, utilisée sur l'animal, **même sans allégation** | **Peut** être médicament |
| Spray/poudre pour **literie, tapis, locaux** | **Biocide** |

**Conséquence de l'art. 3 du règl. 2019/6** : si le produit est à la fois biocide et médicament, **le régime médicament prévaut** **[V\*]**. Autrement dit, ajouter un claim thérapeutique à un biocide autorisé ne « bascule » pas le produit dans un régime plus souple : cela le fait **sortir** du régime biocide et **entrer** dans le régime médicament (AMM requise).

---

## 8. Panier 5 — « Rien de tout cela » : le droit commun

Pour un shampooing d'hygiène, un baume, un collier non actif, un accessoire « bien-être » sans allégation, le cadre est :

1. **Règl. (UE) 2023/988 (GPSR)** : sécurité générale, obligations des acteurs économiques, identification du responsable dans l'UE, information du consommateur, retrait/rappel, obligation de signalement des produits dangereux via le portail Safety Business Gateway **[A]** (mécanismes à confirmer article par article).
2. **Directive 2005/29/CE** : interdiction des pratiques trompeuses — c'est **ici** que se joue le risque lorsqu'on écrit « cliniquement prouvé » ou « recommandé par les vétérinaires » sans preuve.
3. **Directive 85/374/CEE** : responsabilité du fait des produits défectueux (le distributeur qui appose sa marque est assimilé au producteur — **point [A]** à vérifier sur la version consolidée, la révision 2024 étant en cours de transposition).
4. **Droit national** de la sécurité des produits et de la loyauté commerciale.

**Avantage** : pas d'autorisation préalable, time-to-market immédiat.
**Risque** : aucune autorité ne valide le produit, donc **aucune protection** en cas de contentieux — et la requalification en médicament reste possible **a posteriori**, avec retrait du marché.

---

## 9. Le positionnement « santé à large spectre » : analyse de risque

C'est la question stratégique la plus importante du dossier, parce qu'elle détermine **tout le reste** du montage.

| Formulation envisagée | Panier | Verdict |
|---|---|---|
| « Soutient l'immunité naturelle » (aliment, avec substantiation) | 2 | **OK**, si données disponibles à la demande (art. 13(2)) |
| « Renforce les défenses **et prévient les infections** » | 1 | **Requalification** : « prévient une maladie » = art. 4(1)(a) |
| « Santé globale du chien » (marque ombrelle, sans claim produit) | 5 / 2 | **Zone grise** : dépend du claim produit, pas de la marque |
| « Large spectre antiparasitaire » | 1 ou 3 | **Médicament** si l'animal est traité (CMDv) ; **biocide** si l'environnement |
| « Protège contre les puces et les tiques » | 1 | **Médicament** (CMDv, ectoparasiticides) |
| « Hygiène et confort cutané » (shampooing) | 5 | **OK** si aucune indication médicale |
| « Apaise les démangeaisons liées à la dermatite » | 1 | **Requalification** : « dermatite » = maladie |
| « Test de dépistage précoce de l'infection à X » | 4 | **OK** (diagnostic in vitro) |
| « Notre test permet de traiter plus tôt et d'éviter la maladie » | 4 (limite) | **Zone rouge** : le claim « éviter la maladie » peut être lu comme préventif → à faire valider |

**Trois recommandations structurelles** :
1. **Séparer les univers de marque** : une marque « aliment/soin » et une marque « médicament » distinctes, pour éviter que la marque ombrelle ne « contamine » les produits non médicamenteux (et inversement, cf. art. 119(3) qui interdit de suggérer qu'un médicament est un aliment).
2. **Faire qualifier les claims avant le packaging**, pas après : la CMDv peut rendre un avis (non contraignant mais largement suivi), et une autorité nationale rend la décision **contraignante** **[V]**.
3. **Documenter la frontière** dans un « claims book » par produit : c'est la pièce qu'un régulateur ou un client demandera en premier.

---

## 10. Rôles dans un montage OEM : qui porte quoi, selon le panier

**Constat de départ** : « fabricant », « importateur », « distributeur » n'ont **pas** de définition UE unique applicable aux produits vétérinaires. Chaque panier a ses propres notions. Voici la matrice de décision.

| Panier | Qui peut être « titulaire » de l'autorisation ? | Rôle de VETALYX en private label | Rôle de VETALYX en simple distribution | Obligation pivot |
|---|---|---|---|---|
| **1. Médicament** | Demandeur **établi dans l'UE** (art. 5(4)) | **Titulaire d'AMM** (via art. 21) → pharmacovigilance, approvisionnement, publicité | **Grossiste** → autorisation de distribution en gros (art. 99) + personne responsable (art. 101(3)) | AMM + lettre d'accès |
| **2. Aliment / additif** | Pas d'autorisation produit ; l'additif doit être autorisé | **Exploitant du secteur de l'alimentation animale** (enregistré/agréé), responsable de l'étiquetage (art. 13(2), 1831/2003 art. 16) | Même régime : la responsabilité d'étiquetage suit celui qui appose son nom | Enregistrement FAVV + additifs autorisés |
| **3. Biocide** | **Titulaire de l'autorisation de produit** (art. 17(1)) | Peut être titulaire (autorisation par produit / famille) ou simple distributeur d'un produit autorisé | Distributeur d'un produit autorisé : vérifier l'**autorisation existante** et la couverture des usages revendiqués | Autorisation biocide + n° d'autorisation sur l'étiquette |
| **4. Dispositif / test** | **Personne** : pas d'autorisation | **Propriétaire de marque** = responsable de fait ; le fabricant reste responsable de la conception | Distributeur | **Contrat + GPSR** |
| **5. Autre produit de soin** | Personne | **Responsable de la mise sur le marché** (GPSR) | Distributeur | GPSR |

**Les trois montages OEM possibles, du moins au plus engageant** :

| Montage | Description | Ce que VETALYX assume | Faisabilité |
|---|---|---|---|
| **A. Marque blanche simple** | Le fabricant garde son AMM/autorisation, VETALYX revend sous sa marque **de distribution**, packaging co-brandé | Responsabilité commerciale, conformité de l'étiquetage qu'il appose | **Le plus rapide.** Attention : sur un médicament, l'étiquette doit rester conforme au RCP et l'AMM reste au nom du fabricant → la marque de VETALYX ne peut pas remplacer librement le nom du titulaire **[A]** (à valider avec l'autorité) |
| **B. Private label avec AMM propre (medicament)** | Lettre d'accès (art. 21) + seconde AMM au nom de VETALYX | **Tout** : PV, approvisionnement, publicité, variations | **Faisable** mais 6-18 mois et coût de dossier réglementaire |
| **C. Licence de marque / distribution exclusive** | Le fabricant reste titulaire ; VETALYX détient l'exclusivité territoriale | Responsabilité contractuelle, pas réglementaire | **Le plus sûr juridiquement**, le moins « propriétaire » de l'actif |

---

## 11. Liste de contrôle avant de référencer un produit OEM européen

**Mode d'emploi** : chaque ligne est un **point bloquant** (B) ou **à documenter** (D). Un produit ne doit pas entrer en catalogue tant que les lignes **B** ne sont pas toutes au vert.

### 11.1 Qualification (à faire avant tout le reste)

| # | Question | Preuve à obtenir | Type |
|---|---|---|---|
| 1 | Le produit contient-il une substance ? (art. 4(2)) | Fiche de composition complète | B |
| 2 | Le **packaging + notice + site + argumentaire** contiennent-ils un mot renvoyant à une maladie, un symptôme, un traitement, une prévention ? | Revue de tous les textes, y compris fiches commerciales et posts réseaux sociaux | **B** |
| 3 | Le produit est-il destiné à être **ingéré** ? | Mode d'administration | B |
| 4 | Revendique-t-il un effet **insecticide/repellent/désinfectant** ? | Liste des claims | B |
| 5 | Existe-t-il un **avis écrit** de qualification (autorité nationale ou, à défaut, analyse juridique documentée) ? | Courrier/avis ou memo signé | B (pour tout produit limite) |

### 11.2 Si médicament vétérinaire

| # | Question | Preuve | Type |
|---|---|---|---|
| 6 | Le fabricant est-il **titulaire d'une AMM** pour ce produit, dans au moins un État membre ? | Copie de la décision + n° d'AMM + pays | B |
| 7 | Accepte-t-il de fournir une **lettre d'accès** (art. 21) ? | Projet de lettre signé | B |
| 8 | Le produit est-il **sous prescription** (art. 34) ? Si oui, le canal de vente est-il compatible ? | RCP / décision de classification | B |
| 9 | Pour les **NAC** : le pays visé applique-t-il l'art. 5(6) ? (Belgique = **non**, à ce jour) | Tableau CMDv à jour + confirmation de l'autorité | B |
| 10 | Qui sera **titulaire** de l'AMM private label, et cette entité est-elle **établie dans l'UE** (art. 5(4)) ? | Kbis/statuts de l'entité UE | B |
| 11 | Le **système de pharmacovigilance** et le **représentant local** sont-ils budgétés (art. 76-77) ? | Procédure PV + nomination | B |
| 12 | VETALYX a-t-il l'**autorisation de distribution en gros** (art. 99) s'il distribue ? | Autorisation | B |
| 13 | Le site de vente respecte-t-il l'**art. 104** (pas de vente à distance de produits sous prescription) ? | Audit du tunnel de vente | B |
| 14 | Les textes marketing respectent-ils l'**art. 119** (pas de suggestion « aliment » ou « biocide », conformité au RCP, pas d'exagération) ? | Revue marketing signée | B |

### 11.3 Si aliment / complément

| # | Question | Preuve | Type |
|---|---|---|---|
| 15 | Chaque **additif** est-il au **registre UE**, pour l'**espèce cible**, au **taux** utilisé ? | Capture du registre + FDS | B |
| 16 | Les **allégations** sont-elles **objectives, vérifiables, compréhensibles** (art. 13(1)) ? | Claims book | B |
| 17 | La **justification scientifique** est-elle disponible **au moment de la mise sur le marché** (art. 13(2)) ? | Dossier scientifique | B |
| 18 | Aucune allégation ne revendique de **prévenir, traiter ou guérir** une maladie (art. 13(3)(a)) ? | Revue ligne à ligne | B |
| 19 | Le produit revendique-t-il un **objet nutritionnel particulier** ? Si oui, l'usage est-il listé au **règl. (UE) 2020/354** ? | Décision/usage listé | B |
| 20 | L'établissement fabricant est-il **enregistré/agréé** (règl. (CE) 183/2005) et identifiable ? | Numéro d'agrément | B |
| 21 | L'**étiquetage** respecte-t-il les mentions obligatoires et le **Code de bonnes pratiques d'étiquetage pet food** ? | Maquette validée | D |
| 22 | Le fabricant est-il en mesure d'assumer la **responsabilité d'étiquetage** (art. 16, 1831/2003) ? | Clause contractuelle | D |

### 11.4 Si biocide

| # | Question | Preuve | Type |
|---|---|---|---|
| 23 | Le produit dispose-t-il d'une **autorisation** (art. 17(1)) couvrant **le type de produit** et **les usages** revendiqués ? | Autorisation + n° | B |
| 24 | L'**État membre** de commercialisation est-il couvert par cette autorisation (autorisation nationale / reconnaissance mutuelle / autorisation Union) ? | Périmètre de l'autorisation | B |
| 25 | Le produit ne porte **aucun claim thérapeutique** (sinon → médicament, art. 3) ? | Claims book | B |

### 11.5 Si dispositif / test de diagnostic

| # | Question | Preuve | Type |
|---|---|---|---|
| 26 | Le produit est-il bien **in vitro** (échantillon prélevé) et non **administré à l'animal** ? | Protocole d'utilisation | B |
| 27 | Le fabricant fournit-il un **dossier de performance** (sensibilité, spécificité, limite de détection, reproductibilité) et la **méthode de référence** utilisée ? | Rapport d'étude | B |
| 28 | Le fabricant fournit-il un **système qualité** documenté (ISO 13485 ou équivalent) et la **traçabilité des lots** ? | Certificat + procédure | D |
| 29 | Une **procédure de vigilance** contractuelle est-elle en place (réclamation → analyse → retrait) ? | Procédure + clause | B |
| 30 | Le packaging évite-t-il toute mention **CE / dispositif médical** trompeuse ? | Maquette | B |
| 31 | L'**étiquetage** identifie-t-il un **acteur économique responsable dans l'UE** (GPSR) ? | Maquette | D |
| 32 | Le produit est-il vendu à des **professionnels** ou à des **consommateurs** (impact GPSR et information) ? | Canal | D |
| 33 | Les **allégations de performance** sont-elles strictement limitées aux données fournies ? | Claims book | B |

### 11.6 Transverse (tous paniers)

| # | Question | Preuve | Type |
|---|---|---|---|
| 34 | Le fabricant est-il **établi dans l'UE** (ou le produit fabriqué dans l'UE) et cela est-il documenté ? | Facture, certificat d'origine, audit | B |
| 35 | Le contrat OEM contient-il : répartition de responsabilité, accès au dossier technique, notification d'incident, retrait de lot, changement de formule, propriété des données ? | Contrat signé | **B** |
| 36 | Une **assurance RC produit** couvre-t-elle le produit et le marché visés ? | Attestation | B |
| 37 | La **traçabilité** (lots, fournisseurs, clients) est-elle opérationnelle ? | Procédure | D |
| 38 | Le **nom et l'adresse** de l'acteur responsable figurent-ils sur l'étiquette ? | Maquette | B |
| 39 | Les **traductions** de l'étiquette sont-elles validées par État membre visé ? | Fichiers par langue | B |
| 40 | Une **veille** est-elle en place (changement de statut art. 5(6), nouvelles lignes directrices CMDv, évolution des additifs) ? | Abonnement/processus | D |

---

## 12. Zones grises, points à confirmer, et procédure de vérification

### 12.1 Ce qui est solide [V] / [V\*]

- Définition du médicament vétérinaire et exclusion des objets sans substance (art. 4).
- AMM obligatoire, réservée à un titulaire **établi dans l'UE**, sans limite de durée (art. 5).
- Mécanique du private label par **lettre d'accès** (art. 21).
- Classification prescription / non-prescription et liste des catégories d'office sous prescription (art. 34).
- Distribution en gros : autorisation, établissement UE, personne responsable, bonnes pratiques (art. 99, 101), détail régi par le droit national (art. 103), vente à distance limitée aux non-prescription (art. 104).
- Publicité : interdiction de suggérer qu'un médicament est un aliment ou un biocide (art. 119(3)) ; publicité des POM réservée aux professionnels (art. 120).
- Pharmacovigilance : 30 jours, système, master file, représentant local (art. 76-77).
- Prévalence du règlement 2019/6 en cas de conflit avec 528/2012 et 1831/2003 (art. 3).
- MDR « for human use » (art. 1(1)) ; IVDR limité aux échantillons d'origine humaine.
- Statut art. 5(6) par pays, dont **Belgique = en attente** (tableau CMDv du 16.10.2025).
- Grille CMDv shampooings / désinfectants / ectoparasiticides.
- Aliments : art. 13 (allégations, substantiation, interdiction des claims maladie), art. 3(1) et 16 du règl. 1831/2003, existence du registre des additifs, règl. 2020/354, Code de bonnes pratiques pet food, Recommandation 2011/25/UE.
- Biocides : art. 17(1), types de produits 18 et 19 (annexe V).
- GPSR : exclusions de l'art. 2(2) (médicaments, aliments, aliments pour animaux).

### 12.2 Ce qui reste [A] — à confirmer avant de s'engager

1. **Contenu exact des art. 10 à 15** du règl. 2019/6 (mentions d'étiquetage obligatoires) : intitulés vérifiés, texte détaillé non extrait.
2. **Formulation exacte de l'art. 1(1) de l'IVDR** (le critère « human body » est vérifié via la définition de l'art. 2(2)).
3. **GPSR, art. 3 et 16** : obligations précises de l'importateur/distributeur et identification de l'acteur économique.
4. **Directive 85/374/CEE révisée** : assimilation du distributeur apposant sa marque au producteur — texte en évolution.
5. **Autorité biocide compétente en Belgique** et modalités d'autorisation (le paysage institutionnel n'a pas été vérifié dans cette session).
6. **Existence d'un cadre national belge spécifique aux dispositifs/tests vétérinaires** : **recherche négative**, à confirmer par une demande écrite à l'AFMPS.
7. **Régime des allégations en alimentation animale** : absence d'équivalent du règl. 1924/2006 — cohérent avec les textes, mais à confirmer par une note de la Commission ou une position d'autorité nationale.
8. **Numérotation exacte de l'article du règl. 178/2002** définissant l'aliment pour animaux.
9. **Co-branding sur une AMM existante** (montage A) : possibilité et limites de faire figurer la marque du distributeur sans nouvelle AMM — dépend de l'État membre.

### 12.3 Procédure de vérification par pays (à exécuter avant chaque lancement)

1. **Identifier l'autorité** médicament du pays dans la liste des autorités nationales compétentes tenue par la CMDv.
2. **Vérifier le statut art. 5(6)** dans le tableau CMDv (version à jour) — et **demander confirmation écrite** à l'autorité si le tableau dit « pending ».
3. **Vérifier l'autorité alimentation animale** (en Belgique : FAVV) et l'obligation d'enregistrement de l'établissement.
4. **Vérifier l'autorité biocide** et l'existence d'une autorisation couvrant l'usage.
5. **Vérifier s'il existe un texte national** sur les dispositifs/tests vétérinaires : recherche dans la base législative nationale + demande écrite à l'autorité santé animale.
6. **Consigner la réponse** dans le dossier produit (traçabilité de la diligence).

### 12.4 Les cinq risques à surveiller en continu

1. **Requalification par le marketing** : le risque n° 1, et le moins coûteux à éviter (revue des textes avant impression).
2. **Changement de statut art. 5(6)** : la Belgique peut publier sa réglementation à tout moment → un produit NAC « libre » peut devenir soumis à enregistrement du jour au lendemain.
3. **Additif retiré ou dose modifiée** : le registre UE évolue ; un produit conforme aujourd'hui peut ne plus l'être.
4. **Chaîne d'approvisionnement** : un fabricant qui change de formule ou de site de production sans prévenir invalide les données de performance et l'étiquetage.
5. **Responsabilité de fait du propriétaire de marque** : même sans obligation légale (dispositifs), le marché et les assureurs attribuent la responsabilité à celui dont le nom est sur la boîte.

---

## 13. Sources officielles consultées

**Statut d'accès** : ✅ = page/PDF ouvert et lu ce jour ; ⚠️ = accès direct bloqué (WAF/anti-bot) mais contenu vérifié par extrait indexé ou reproduction verbatim ; 🔒 = lien canonique non ouvert (blocage EUR-Lex), contenu vérifié par copie du JO ou par citation concordante.

| Réf. | Source | URL | Statut |
|---|---|---|---|
| S1 | Règl. (UE) 2019/6 — médicaments vétérinaires (texte intégral) | https://eur-lex.europa.eu/eli/reg/2019/6/oj | 🔒 (texte vérifié sur copie du JO : ✅ https://faolex.fao.org/docs/pdf/eur182870.pdf) |
| S2 | CMDv Borderline Working Group — FAQ 2024 | https://www.hma.eu/fileadmin/dateien/Veterinary_medicines/CMDv_Website/Procedural_guidance/Borderline_products/CMDv_Borderline_Working_Group_FAQ_2024_.pdf | ✅ |
| S3 | CMDv — *List of National requirements … article 5.6*, EMA/CMDv/329943/2025, 16.10.2025 | https://www.hma.eu/fileadmin/dateien/Veterinary_medicines/CMDv_Website/Procedural_guidance/Miscellaneous/List_of_the_national_requirements_for_the_registration_of_VMP_according_to_article_5.6_of_the_Regulation_2019.6_Oct.2025.pdf | ✅ |
| S4 | CMDv — Q&A sur l'art. 5(6), EMA/CMDv/310644/2023, 23.03.2023 | https://www.hma.eu/fileadmin/dateien/Veterinary_medicines/CMDv_Website/Procedural_guidance/Borderline_products/Public_QA-Query_with_answer_on_Art_5_6.pdf | ⚠️ (extrait indexé) |
| S5 | Règl. (UE) 2017/745 (MDR), art. 1(1) | https://eur-lex.europa.eu/eli/reg/2017/745/oj | ⚠️ (citation verbatim via extrait EUR-Lex) |
| S6 | Règl. (UE) 2017/746 (IVDR) | https://eur-lex.europa.eu/eli/reg/2017/746/oj | ⚠️ |
| S7 | Règl. (CE) 767/2009 — mise sur le marché et utilisation des aliments, art. 13 | https://eur-lex.europa.eu/eli/reg/2009/767/oj/eng | ⚠️ (art. 13 cité verbatim via extrait EUR-Lex) |
| S8 | Règl. (CE) 1831/2003 — additifs, art. 3 et 16 | https://eur-lex.europa.eu/eli/reg/2003/1831/oj | ⚠️ (extrait verbatim) |
| S9 | Règl. (UE) 528/2012 — biocides, art. 17(1) et annexe V | https://eur-lex.europa.eu/eli/reg/2012/528/oj/eng | ⚠️ (extrait verbatim) |
| S10 | Règl. (UE) 2023/988 — sécurité générale des produits, art. 2(2) | https://eur-lex.europa.eu/eli/reg/2023/988/oj | ⚠️ (liste d'exclusions concordante) |
| S11 | Commission européenne — *Feed marketing* (règl. 767/2009, codes de bonnes pratiques, règl. 2020/354, Recommandation 2011/25/UE, catalogue 68/2013) | https://food.ec.europa.eu/food-safety/animal-feed/feed-marketing_en | ✅ |
| S12 | Recommandation 2011/25/UE — lignes directrices de distinction matières premières / additifs / biocides / médicaments | https://eur-lex.europa.eu/eli/reco/2011/25/oj | 🔒 (renvoi officiel confirmé via S11) |
| S13 | AFMPS — portail médicaments vétérinaires (AMM, distribution, pharmacovigilance, inspections) | https://www.afmps.be/fr/veterinaire/medicaments/medicaments | ✅ |
| S14 | FAVV/AFSCA — alimentation animale | https://favv-afsca.be/fr/themes/animaux/production-animale/alimentation-animale/alimentation-animale-apercu-general | ⚠️ (challenge anti-bot ; existence et attribution confirmées par index) |
| S15 | EMA — *Veterinary regulatory: overview* (le mandat de l'EMA porte sur les médicaments, pas sur les dispositifs) | https://www.ema.europa.eu/en/veterinary-regulatory-overview | ✅ |
| S16 | Commission — *Code for good labelling practice of pet food*, JO C 358, 2011, p. 49 (art. 26 du règl. 767/2009) | renvoi via https://food.ec.europa.eu/food-safety/animal-feed/feed-marketing_en | ✅ |

**Ce que ces sources ne disent pas** (et qu'il ne faut donc pas leur faire dire) :
- Elles ne créent **aucun** régime UE des dispositifs médicaux vétérinaires.
- Elles ne reconnaissent **aucune** notion de « complément alimentaire » pour animaux au sens du droit humain.
- Elles ne donnent **aucune** liste d'allégations autorisées pour l'aliment animal.
- Elles ne dispensent **jamais** un produit pour chien ou chat d'AMM.

---

*Document produit en lecture seule sur les sources publiques listées ci-dessus. Les points marqués **[A]** doivent être tranchés par un juriste ou par une demande écrite à l'autorité compétente avant tout engagement commercial.*

