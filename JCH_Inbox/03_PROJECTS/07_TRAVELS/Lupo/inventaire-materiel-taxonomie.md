# Inventaire matériel Lupo — Taxonomie

> Légende du fichier `inventaire-materiel.csv` (fichier canonique, une ligne = un objet).
> Source de la pré-saisie technique : `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/lupo-materiel.md`.
> Registre d'achats (prix, dates, sources) : `JCH_Inbox/04_PILOTAGE_STRATEGIQUE/hardware-state.md`.

---

## Principe

Quatre axes **orthogonaux** (4 colonnes indépendantes), pas une hiérarchie rigide :

1. **`famille` + `sous_famille`** — à quoi ça sert.
2. **`alimentation`** — d'où vient l'énergie (si l'objet en consomme).
3. **`saison`** — pertinence hiver / été / toutes saisons.
4. **`localisation`** — où c'est rangé dans le van (objectif final : « qui est où »).

Dans Excel : filtre / tableau croisé dynamique pour répondre à « tout le 12V », « tout l'hiver », « tout ce qui est au coffre ».

---

## Familles (15)

```
01 Énergie & Électricité        → Batterie/station · Panneau solaire · Onduleur/conversion · Câblage & connectique · Chargeur
02 Électronique & Domotique     → Contrôleur (RPi) · Capteurs · Actionneurs · Réseau local (Zigbee)
03 Réseau & Connectivité        → Routeur 4G · Antenne/Wi-Fi · SIM
04 Éclairage                    → Intérieur · Extérieur/camping · Frontales & lampes
05 Chauffage, Clim & Ventilation→ Chauffage · Climatisation · Ventilation · Pare-soleil/isolation
06 Eau & Sanitaire              → Cuves/réservoirs · Pompes · Vidange · WC/douche · Hygiène
07 Cuisine & Alimentation       → Réfrigération · Réchaud/plaque · Gaz · Vaisselle/ustensiles · Rangement nourriture
08 Couchage & Literie           → Matelas/banquette · Couettes/couvertures · Oreillers · Occultation
09 Camping extérieur            → Auvent/tente · Table & chaises · Tapis de sol · Galerie/coffre de toit
10 Outillage & Entretien        → Outils à main · Outils électriques · Entretien véhicule · Nettoyage
11 Sécurité & Anti-vol          → Alarme/caméra · Anti-vol · Sécurité routière · Détecteur gaz/CO
12 Véhicule & Mécanique         → OBD · Pneus (hiver/été) · Aménagement fixe
13 Audio / Vidéo / Caméras      → Dashcam · Caméras de sécurité · Audio · Supports/fixations
14 Sport & Loisirs              → Vélo pliant · Rando/photo · Jeux/livres
15 Divers & Consommables        → Consommables · Divers
```

## Valeurs autorisées par colonne

**`alimentation`** (source d'énergie de l'objet) :
`12V` · `220V` · `USB` (5V basse tension) · `24V` · `Batterie` (autonome/pile) · `Gaz` · `Aucun` (passif, ne consomme pas)
Multi accepté : `12V, USB`.

**`saison`** : `Hiver` · `Été` · `Toutes saisons` (vide = à trancher).

**`statut`** : `Possédé` · `À commander` · `À acheter` · `Prêté` · `HS`.

**`localisation`** (zones du van — à valider contre l'aménagement réel) :
`COFFRE` · `GARAGE` · `BANQUETTE-G` · `BANQUETTE-D` · `PLACARD-HAUT` · `CUISINE-BAS` · `PENDERIE` · `TOIT` · `CABINE` · `EXT` · `MAISON` (stocké hors van, hors saison).

---

## Colonnes du CSV

| Colonne | Description |
|---|---|
| `id` | Référence stable `LU-001`, `LU-002`… |
| `famille` | 1 des 15 familles ci-dessus |
| `sous_famille` | sous-famille (voir arbre) |
| `item` | nom court |
| `marque_modele` | marque + modèle précis |
| `qte` | quantité |
| `alimentation` | source d'énergie |
| `saison` | Hiver / Été / Toutes saisons |
| `localisation` | zone de rangement |
| `statut` | Possédé / À commander / À acheter / Prêté / HS |
| `valeur_eur` | valeur approx. (assurance) — jamais de prix de mémoire |
| `poids_kg` | poids (charge utile) |
| `notes` | usage, entretien, particularité |
| `date_verif` | dernière vérification physique |

---

## À remplir (non couvert par la pré-saisie technique)

Familles encore **vides** à compléter par JC : `04 Éclairage`, `05 Chauffage/Clim/Ventilation`,
`07 Cuisine & Alimentation`, `08 Couchage & Literie`, `09 Camping extérieur`, `10 Outillage & Entretien`,
`14 Sport & Loisirs`, `15 Divers & Consommables`.

Colonnes laissées vides à saisir : **`localisation`** (le « qui est où »), `saison` (pour les items
saisonniers), `valeur_eur` et `poids_kg`.

Prochaines sources à dépouiller pour enrichir : `LUPO/TECHNIQUES/CLIM/`, `LUPO/TECHNIQUES/SECURITE/`,
`LUPO/TECHNIQUES/ACHATS/`, `LUPO/TECHNIQUES/MATERIEL-CANDIDAT/`, `LUPO/TECHNIQUES/AMENAGEMENT/`.
