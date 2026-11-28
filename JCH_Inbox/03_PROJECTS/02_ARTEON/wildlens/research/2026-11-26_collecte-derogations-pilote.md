---
tags:
  - wildlens
  - constat
  - biodiversite
  - derogations
  - collecte-donnees
  - pilot
owner: "[[Dobby]]"
last_updated: 2026-11-26
---

# Collecte des dérogations « espèces protégées » — pilote & plan

> **Objectif JC :** répartition régionale des dérogations + classement par préfet (département).
> **État :** pas de base publique consolidée → collecte nécessaire. Pilote validé sur 2 sources.

---

## Constat préalable

Il n'existe **aucune base open data nationale** des dérogations « espèces protégées ». La donnée brute est dans l'outil interne de l'État **Onagre** (non ouvert). Le seul agrégat officiel public est le chiffre du Conseil d'État (1 700 déposées/an, >88 % accordées).

Ce qui est public, c'est le **grain individuel, dispersé**, sous deux formes complémentaires :

1. **Projets d'arrêtés soumis à participation du public** (pages préfecture, 21 jours) — ex. Var.
2. **Arrêtés signés** listés par les DREAL/préfectures — ex. DRIEAT Île-de-France (par département).

---

## Pilote validé (preuve de faisabilité)

### Var (83) — projets d'arrêtés de dérogation, 2026

Page « Dérogation espèces protégées » (participation du public), 3 pages paginées → **24 arrêtés listés** (janv.–oct. 2026). Domination écrasante de la **Tortue d'Hermann** (capture/enlèvement/translocation, porteurs ARTOC/SOPTOM/CRCC, liée à l'aménagement) + Posidonie, serpents, cormoran, etc.

| # | Date | Espèce / objet | Porteur |
|---|------|----------------|---------|
| 1 | 19/01/2026 | Puffin de Scopoli (perturbation) | PIM |
| 2 | 26/01/2026 | Serpents (capture/enlèvement/transport) | SOPTOM |
| 3 | 26/01/2026 | Cadavres serpents/lézards (enlèvement) | SOPTOM |
| 4 | 27/01/2026 | Cistude d'Europe (capture/enlèvement) | NATURALIA |
| 5 | 03/02/2026 | Tortues d'Hermann (capture/enlèvement) | CRCC-SOPTOM |
| 6 | 13/02/2026 | Hibou Grand-Duc (naturalisation/expo) | FDC83 |
| 7 | 24/03/2026 | Tortue d'Hermann (capture/enlèvement) | ENVOLIS |
| 8 | 16/04/2026 | Goéland (perturbation/stérilisation œufs) | NAVAL Group |
| 9 | 11/05/2026 | Posidonie (prélèvement scientifique) | P2A Développement |
| 10 | 11/05/2026 | Posidonie (prélèvement scientifique) | GIS Posidonie |
| 11 | 12/05/2026 | Discoglosse sarde (capture/enlèvement) | PNPC |
| 12 | 12/05/2026 | Tortue d'Hermann + Lézard | CD83 |
| 13 | 12/05/2026 | Tortue d'Hermann | CAPI/Rao — ARTOC |
| 14 | 12/05/2026 | Tortue d'Hermann | CAPI/Urki — ARTOC |
| 15 | 12/05/2026 | Tortue d'Hermann | SABATIER/Ulk — ARTOC |
| 16 | 18/05/2026 | Tortue d'Hermann | CAPI M/Ulk — ARTOC |
| 17 | 18/05/2026 | Tortues d'Hermann (translocation) | SOPTOM (RNNPM) |
| 18 | 26/05/2026 | Tortue d'Hermann | GAYRAUD/Volga — ARTOC |
| 19 | 07/07/2026 | Espèces végétales (prélèvement/transport) | SUEZ |
| 20 | 13/07/2026 | Tortue d'Hermann | CAPI/Loubard — ARTOC |
| 21 | 13/07/2026 | Tortue d'Hermann | SABATIER/Urki — ARTOC |
| 22 | 03/08/2026 | Coraux (capture/bouturage) | Ocean Quest France |
| 23 | 12/10/2026 | Alismatales (collecte/transport) | Jardin Botanique de Genève |
| 24 | 29/10/2026 | Grand Cormoran (régulation) | FVPPMA |

> ⚠️ **Limite** : cette page = projets soumis à participation du public **uniquement** (dérogations « séparées »). Les dérogations embarquées dans une autorisation environnementale passent par l'enquête publique et n'y figurent pas. 24 = sous-ensemble du flux réel du Var.

### Île-de-France — arrêtés signés (DRIEAT)

Page DRIEAT « Arrêtés de dérogation… projets d'aménagement », listés **par département** (75, 77, 78, 91, 92, 93, 94, 95) + interdépartementaux, sur 2012–2024 → **~40–50 arrêtés signés** (Ligne 17 Nord, RN 19, Altival, carrières, port fluvial…). Source : arrêtés signés, donc complémentaire de la précédente.

---

## Schéma de la base (définition)

Chaque arrêté → une ligne :

- `departement` (code + nom) — le préfet émetteur (classement « par préfet » = par département)
- `region` (agrégation)
- `date_publication`
- `especes` (liste)
- `porteur` (société/association/collectivité)
- `operation` (capture / destruction / perturbation / prélèvement / translocation / naturalisation…)
- `decision` (accordé / refusé — si visible)
- `source_type` (participation_public / arrêté_signé / RAA)
- `source_url`

---

## Plan national (à lancer)

1. **Araignée (collecte)** : script Python de scraping des 101 préfectures + 13 DREAL :
   - pages « Dérogation espèces protégées » (participation du public + arrêtés signés) ;
   - pagination SPIP/gouv (`(offset)/N`) ;
   - fallback RAA (PDF, OCR) pour les départements sans page dédiée.
   - Sortie : `derogations.csv` + log des départements couverts/vides.
2. **Sigma (analyse)** : répartition par région/département, classement par préfet, top espèces, top porteurs, tendances.
3. **Vega (restitution)** : tableau + carte régionale + note WildLens.

**Effort estimé** : collecte nationale ~plusieurs heures de run + itérations (formats hétérogènes, préfectures sans page dédiée). Résultat = **échantillon solide, pas recensement exhaustif** (l'exhaustivité est dans Onagre, fermé).

---

## Résultat pilote PACA (mesuré 26/11)

Test sur les 6 départements PACA avec le pattern standard `Publications/consultation-du-public/Derogation-especes-protegees` :

- **Couverture page dédiée : 2/6** — Var (83) et Alpes-Maritimes (06) ont une page exploitable ; Alpes-de-Haute-Provence (04), Hautes-Alpes (05), Bouches-du-Rhône (13), Vaucluse (84) **n'en ont pas** (au moins pas sous ce chemin).
- **33 arrêtés collectés** : Var 24 (2026, domination Tortue d'Hermann) + Alpes-Maritimes 9 (2025-2026, Bouquetin, goéland, CEN PACA, Crapaud épineux…).
- Script `scripts/collecte_derogations.py` robuste aux 2 formats (« Projet d'arrêté préfectoral… » et « Projet AP… »).

**Conclusion de couverture** : ~2/3 des départements n'ont pas de page « consultation du public » dédiée → le national complet exigera le **fallback RAA (PDF + OCR)** pour ces départements, sinon la base restera partielle.

### Détection nationale par pattern fixe — échec méthodologique (26/11)

Test automatisé du pattern `Publications/consultation-du-public/Derogation-especes-protegees` sur 96 départements métropolitains → **1/96 trouvé** (Alpes-Maritimes). **Artefact** : le Var ressort « NON » alors qu'on a collecté 24 arrêtés dessus — son chemin est `Actions-de-l-Etat/Environnement/…/Derogation-especes-protegees`.

**Conclusion réelle : il n'existe pas de chemin standard.** Les pages « dérogation espèces protégées » existent dans de nombreuses préfectures mais sous des arborescences différentes (consultation-du-public / Actions-de-l-Etat / Biodiversite-et-Nature…). → La détection fiable passe par **moteur de recherche** (`site:<dept>.gouv.fr "dérogation espèces protégées"`) département par département, pas par pattern fixe.

---

## Bilan final (26/11, soir)

**Collecte nationale exhaustive : non atteinte.** Délégation à un sous-agent → couverture 19/96 départements, divergence de méthode, pas de rapport final. Relance contrôlée → **33 arrêtés consolidés et vérifiés** (Var 23, Alpes-Maritimes 8, Calvados 1, Cher 1) dans `derogations.csv`.

**Constats de couverture mesurés :**
- ~1/3 des départements ont une page « consultation du public » listant des arrêtés de dérogation espèces protégées ; ~2/3 publient en RAA (PDF, non structuré) ou sans page dédiée.
- Le scraping par mot-clé « dérogation » capte du **bruit** (dérogations haies / PAC / cormorans / hélistation — pas des dérogations « espèces protégées » aménagement).

**Conclusion :** le classement national exhaustif par préfet est un chantier de **plusieurs heures d'itération + nettoyage manuel**, disproportionné pour un constat éditorial. Les chiffres agrégés vérifiés (Conseil d'État 1 700/an, >88 % ; SDES 1,56 %) restent le KPI le plus solide et le plus défendable.

---

## Synthèse d'enquête — approche, théories, pièges, roadmap

### Approche (en 5 temps)

1. Vérifier l'existence d'une base → aucune (Onagre fermé, data.gouv.fr sans dérogations).
2. Pilote de faisabilité (Var, Alpes-Maritimes) → script validé, 33 arrêtés.
3. Mesure de couverture par pattern fixe (96 depts) → échec : 1/96, artefact.
4. Délégation au sous-agent (détection nationale) → échec partiel : 19/96, divergence.
5. Consolidation contrôlée → 33 arrêtés vérifiés + constat de couverture.

### Théories testées (hypothèses → verdict)

- « Une base open data existe » → ❌ réfutée.
- « Un chemin standard existe » → ❌ réfutée (hétérogénéité).
- « Un pattern fixe suffit à détecter » → ❌ réfutée (1/96 artefact).
- « Un sous-agent autonome suffit » → ❌ partiellement (19/96).
- « Le KPI pertinent est agrégé, pas le détail par préfet » → ✅ confirmée.

### Pitfalls (pièges rencontrés)

1. **Pas de chemin standard** — arborescences hétérogènes.
2. **Faux positifs** — « dérogation » capture haies / PAC / cormorans / hélistation.
3. **Couverture partielle** — ~1/3 ont une page dédiée ; consultation ≠ enquête publique.
4. **Biais de dénominateur** — 88 % = accord sur demandes *déposées*, pas sur projets.
5. **Exhaustivité enfermée** — la donnée complète est dans Onagre.
6. **Formats non structurés** — RAA PDF, OCR nécessaire.
7. **Délégation sous-agent divergente** — réinvente au lieu de suivre le brief.

### Ce qu'il faudrait pour avancer (roadmap)

1. Détection par **moteur de recherche** (`site:<dept>.gouv.fr "dérogation espèces protégées"`), en lots de ~10, pas de pattern fixe.
2. **Triage/classification** des faux positifs (dérogation « espèces protégées » vs agricoles/piscicoles).
3. **Fallback RAA (PDF + OCR)** pour les ~2/3 non couverts — le vrai gros du travail.
4. **Itération dédiée de plusieurs heures** avec supervision, pas un « lance et oublie ».
5. **Accepter un échantillon**, pas un recensement (exhaustivité inatteignable publiquement).
6. **Pour publier maintenant** : chiffres agrégés vérifiés (88 %, 1 700/an, 1,56 %, 1163/289) = le KPI. Classement par préfet = raffinement ultérieur.

**Constat de fond** : la donnée existe mais l'État la concentre sans la publier — la collecte n'est pas un problème technique, c'est un problème de transparence.

---

## Voir aussi

- [[WildLens]] — section ② « Le Constat »
- `2026-11-26_constat-prefets-protection-destruction-nature.md` (le constat factuel)
- [[Araignée]] / [[Sigma]] / [[Vega]] — collecte, analyse, restitution
