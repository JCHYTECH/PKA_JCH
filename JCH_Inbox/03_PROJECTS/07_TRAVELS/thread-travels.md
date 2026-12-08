# Thread — TRAVELS

> Living document — mis à jour par Dobby 🦉 en fin de session.
> **Dernière mise à jour** : 2026-12-06 — BOM v11 finalisée + fiche ornitho hiver (eBird) pour le roadtrip Moselle
> **Statut** : 🟢 actif — pipeline DÉCOUVERTES en fonctionnement continu

---

## Vue d'ensemble

Voyages et logistique van. Vecteur principal : **Lupo**, Westfalia Kelsey 2026
(Ford Transit Custom). Quatre axes : destinations, logistique vanlife,
pipeline **DÉCOUVERTES** (lieux captés via Telegram → fiches), et **Lupo Planner**
(carte de voyage importable).

Responsable : [[Cigogne]] 🦩 — Vanlife Travel Planner & Experience Curator

---

## État actuel

| Axe | Statut | Détail |
|-----|--------|--------|
| DÉCOUVERTES — collecteur | 🟡 | Telegram mis en silence (plist `.disabled`) ; nouveau canal Apple Photos via `scripts/photos_pull.py` (album `SITES`) |
| DÉCOUVERTES — fiches validées | 🟢 | **754 lieux** validés dans `validated_places/` (+17 le 02/12) |
| DÉCOUVERTES — file d'attente | 🟢 | **695 éléments** en `queue/` (journal historique), dont **635 analysés**. Reste réel : 46 `skipped` + 5 `rejected` + 9 `parked_routes` |
| Lupo Planner | 🟢 | `lupo-planner-import.json` (214 Ko, **591 spots**) généré le 28/11 |
| Fiches destinations | 🟢 | `VANLIFE/destinations/` — format `.md` canonique |
| Logistique stationnement | 🟢 | `VANLIFE/logistique/` — camping-scout, méthodologie |
| Voyages réalisés | ✅ | Italie (21/08–19/09), Wadden (30/06) dans `VANLIFE/TRIPS/` |
| Van — équipement | 🟢 | **Inventaire matériel créé** (`LUPO/inventaire-materiel.csv` + `-taxonomie.md`) ; meuble banquette **v11** (91×57,5×25,7 cm — profondeur 575) ; **plan de découpe caisson A v11 prêt** (kerf 3 mm) ; boîte vélo pliant ADO (plan v1) |

**Volumétrie** : 729 fichiers `.md`, 726 Mo — le projet le plus volumineux du
workspace PKA.

---

## Décisions clés

| Date | Décision | Contexte |
|------|----------|----------|
| 2026-12-06 | Cornière U **commandée** : `20×15×20×1,5` (6060 T6), 6× **580 mm brut** — hauteur 15, jour 12 | alupourtous.com · remplace « jour 11 / branche 2,5 / hauteur 16 » — caisson total 256,1 mm |
| 2026-12-06 | VHB **commandé** : 3M **GPH-110GF** (19 mm × 11 m) — remplace 4941 (variante haute température) | Amazon.com.be · BOM item #3 |
| 2026-12-06 | Primaire : AP115 corrigé → **AP111**, puis **abandonné** — nettoyage **IPA seul** (alu thermolaqué propre + GPH-110GF suffisent) | BOM item #4 remplacé par IPA |
| 2026-12-06 | Fermeture volets : **aimants à pot GTN-20 (Ø20 mm, M4)** + écrou T M4 + contre-plaque acier — remplace les loquets à bascule | Supermagnete · BOM items #9-11 |
| 2026-12-06 | Calage panneaux : **corde EPDM pleine 70 Shore Ø3,5 mm** (jeu 3 mm rainure 6 mm) | BOM item #12 |
| 2026-12-06 | Fiche ornitho hiver `moselle_v2_ornitho-hiver.md` (eBird DE réel + listes LU/FR documentées) | complète `moselle_v2.md` pour le départ 13/12 |
| 2026-12-04 | Meuble banquette **v10 DESIGN FINAL** : 3 caissons 340+285+285 ×550×257 mm, cornières U (jour 11) + VHB 4941/AP115, assise HPL compact 10 mm, panneaux Alupanel 3 mm | Dossier complet (brief CAD, BOM, STEP/STL, plan découpe, 3 vues PNG) — v9 archivé |
| 2026-12-05 | Plan de découpe caisson A : kerf 3 mm **pris dans la chute**, cotes nominales exactes (550/300/245/200 mm) — ne pas raccourcir à 298,5 mm | `meuble-banquette-v10-plan-decoupe-caisson-A.md` (10 barres 60 cm) |
| 2026-12-05 | Profondeur caisson **550 → 575 mm** (+25 mm) sur **les 3 caissons** : rails profondeur + cornières U + assise + fond/côtés recalculés → **v11** | `meuble-banquette-v11.md` + `meuble-banquette-v11-plan-decoupe-caisson-A.md` |
| 2026-12-05 | Panneaux fixes **option B** : fond + côtés à cotes **intérieures + 12 mm** (2 × 6 mm de rainure engagée) ; volets/assise inchangés ; joint contre le jeu 3 mm (rainure 6 vs panneau 3) | `meuble-banquette-v11.md` §5 |
| 2026-12-05 | Roadtrip Moselle : **départ 13 décembre 2026**, retour non fixé + section « Hiver » ajoutée (marchés de Noël, neige, froid, jours courts, migration passée) | `moselle_koblenz_a_la_source.md` |
| 2026-12-05 | Roadtrip Moselle **fusionné Dobby + Cigogne** : fiche Cigogne (8 nuits, hiver, Umweltplakette, thermes) adoptée comme référence + **Haff Réimech** réinjecté depuis Dobby | `moselle_koblenz_a_la_source.md` |
| 2026-12-05 | Roadtrip Moselle **v2 — circuit en boucle** (Schengen → source → Ballon d'Alsace → Koblenz → vallée → Schengen, ≈ 1 353 km réels) : cadrage préalable (étape 0) + session Cigogne + OSRM/KML/PDF ; **v1 effacée** | `Moselle_v2/` (fiche + KML + carte + PDF) |
| 2026-12-04 | Roadtrip Moselle : passage en « rythme libre » (suppression de toute durée/horaire/J1-J4) + priorité photo sur les cabanes d'observation | Réécriture complète du `.md` + HTML ; règle « cabane/observatoire = signal de spot photo wildlife » |
| 2026-11-30 | Inventaire matériel Lupo : taxonomie à 4 axes orthogonaux (famille · alimentation · saison · localisation), CSV canonique séparateur `;` | `LUPO/inventaire-materiel.csv` (40 items techniques) + `LUPO/inventaire-materiel-taxonomie.md` |
| 2026-11-12 | SELPHY CP1300 : alimentation 12V du van — boost DC-DC 12V→24V retenu | Fiche + BOM dans `LUPO/TECHNIQUES/ELECTRICITE/selphy-cp1300-alimentation-12v.md` ; écartés 30V et 220V AC |
| 2026-10-19 | Lupo Planner synchronisé avec DÉCOUVERTES | Import JSON généré |
| 2026-10-04 | INDEX restructuré | 4 axes clarifiés |
| 2026-08-21 | Voyage Italie documenté | 21/08 → 19/09 |

---

## TTD — Pending

- [ ] **P2 · — · (Cigogne + Dobby)** Traiter 36 `skipped` (OCR échoué → vision forcée) + 9 `parked_routes` + 5 `rejected`
- [ ] **P2 · — · (JC + Dobby)** Maquette boîte vélo pliant → marquer axes/boîtier/chainring → valider encoches
- [ ] **P2 · — · (JC + Dobby)** Compléter l'inventaire matériel : colonnes `localisation` + `saison`, puis les 8 familles non techniques (éclairage, chauffage/clim, cuisine, couchage, camping, outillage, sport, divers)
- [x] **P1 · — · (Dobby)** ✅ Enrichissement roadtrip ← Découvertes : `bin/pka-roadtrip-enrich` (détour routier ≤ 20 km via OSRM, dédoublonnage GPS fiche, exclusion GPS suspects). Premier run Moselle : 6 POI → `Moselle_v2_trajet.decouvertes.md` + `.geojson`.
- [x] **P2 · — · (Dobby)** ✅ Fusion section Découvertes dans `moselle_v2.md` (## 13) + carte Leaflet `Moselle_v2_trajet.decouvertes.html` (tracé + 6 POI)
- [x] **P2 · — · (Dobby)** ✅ GPS corrigés en base : Gengenbach → 48.4035,8.0153 ; Forêt-Noire → 48.5070,8.3720 (Nominatim/OSM)
- [x] **P2 · second temps · (Dobby)** ✅ Roadtrip « Moselle_v2 — Découvertes ≤ 20 km » ajouté à `lupo-planner-import.json` (6 spots) ; `decouvertes-to-planner.py` préserve désormais les roadtrips ; planner régénéré (601 spots)
- [x] **P1 · — · (Dobby)** ✅ Réserves Moselle sourcées : +5 Naturschutzgebiete (Trier/Cochem) + Haff Réimech → 30 réserves sur carte/fiche ; fiches `VALIDATED_PLACES/2026-12-07_*.md` ; PDF designé (14 p.) via `bin/pka-fiche-pdf`

## TTD — Done (session 2026-12-06)

- [x] 2026-12-06 · **Proto caisson A validé par JC** (fini + OK) — passage aux caissons B/C
- [x] 2026-12-06 · Plan de découpe **caissons B+C** créé (`meuble-banquette-v11-plan-decoupe-caisson-BC.md`) — 20 barres 60 cm, cotes 575/245/200 — + imprimé (EPSON, recto)
- [x] 2026-12-06 · **BOM v11 finalisée** : cornière 20×15×20×1,5 · VHB GPH-110GF · aimants GTN-20 · corde EPDM Ø3,5 mm · AP111 abandonné (IPA seul)

## TTD — Done (session 2026-12-02)

- [x] 2026-12-02 · Canal Apple Photos : `scripts/photos_pull.py` corrigé (casse, dédoublonnage, fallback iCloud) — 35 photos tirées (31 SITES + 4 AI KNOW HOW), 29 injectées, 12 fiches + 15 non-lieux → 17 validées
- [x] 2026-12-02 · Collecteur Telegram DÉCOUVERTES mis en silence (`com.pka.decouvertes` → `.disabled`, réversible)

## TTD — Done (session 2026-12-04)

- [x] 2026-12-04 · Roadtrip Moselle : ajout « Zones protégées & points d'observation » (PNR Ballons des Vosges, Moselle sauvage, Haff Réimech, Natura 2000 Mosel) + priorité photo sur cabanes/observatoires (🔭)
- [x] 2026-12-04 · Roadtrip Moselle : ajout « Nuit près des réserves » (Haff Réimech→Remerschen Breicherwee, Moselle sauvage→Bayon, Calmont→Bremm)
- [x] 2026-12-04 · Roadtrip Moselle : réécriture « rythme libre » (.md + ARTEON.html + carte.html) — suppression durée/horaire/J1-J4

## TTD — Done (session 2026-12-05)

- [x] 2026-12-05 · Plan de découpe caisson A créé (`meuble-banquette-v10-plan-decoupe-caisson-A.md`) — 12 profilés 2020 + 2 cornières U, 10 barres de 60 cm, kerf 3 mm pris dans la chute
- [x] 2026-12-05 · Meuble banquette **v11** créé (profondeur 550 → 575 mm) + plan caisson A recalculé (`meuble-banquette-v11.md`, `meuble-banquette-v11-plan-decoupe-caisson-A.md`)
- [x] 2026-12-05 · Nettoyage MEUBLE-BANQUETTE : v10 archivés (12 fichiers → `ARCHIVE/`), 43 fichiers antérieurs à v9 supprimés
- [x] 2026-12-05 · Roadtrip Moselle : départ fixé au 13 déc. + section « Hiver » ajoutée
- [x] 2026-12-05 · Roadtrip Moselle : délégué à une session Cigogne → fiche 8 nuits/hiver adoptée comme référence + fusion Haff Réimech (`moselle_koblenz_a_la_source.md`)
- [x] 2026-12-05 · Roadtrip Moselle : carte Leaflet régénérée (16 waypoints) + **PDF partageable 9 pages** (`Moselle_roadtrip_fiche.pdf`) ; ARTEON périmés supprimés
- [x] 2026-12-05 · Roadtrip Moselle **v2** : cadrage préalable (étape 0) → Cigogne (circuit en boucle, 8 nuits, JC + Dobby le chien) → OSRM/KML/carte/PDF (`Moselle_v2/`) ; **v1 effacée** ; routine Cigogne enrichie (étape 0 obligatoire + carte réelle OSRM + camping sauvage)

## TTD — Done (session 2026-11-30)

- [x] 2026-11-30 · Créé `LUPO/inventaire-materiel.csv` (40 items techniques pré-remplis depuis lupo-materiel.md, BOM UTF-8) + `LUPO/inventaire-materiel-taxonomie.md` (15 familles, 4 axes, zones de localisation)

## TTD — Done (session 2026-11-29)

- [x] 2026-11-29 · Batch DÉCOUVERTES SITES/ : 81 screenshots injectées + analysées (71 fiches, 6 skipped) → auto-validées → `lupo-planner-import.json` (591 spots). Bug `call_claude` corrigé (bloc thinking) + flag `SKIP_OVERPASS`. Originaux archivés dans `RAW/SITES_ARCHIVES/2026-11-28/`

## TTD — Done (session 2026-11-12)

- [x] 2026-11-12 · Fiche alimentation SELPHY CP1300 12V (boost 12V→24V + porte-fusible 5A + schéma de montage) déposée et imprimée

## TTD — Done (session 2026-11-05)

- [x] 2026-11-05 · Revue documentaire : 590 entrées de queue confirmées comme journal, reste réel de 50 éléments ; aucun traitement du pipeline lancé

## TTD — Done (session 2026-10-22)

- [x] 2026-10-22 · Thread file créé ; arriéré DÉCOUVERTES requalifié (590 = journal, pas arriéré)

## TTD — Done (session 2026-10-28)

- [x] 2026-10-28 · Fiche roadtrip **Moselle** (Liège → Koblenz → source, 4 jours) — `.md` + carte Leaflet dans `VANLIFE/destinations/`

---

## Pipeline DÉCOUVERTES — fonctionnement

```
Telegram (groupe DÉCOUVERTES)
    ↓ collector.py  (process actif, en continu)
PKA-DECOUVERTES/raw/          6 éléments
    ↓
PKA-DECOUVERTES/queue/        590 entrées (journal), dont 540 analysées
    ↓ analyzer
PKA-DECOUVERTES/drafts/       0
    ↓ validation
PKA-DECOUVERTES/validated_places/   647 fiches
    ↓ decouvertes-to-planner.py
lupo-planner-import.json      191 Ko
```

La queue conserve **590 entrées historiques**, dont **540 déjà analysées**.
Le reste à traiter est de **50 éléments** : 36 `skipped`, 5 `rejected` et
9 `parked_routes`. L'analyseur reste le point d'attention pour ces cas résiduels ;
il ne faut pas compter les 590 entrées comme un arriéré.

---

## Structure

| Dossier | Contenu |
|---------|---------|
| `LUPO/` | Fiche technique, documents, stickers, `LUPO/TECHNIQUES/` (IOT, électricité, sécurité) |
| `LUPO-PLANNER/` | Application carte de voyage (import JSON) |
| `PKA-DECOUVERTES/` | Pipeline complet (collector, queue, validated_places, maps, reports) |
| `VANLIFE/` | Destinations, logistique, préférences |
| `VANLIFE/TRIPS/` | Voyages réalisés (Italie, Wadden) |

---

## Historique sessions

| Date | Résumé session | Livrable |
|------|---------------|----------|
| 2026-12-05 | Meuble banquette **v11** (profondeur 575 mm) + plan de découpe caisson A recalculé | `meuble-banquette-v11.md`, `meuble-banquette-v11-plan-decoupe-caisson-A.md` |
| 2026-12-04 | Roadtrip Moselle enrichi (zones protégées + spots nuit réserves) puis réécrit en « rythme libre » ; impression A4 (pka-print) | `moselle_koblenz_a_la_source.md` + 2 HTML |
| 2026-12-02 | Canal Apple Photos (photos_pull.py) + mute Telegram + 17 lieux validés (737 → 754) | `scripts/photos_pull.py`, `validated_places/*2026-12-01*` |
| 2026-11-30 | Inventaire matériel Lupo créé (CSV 40 items + taxonomie 15 familles / 4 axes) | `LUPO/inventaire-materiel.csv`, `LUPO/inventaire-materiel-taxonomie.md` |
| 2026-11-29 | Batch DÉCOUVERTES SITES/ (120 screenshots → 71 fiches) + fix analyzer (bloc thinking) + génération planner (591 spots) | `lupo-planner-import.json`, `RAW/SITES_ARCHIVES/2026-11-28/` |
| 2026-11-10 | Routage achats Lupo : factures suspension VB Air (2 417,58 € TTC) + douche intérieure (233,15 € TTC) vers `LUPO/TECHNIQUES/ACHATS/` + indexées file_index | `thread-travels.md`, `LUPO/TECHNIQUES/ACHATS/` |
| 2026-11-05 | Revue de cohérence : 590 entrées = journal, 50 résidus ; aucune exécution du pipeline | `thread-travels.md`, `index.md` |
| 2026-11-03 | Plan v1 boîte vélo pliant ADO (Lupo) — dimensions + débit | `VANLIFE/velo-pliant-boite-rangement.md` |
| 2026-10-28 | Roadtrip Moselle : fiche 4 jours + carte interactive | `Moselle_Koblenz_a_la_source.md` + `.html` |
| 2026-10-22 | Thread file créé après re-vérification des projets | ce fichier |
| 2026-10-19 | Génération `lupo-planner-import.json` | 191 Ko |
| 2026-10-04 | INDEX restructuré | — |

---

## Liens

- INDEX : `03_PROJECTS/07_TRAVELS/index.md`
- Pipeline : `PKA-DECOUVERTES/PKA_DECOUVERTES_Cahier_des_charges_V2.md`
- Planner : `03_PROJECTS/07_TRAVELS/LUPO-PLANNER/`
- Spécialiste : [[Cigogne]] 🦩

---

*Fichier créé le 2026-10-22 — il manquait alors que TRAVELS est le projet le
plus volumineux du workspace. Maintenu par Dobby 🦉 via `pka-thread-file`.*