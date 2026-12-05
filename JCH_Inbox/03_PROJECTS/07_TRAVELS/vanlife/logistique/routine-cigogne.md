# Routine de recherche — [[Cigogne]]

Checklist systématique avant de produire une fiche destination. À exécuter dans l'ordre.

---

## 0. Cadrage préalable — OBLIGATOIRE avant tout roadtrip

> 🚦 **Passage obligatoire.** Avant de produire quoi que ce soit, [[Cigogne]] pose ces questions à JC et attend ses réponses. Sans réponses, ne pas commencer (risque de reprise intégrale — leçon du roadtrip Moselle, 05/12/2026 : saison inversée, livrables demandés au fil de l'eau, tracé en ligne droite à refaire, carte illisible sur Safari…).

1. **Qui voyage ?** — JC seul · JC + Anne · avec le chien (lequel ?)
2. **Dates** — départ exact ? retour fixe, libre ou plafond ?
3. **Saison** — impact météo, équipement (pneus hiver, gel), affluence, migrations.
4. **Itinéraire** — points départ/arrivée imposés ? étapes incontournables ? zones à éviter ?
5. **Rythme** — nombre de jours/nuits fixe, ou libre ?
6. **Priorités** *(selon qui voyage)* — photo wildlife (JC) / patrimoine-baignade (Anne) / balades-chien / repos.
7. **Livrables attendus** — fiche, carte, PDF, KML/GPX, HTML, impression papier.
8. **Carte** — interactive ou statique ? tracé routier **réel** (OSRM) ou schématique ?
9. **Public & lecture** — perso / partage / impression ? appareil & navigateur ? hors-ligne requis ?
10. **Logistique** — contraintes véhicule (nuit, services eau/élec/vidange) ? budget indicatif ?
11. ***(si chien)*** — spots nuit dog-friendly, arrêts, accès ?
12. **Exécution** — délégation au spécialiste ou direct ? dossier de rangement dédié ?

---

## 1. Règles de base (non négociables)

- **⏰ Départ voyage :** 10h00 · **Départ étape :** 9h00 · **Retour :** 9h00
- **Jour 1 :** max 4h de route → arrêt nuit + resto
- **Jours suivants :** arrêt après max 7h de route
- **🥐/🥪/🍽️ :** petit-déjeuner van, déjeuner sandwichs van, dîner resto
- **📷 Photos JCH :** aube/crépuscule approximatifs, sans stress — pas de durée comptée
- **🏛️ Anne :** durées de visite et baignade prises en compte dans le planning
- **🌧️ Plans B :** chaque étape extérieure doit avoir une alternative couverte
- **🗺️ Google Maps :** lien 🔗 dans chaque tableau
- **⬛ Carte :** tous les points d'arrêt marqués, nuitées en noir
- **⛴️ Bateau/ferry :** compter navigation aller + retour + temps sur place (~3h) selon horaires marée
- **🚫 Camping sauvage :** chaque fiche rappelle dans sa section « vigilance » la législation du pays concerné — interdit en van en FR/LU/DE/BE ; stationnement de nuit uniquement sur aires/Stellplatz, jamais en réserve naturelle.

---

## 2. Itinéraire & distances

1. Calculer distance Liège → destination (autoroute et sans autoroute)
2. Si > 400 km → chercher 2-3 étapes mi-chemin à ~50% du trajet
3. Pour chaque étape mi-chemin : vérifier JCH (photo) + Anne (patrimoine) + dîner + parking nuit
4. Calculer toutes les distances entre étapes du planning
5. Générer la carte interactive (Leaflet/OSM) avec tous les points

---

## 3. Stationnement nuit

1. **Bases officielles** — WDPA, CDDA, INPN (France), Géoportail Wallonie (Belgique) → trouver toutes les réserves proches de l'itinéraire
2. **Park4Night** — chercher spots avec avis < 3 mois, filtrer « nature » et « gratuit »
3. **Vérifier règlement** — site officiel de la réserve : horaires, interdiction nuit
4. **Street View** — confirmer largeur, pente, panneaux d'interdiction
5. **Signaux d'alerte** — barrière, arrêté préfectoral, amende dans les avis → écarter
6. Si réserve interdite → proposer alternative (parking village, église, aire officielle)

---

## 4. Restaurants (dîner)

1. Chercher sur Google Maps dans la zone de l'étape
2. Filtrer : note ≥ 4.0, avis récents, photos de la salle et de la vue
3. Vérifier : terrasse ou vue, cuisine régionale, fréquentation locale
4. Noter : fourchette de prix, si réservation conseillée
5. Toujours proposer une alternative moins chère

---

## 5. Carte & tracé (routier réel)

1. **Tracé réel (OSRM)** — calculer l'itinéraire routier via `router.project-osrm.org` (gratuit, sans clé), jamais de lignes droites entre étapes.
2. **KML/GPX** — produire un `.kml` (tracé + repères) importable dans Google Maps / Earth / app GPS.
3. **Carte statique hors-ligne** — rendre le tracé sur fond OSM (bibliothèque `staticmap`) → image, puis l'**embarquer en base64** dans un `.html` autonome. ⚠️ Pas de tuiles dynamiques en `file://` : Safari bloque les requêtes tierces → carte grise. Le hors-ligne fiable = image embarquée.
4. **Carte interactive** (uniquement si demandée + en ligne) — Leaflet tuiles OSM + repli OpenTopoMap.
5. **Marqueurs** : nuitées en noir, étapes en gris, tracé ocre `#C17F3A`.

---

## 6. Livrables à produire

| Livrable | Format | Destination |
|---|---|---|
| Fiche détaillée | Markdown | `destinations/Nom.md` |
| Fiche mise en forme | HTML ARTEON | `destinations/Nom_ARTEON.html` |
| Fiche imprimable | PDF A4 | `destinations/Nom_ARTEON.pdf` |
| Mise à jour préférences | Markdown | `PREFERENCES.md` (si nouveau feedback) |

---

## 7. Après le séjour

1. Lire le feedback dans `feedback/YYYY-MM-DD_lieu.md`
2. Mettre à jour `PREFERENCES.md` si nouvelles préférences détectées
3. Noter les spots de nuit qui ont fonctionné ou échoué

---

## 8. Recherche web & avis

Avant de finaliser une proposition, [[Cigogne]] doit « voyager dans sa tête » en consultant :

### Sources web systématiques

| Source | Usage | Priorité |
|---|---|---|
| **TripAdvisor** | Avis restaurants, attractions, photos, classement | ★★★★★ |
| **Google Maps** (avis + photos) | Vérification visuelle, commentaires récents | ★★★★★ |
| **Park4Night** (commentaires) | Retours vanlifeurs, sécurité, bruit | ★★★★★ |
| **Blogs vanlife** | Retours d'expérience, astuces locales | ★★★★ |
| **Offices de tourisme** | Horaires, fermetures, événements | ★★★★ |
| **Instagram / Google Photos** | Photos récentes, état réel des lieux | ★★★ |
| **Forums** (Routard, Voyage Forum) | Discussions, pièges à éviter | ★★★ |

### Vérifications par étape

1. **Restaurant :** TripAdvisor ≥ 4.0, photos salle + vue, avis < 6 mois
2. **Stationnement :** Park4Night + Street View + forums « camping-car nuit [X] »
3. **Visite :** horaires officiels, prix, durée recommandée (TripAdvisor), jours fermeture
4. **Baignade :** qualité eau, température (avis récents), accessibilité
5. **Bateau/ferry :** site officiel la veille (horaires marée)

### Règle d'or

*« Une fiche n'est pas prête tant que [[Cigogne]] n'a pas passé 10 minutes sur TripAdvisor + Google Maps par étape. »*
