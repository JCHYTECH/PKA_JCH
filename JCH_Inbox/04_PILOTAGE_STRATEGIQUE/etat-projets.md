<!-- pka-state: status=canonical, owner=Dobby, threshold=7d -->
# État des projets — One-Pager
> Tableau de bord unique de tous les projets actifs PKA_JCH.
> Dernière mise à jour : 2026-12-07 par Dobby 🦉 — **PHOTO agrégé** : 02_ARTEON + 05_PHOTO_AI_JURY + 06_PHOTO_NATURE fusionnés dans `02_PHOTO/` (capture → jury → édition) ; IOT restructuré (IOT_GENERAL/IOT_HOME/iot-companion) ; **WILDNEXUS réorganisé** (WILDMESH promu en dossier frère, Faune Autour archivé, INDEX ombrelle créé)
>
> **Lecture :** 🔴 = P0 deadline dure, 🟢 = actif autonome, ⚪ = gelé/reporté

---

## 🔴 P0 — Deadline 15 décembre 2026 (installation IOT Van)

| # | Projet | Statut | Dernière action | Prochaine étape | Blocage | Spécialiste(s) |
|---|--------|--------|-----------------|-----------------|---------|----------------|
| 1 | **IOT / Vanlife** | 🔴 P0 | MCP HA Lupo read-only testé avec Kimi/DeepSeek ; dashboard AirGuard et première copie Time Machine validés. | Vérifier la copie Time Machine automatique et hors RPi ; revalider le lot P1 puis intégrer WiCAN Pro + RUT240 dans Lupo. **RUT240 atelier (IP fixe + failover 4G vs coupures Proximus) — session à planifier. ⚠️ Ligne Proximus mesurée dégradée le 14/11 (2 s latence, 10,5 % perte, 6,15 Mbit/s) → rapport `rapport-box-proximus-2026-11-14.md`.** | Quantités et budget d'achat à consolider | Forge, Araignée, Dobby |

**IOT / Bureau — chantier distinct, sans promotion P0 :** prise **SONOFF S60ZBTPF (Zigbee)** appairée le 03/12 sur le RPi Home (Z2M canal 11, dongle `/dev/ttyUSB0`), friendly_name `enceintes_bureau`, 14 entités HA, ON/OFF + mesure puissance validés (signal 248). **GRILLPLATS (Matter/Thread) abandonnée** — trop complexe/instable. **Automatisation « son → Phantom » OPÉRATIONNELLE** : détection audio locale (daemons M5 launchd `m5-frontmost-audio` + `m5-audio-switch`) → prise ON (5 s) → connexion BT + bascule sortie Phantom ; 90 s silence → haut-parleurs + prise OFF. Déclencheur Companion remplacé (indépendant de l'app au premier plan). Latence ~36 s (boot Phantom ~25 s dominant). Accès SSH `root@192.168.128.132:22222` + MQTT `:1883`. Rapport GRILLPLATS : `JCH_Inbox/00_INBOX/2026-11-30_grillplats-enceintes-rapport-appairage.md`.

---

## 🟢 P1 — Actifs autonomes ou en continu (charge JC variable)

| # | Projet | Statut | Dernière action | Prochaine étape | Spécialiste(s) |
|---|--------|--------|-----------------|-----------------|----------------|
| 2 | **PHOTO** (capture → jury → édition) | 🟢 autonome | Chaîne agrégée le 07/12 dans `02_PHOTO/` : `capture/` (keyworder + 11 presets Argus), `jury/` (Argus — 52 analyses / 16 évaluations, schéma v1), `edition/` (ARTEON + WildLens — 4 éditions, pilote vidéo #1) | Capture : maintenance keyworder ; Jury : recueillir les choix A/B de JC ; Édition : visionner pilote vidéo #1, confirmer témoignage graines | Lynx, Nova, Héron, Argus, Dobby, Forge |
| 3 | **AI_IT_TOOLS** | 🟢 autonome | Guide mobile vocal et optimisation du contexte créé ; architecture Cherry Studio → Tailscale → agent Dobby complet sur M5 documentée ; impression lancée | Installer et appairer Cherry Studio, valider bootstrap/voix/Tailscale hors bureau ; développer ensuite la passerelle Siri/CarPlay | Dobby, Forge |
| 4 | **TRAVELS** | 🟢 actif — planification « en roulant » | Pipeline DÉCOUVERTES : **754 lieux validés** (+17 le 02/12 via Apple Photos), Planner synchronisé (**591 spots**) ; collecteur Telegram mis en silence, nouveau canal `photos_pull.py` (album `SITES`) ; **inventaire matériel Lupo créé** (CSV + taxonomie) ; **banquette v11 — profondeur 575 mm, plan caisson A prêt (05/12)** ; boîte vélo en conception ; **roadtrip Moselle v2 — circuit en boucle (8 nuits, JC + Dobby le chien, départ 13 déc)** | Produire le proto caisson A banquette ; traiter 60 éléments résiduels (46 skipped + 5 rejected + 9 parked) ; JC : remplir l'inventaire (localisation/saison) + importer le planner JSON + régénérer planner après +17 lieux | Cigogne, Dobby |
| 5 | **VENTE_OCCASION** | 🟢 Phase 1 | Structure + skill `vente-occasion` créés (30/10) ; six objets en cours, aucun vendu | Finaliser photos/annonces, publication et suivi des six objets selon leur état réel | Dobby (+ Pie à confirmer) |

---

## 🔶 Réactivé

| # | Projet | Statut | Dernière action | Prochaine étape | Spécialiste(s) |
|---|--------|--------|-----------------|-----------------|----------------|
| 6 | **VETALYX** | 🔶 actif (juridique) | Traduction EN du pacte produite + revue Renard ; **pacte EN envoyé aux partenaires chinois le 08/11**. ⚠️ **Alerte associé 29/11** : Jacques Noury bloque sur une dette DiaHo→Euro Land (Peiwen), possible retrait. | Traiter l'alerte Noury (valider brouillon réponse scission + désengagement) ; trancher Art. 5.1 ; qualification AFMPS/FAMHP. | Renard, Clio, Jade |
| 7 | **WILDNEXUS DEVICE** | 🔶 réactivé (P0 engineering) | Dégelé le 12/11 (décision JC) ; P0 engineering repris le 11/11, SOP-16/17/18 créées. | Lever les gates de reprise : inventaire matériel, rapprochement factures, micros TDK + PIR, matrice GPIO. Aucun montage ni achat avant. | Forge, Araignée, Dobby |
| 8 | **FUTURE_INVEST** | 🔶 réactivé (Phase 0) | Dégelé le 21/11 sur krach actions (S&P correction, Nasdaq bear) ; remis de archive/ vers 03_PROJECTS/. | Répondre aux 4 questions de profil investisseur (capital, perte max/jour, broker, exclusions) ; instrumenter le krach comme événement #1 de la bibliothèque rétrospective. | Bruno, Forge, Dobby |

---

## ⚪ Gelés — reprise à replanifier

| # | Projet | Statut | Raison du gel | Reprise prévue |
|---|--------|--------|---------------|----------------|
| — | **INSECTNET** (classification orthoptères) | ⚪ gelé | Pipeline en pause — migration M1 à exécuter ; dépend des clips WAV produits par le nœud device. | Post-reprise DEVICE |
| — | **NEXUS_ACOUSTIC** (BirdNET/TweetyBERT/LEAFNET) | ⚪ gelé | Dépend de la capture WildNexus P0. | Post-reprise DEVICE |

---

## Projets inactifs / archivés

| Projet | Statut | Note |
|--------|--------|------|
| WILDMESH | ⚪ gelé | Réseau LoRa mesh — en attente de maturité WildNexus |
| Maison off-grid | ⚪ concept | Phase concept uniquement |

---

## Résumé

| Indicateur | Valeur |
|------------|--------|
| Projets totaux | 8 |
| 🔴 P0 (deadline dure) | 1 — IOT/Vanlife |
| 🔶 Réactivé | 3 — VETALYX (juridique), WILDNEXUS DEVICE (P0 engineering), FUTURE_INVEST |
| 🟢 P1 (autonome ou continu) | 4 — PHOTO, AI_IT_TOOLS, TRAVELS, VENTE_OCCASION |
| ⚪ Gelé (sous-projets) | 2 — INSECTNET, NEXUS_ACOUSTIC |
| Prochaine échéance | **15 décembre 2026** — installation IOT Van |

---

## Chaîne de production photo (interne à `02_PHOTO/`)

```
capture/  (terrain, technique, keyworder)
        │
        │ photos brutes + presets Argus
        ▼
jury/     (Argus — 58 historiques / 52 analyses conservées, schéma v1)
        │
        │ rapports PDF + presets XMP + conseil papier
        ▼
edition/  (ARTEON shop + marque + L'Instant Lu)
        │
        │ acquisition
        ▼
WildLens  (journal hebdomadaire — tête du funnel)
```

*Mise à jour par Dobby 🦉 à chaque changement d'état d'un projet.
Source : MEMORY.md, TEAM_Inbox/, 03_PROJECTS/, kanban, wiki/Daily.*
