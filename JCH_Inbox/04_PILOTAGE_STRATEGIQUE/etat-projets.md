<!-- pka-state: status=canonical, owner=Dobby, threshold=7d -->
# État des projets — One-Pager
> Tableau de bord unique de tous les projets actifs PKA_JCH.
> Dernière mise à jour : 2026-12-05 par Dobby 🦉 — Meuble banquette **v11** + plan caisson A ; Roadtrip Moselle v2 (circuit en boucle, JC + Dobby le chien) ; diagnostic Epson/AirPrint iPhone (Smart Panel désinstallée)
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
| 2 | **PHOTO_NATURE** | 🟢 autonome | Keyworder et 11 presets Argus ; correctif `headline` confirmé dans le code (22/10) | Maintenance (aucun nouveau run mesuré dans cette revue) | Lynx, Nova, Héron |
| 3 | **PHOTO_AI_JURY** | 🟢 autonome | Base canonique schéma v1 : 52 analyses et 16 évaluations conservées ; test MCP Lightroom `0 → +0,10 → 0` réussi sur copie virtuelle RAW | Recueillir les choix A/B de JCH avec tutoriel et validation sur image inédite ; aucun style déduit des votes sur les rapports | Argus |
| 4 | **AI_IT_TOOLS** | 🟢 autonome | Guide mobile vocal et optimisation du contexte créé ; architecture Cherry Studio → Tailscale → agent Dobby complet sur M5 documentée ; impression lancée | Installer et appairer Cherry Studio, valider bootstrap/voix/Tailscale hors bureau ; développer ensuite la passerelle Siri/CarPlay | Dobby, Forge |
| 7 | **ARTEON + WildLens** | 🟢 réactivé | 4 éditions présentes (#1 publiée, #3 28/11, #2 05/12, #4 brouillon) ; pilote vidéo #1 : master 197,52 s + vertical 37,20 s produits et contrôlés techniquement ; aucune publication | Visionner le pilote vidéo #1 puis faire évoluer le paquet/gabarits ; confirmer le témoignage des graines avant diffusion ; WildLens en pause jusqu'au retour de JC | Dobby, Forge |
| 8 | **TRAVELS** | 🟢 actif — planification « en roulant » | Pipeline DÉCOUVERTES : **754 lieux validés** (+17 le 02/12 via Apple Photos), Planner synchronisé (**591 spots**) ; collecteur Telegram mis en silence, nouveau canal `photos_pull.py` (album `SITES`) ; **inventaire matériel Lupo créé** (CSV + taxonomie) ; **banquette v11 — profondeur 575 mm, plan caisson A prêt (05/12)** ; boîte vélo en conception ; **roadtrip Moselle v2 — circuit en boucle (8 nuits, JC + Dobby le chien, départ 13 déc)** | Produire le proto caisson A banquette ; traiter 60 éléments résiduels (46 skipped + 5 rejected + 9 parked) ; JC : remplir l'inventaire (localisation/saison) + importer le planner JSON + régénérer planner après +17 lieux | Cigogne, Dobby |
| 9 | **VENTE_OCCASION** | 🟢 Phase 1 | Structure + skill `vente-occasion` créés (30/10) ; six objets en cours, aucun vendu | Finaliser photos/annonces, publication et suivi des six objets selon leur état réel | Dobby (+ Pie à confirmer) |

---

## 🔶 Réactivé

| # | Projet | Statut | Dernière action | Prochaine étape | Spécialiste(s) |
|---|--------|--------|-----------------|-----------------|----------------|
| 5 | **VETALYX** | 🔶 actif (juridique) | Traduction EN du pacte produite + revue Renard ; **pacte EN envoyé aux partenaires chinois le 08/11**. ⚠️ **Alerte associé 29/11** : Jacques Noury bloque sur une dette DiaHo→Euro Land (Peiwen), possible retrait. | Traiter l'alerte Noury (valider brouillon réponse scission + désengagement) ; trancher Art. 5.1 ; qualification AFMPS/FAMHP. | Renard, Clio, Jade |
| 6 | **WILDNEXUS DEVICE** | 🔶 réactivé (P0 engineering) | Dégelé le 12/11 (décision JC) ; P0 engineering repris le 11/11, SOP-16/17/18 créées. | Lever les gates de reprise : inventaire matériel, rapprochement factures, micros TDK + PIR, matrice GPIO. Aucun montage ni achat avant. | Forge, Araignée, Dobby |
| 7 | **FUTURE_INVEST** | 🔶 réactivé (Phase 0) | Dégelé le 21/11 sur krach actions (S&P correction, Nasdaq bear) ; remis de archive/ vers 03_PROJECTS/. | Répondre aux 4 questions de profil investisseur (capital, perte max/jour, broker, exclusions) ; instrumenter le krach comme événement #1 de la bibliothèque rétrospective. | Bruno, Forge, Dobby |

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
| FAUNE_AUTOUR | ⚪ gelé | PWA extraite dans PHOTO_NATURE |

---

## Résumé

| Indicateur | Valeur |
|------------|--------|
| Projets totaux | 10 |
| 🔴 P0 (deadline dure) | 1 — IOT/Vanlife |
| 🔶 Réactivé | 3 — VETALYX (juridique), WILDNEXUS DEVICE (P0 engineering), FUTURE_INVEST |
| 🟢 P1 (autonome ou continu) | 6 — PHOTO_NATURE, PHOTO_AI_JURY, AI_IT_TOOLS, ARTEON, TRAVELS, VENTE_OCCASION |
| ⚪ Gelé (sous-projets) | 2 — INSECTNET, NEXUS_ACOUSTIC |
| Prochaine échéance | **15 décembre 2026** — installation IOT Van |

---

## Relations inter-projets photo

```
PHOTO_NATURE (terrain, technique, keyworder)
        │
        │ photos brutes + presets Argus
        ▼
PHOTO_AI_JURY (Argus — 58 historiques / 52 analyses conservées, schéma v1)
        │
        │ rapports PDF + presets XMP + conseil papier
        ▼
ARTEON (shop + marque + L'Instant Lu)
        │
        │ acquisition
        ▼
WildLens (journal hebdomadaire — tête du funnel)
```

*Mise à jour par Dobby 🦉 à chaque changement d'état d'un projet.
Source : MEMORY.md, TEAM_Inbox/, 03_PROJECTS/, kanban, wiki/Daily.*