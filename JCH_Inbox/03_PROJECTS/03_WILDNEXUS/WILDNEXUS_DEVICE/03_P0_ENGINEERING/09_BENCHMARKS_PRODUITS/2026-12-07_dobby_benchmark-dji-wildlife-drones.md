# Benchmark — DJI Enterprise « Wildlife Protection » (drones)

> Veille concurrentielle / benchmark produit. Source : `https://enterprise.dji.com/public-safety/wildlife-protection` (consultée 2026-12-07).
> **Statut : complémentaire, pas concurrent direct.** Aérien + piloté vs WildNexus (sol + autonome + audio).

## Assets (ce que DJI propose)

| Produit | Capteurs / atouts | Usage cible |
|---|---|---|
| **Matrice 4T** | thermique 640×512 + visuel, zoom | suivi faune + anti-braconnage, pilote unique, ~40-50 min/vol |
| **Matrice 30T / 30 series** | thermique haute résolution + télémètre laser, **IP55** | monitoring tout-temps en milieu hostile |
| **Mavic 3 Thermal** | thermique 640×512 | petites équipes, comptages faune, budgets serrés |
| **DJI Dock 3 + Matrice 4TD** | drone en station (docked) | **patrouilles automatiques** périmétriques fixes |

- Workflow : **collecte** (app DJI Pilot 2, capteurs visuel + thermique) → **analyse** (import en base de données).
- Usages : anti-braconnage (repérer braconniers jour/nuit à la chaleur corporelle), comptage/suivi faune sans déranger (zoom + thermique), cartographie d'habitat, détection de tanières (écart 10-15 °C).

## Pertinence pour WildNexus

- **Complémentaire, pas concurrent** : DJI = aérien, piloté, thermique, missions courtes ; WildNexus = sol, autonome, longue durée, image **+** audio, sans pilote.
- **Inspiration à retenir :**
  1. **Positionnement « monitoring + anti-braconnage »** validé par un acteur majeur — WildNexus peut adopter l'angle anti-braconnage en plus du suivi naturaliste.
  2. **DJI Dock 3 (station autonome)** = l'analogue aérien de notre philosophie « zéro intervention humaine après installation » — confirme la demande pour du monitoring sans opérateur.
  3. **Thermique vs IR 940 nm** : DJI détecte la faune à la chaleur corporelle ; WildNexus P0 part sur IR 940 nm (vision nocturne). Le thermique est une **piste P1/P2** (coût + consommation à évaluer), pas un changement P0.
  4. **Workflow « collecte → analyse »** simple et assumé (app + base de données) — comparable à notre chaîne capture → classification.
- **Hors périmètre P0** : drone, thermique, télémètre, anti-braconnage actif. Aucun changement de scope.

## Verdict

Signal de marché utile — la « conservation tech » est un segment réel dans lequel DJI investit — mais **aucune action P0**. À reconsulter en P1/P2 pour le positionnement commercial et l'option thermique.
