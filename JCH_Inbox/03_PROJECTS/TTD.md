# TTD — Vue consolidée (tous projets)
> **Fichier dérivé** — généré par `scripts/pka_ttd_build.py` depuis les seuls blocs `TTD — Pending` des thread files. Ne pas éditer à la main.
> `last_updated: 2026-12-08 10:35 UTC` — régénéré automatiquement

## 01_AI_IT_TOOLS

Source : `01_AI_IT_TOOLS/thread-ai-it-tools.md`

- [x] **P2 · — · (Dobby)** ✅ Benchmark Nod fait le 02/12 (WhatsApp, DeepSeek V4 Pro, voix) — 5 tests OK mais JC conclut « n'apporte rien de plus » → **désinstallé**. Patterns retenus (Vault, permission model). Rapport `TEAM_Inbox/2026-12-02_dobby_benchmark-nod-vs-cherry-studio.md`.
- [x] **P1 · — · (Dobby)** ✅ Voie « requête de graphe » ajoutée au harnais : `bin/pka-graph-query` (ask/path/explain/structure/status) + action `graph.query` dans `docs/system/actions-catalogue.json` + RÈGLE GRAPHE LOCAL dans `AGENTS.md`. Les questions de structure/liens/orphelines passent par l'index local (graphify + pka_vault_health) et renvoient des pointeurs, pas le contenu des notes. Source : transcript Obsidian connecteurs IA (`TEAM_Inbox/2026-12-07_dobby_analyse-transcript-obsidian-connecteurs-ia.md`).
- [ ] **P2 · — · (Forge)** Renommage atomique link-aware : hook dans `pka_vault_maintenance.py` qui propage les wikilinks au renommage (au lieu de seulement détecter les cassés a posteriori)
- [ ] **P2 · — · (Dobby)** Recouper le modèle de dossiers Humains/read-only vs Machine/write-only avec la leçon Nod (Vault + permission checker) avant d'écrire la règle
- [ ] **P2 · — · (Forge/Araignée)** Intégrer la leçon sécurité Nod (Vault isolant les credentials du modèle + checker de permissions) au harnais Dobby et au garde-fou `decision-gate`
- [ ] **P2 · — · (Dobby)** Extraire les patterns garde-fous ChatGPT Dots (permission model, kill switch, auto-review) pour le harnais Dobby — sans intégration, sans données
- [ ] **P1 · — · (JC + Dobby)** Installer et appairer Cherry Studio Desktop/Mobile puis valider lecture seule, bootstrap complet, voix et Tailscale sur iPhone/iPad hors du bureau
- [ ] **P2 · — · (Dobby)** Mesurer tokens non cachés, cache, latence, coût et qualité avant d'automatiser la compaction ou le routage des modèles
- [ ] **P2 · — · (JC + Dobby)** Développer la passerelle Siri authentifiée, limitée à Tailscale, puis tester le dialogue tour par tour dans le véhicule à l'arrêt
- [ ] **P1 · — · (Dobby)** Monter le raccourci Siri CarPlay (recette dans `2026-11-30_dobby_pocket-launcher-apports-installation.md`) et déployer `dobby-mobile-prompt.md` dans Open WebUI
- [ ] **P2 · — · (Dobby)** Renommer le guide mobile pour éviter la règle .gitignore *token* ou décider de son versionnement explicite
- [ ] **P1 · — · (Dobby)** Câbler le Hub JCH : snapshot → radar + 5 boutons self-service (inbox/route, transcript, imprimer, recherche, save) — reporté « tout à l'heure » par JC
- [ ] **P2 · — · (JC + Dobby)** Rotation des secrets (repo public) — **seul reliquat** ; Ethernet M1 ✅ fait le 25/11 (TL-SG605E, en8 gigabit, auto-login activé, 5 pulls Ollama relancés)
- [ ] **P2 · — · (Dobby)** Maintenance continue — `pka-thread-file` + boucle mémoire à chaque fin de session
- [ ] **P1 · — · (Dobby)** Ajouter un mode observation/dry-run aux watch loops (inspiré SuperAgent : évaluer le signal, enregistrer ce qu'il ferait, sans agir)
- [ ] **P2 · — · (JC + Dobby)** Essayer le TUI/double-clic Grok ; le rituel `/save` Kimi est terminé et ne fait plus partie de cet essai
- [ ] **P2 · — · (JC + Dobby)** ACL Tailscale — durcir l'accès réseau (reporté 13/11) : (1) poser la politique ACL (filet `autogroup:admin`→`*:*` ; `autogroup:member`↔`autogroup:member` ; `autogroup:member`→`tag:van:8123/1883/22222`) ; (2) taguer `lupo` en `tag:van`. Procédure prête (cf. `tailscale status` + `credentials-central.md`).
- [x] **P2 · — · (Dobby)** Mot de passe VNC dédié appliqué sur M5 + M1 (13/11) — plus l'admin ; raccourcis + onglets à jour
- [x] **P1 · — · (JC)** FDA accordée à `sshd-keygen-wrapper` (13/11) → raccourcis Bureau `M5-ecran-novnc.webloc` + `M1-ecran-novnc.webloc` créés. **Reste** : Accessibilité (épinglage UI encore bloqué — System Events pend en SSH).
- [ ] **P1 · — · (JC)** Réserver l'IP de l'EPSON ET-8550 en DHCP (actuellement .75, instable .65→.71→.75) pour stabiliser la file d'impression réseau
- [x] **P1 · Graph + transfert arteon.be CLOS · (JC + Dobby)** ✅ Connexion Graph lecture seule validée ; doublons supprimés (Roman Dillen) ; transfert arteon.be → Gmail actif (copie conservée côté arteon.be), testé le 24/11
- [x] **P2 · Yahoo → Gmail CLOS · (JC + Dobby)** ✅ `jc_havaux@yahoo.com` ajouté à Gmail (OAuth ShuttleCloud), import en tâche de fond (~3 600 mails, jusqu'à 2 j) ; fréquence auto (pas de réglage manuel OAuth) ; 2FA + mot de passe renouvelés ; email jchytech.be retiré (forwarde vers arteon.be).
- [ ] **P2 · — · (Dobby)** Repropose les 2 insights Honcho `stored` (id 16 délégation technique, 17 rapport état physique) quand ils auront mûri
- [ ] **P2 · — · (Dobby)** Veille M4 : suivre la publication des poids + un index tierce AA/Vals croisant M4 vs DeepSeek V4 Pro avant toute réévaluation d'adoption
- [ ] **P2 · — · (Dobby)** Régénérer `bootstrap-context.md` au prochain lancement (périmé au 29-11 : règles SOUL + USER.md d'aujourd'hui absentes)

## 02_PHOTO

Source : `02_PHOTO/thread-arteon.md`

Source : `02_PHOTO/thread-photo-ai-jury.md`

Source : `02_PHOTO/thread-photo-nature.md`

- [ ] **P1 · — · (JC + Dobby)** Visionner le prototype de l'édition #1, faire évoluer le paquet et les gabarits, puis choisir la suite ; JC confirme le témoignage des graines avant toute diffusion — `wildlens/video/edition-01/`
- [ ] **P1 · — · (JC + Dobby)** Édition #3 : combler la photo Cadre + le Constat (trous signalés) ; vérifier les URLs FAO/UNEP du Constat #2 (fou de Bassan)
- [ ] **P1 · 2026-12-12 · (JC)** Valider l'édition #4 (pigeon ramier) → `draft → scheduled` + poser la photo en feature image Ghost
- [x] **P1 · — · (JC + Miel)** Valider le test voix JC #4 — ✅ validé par JC 23/11 (marqueur comblé + règle de modestie)
- [ ] **P1 · — · (JC)** Valider les réécritures voix-jc #1/#2/#3 (marqueur #1 graines + registre #3 tutoriel) puis basculer statut → published/scheduled et réimporter dans Ghost
- [ ] **P1 · — · (Jade)** Traduire les 3 éditions en italien (FR livré, EN en réserve) — après traction FR
- [ ] **P2 · — · (Dobby)** Recoller le hashtag #photographyethics (coupé au collage Instagram)
- [ ] **P3 · — · (JC)** Renouveler le token Instagram avant le 04/01/2026 (60 j)
- [ ] **P3 · — · (JC)** Débloquer les 2 permissions Instagram manquantes dans Meta Developer Dashboard (app WildLens) : `instagram_manage_comments` (répondre aux commentaires) + `instagram_manage_contents` (supprimer les médias) puis re-auth → active les sous-commandes `comment-reply` et `delete` de `scripts/instagram_post.py`. En attendant : réponse aux commentaires + suppression v1/v2 à la main dans l'app
- [ ] **P4 · — · (JC)** Allouer du temps créatif éditorial — blocage structurel : 8 étapes roadmap non closes
- [ ] **P6 · — · (Forge)** Presets brique 3 : masques IA (sujet/œil/plumage/arrière-plan) — design `strategy/brique-3-masques-ia-design.md`, tâche `task_a60c239c` ; brique 4 : endpoint `/recommend` (EXIF niveau 1 d'abord, Dobby)
- [ ] **P7 · — · (JC)** Nettoyer le doublon de preset LRC (37 importés au lieu de 36) + galerie avant/après définitive (12 paires)
- [ ] **P8 · M1 test aveugle · (JC + Dobby)** Correction manuelle de 16 photos (sélection `strategy/m1-test-aveugle-selection.md`) + jugement en aveugle ~5 photographes — critère « pire+indifférent » ≤ 50 % sinon stop. Préalables : mapping `LrC to-NN` → RAW `~/Pictures/` (JC fournit, ou correction directe dans Lightroom) ; trancher Nocturne (absent du corpus) + Golden hour (partiel). Découle du conseil `TEAM_Inbox/2026-11-16_dobby_conseil_correction-photo.md` (NO-GO service, GO conditionnel).
- [ ] **P9 · — · (JC + Dobby)** Choisir le tireur (compétence impression) — JC : s'associer à un pro du tirage ; Dobby : fournisseur white-label maintenant (coût unitaire + clause défauts), association différée post-édition #1 + apport marché B2B. Gate trafic avant galerie (2 000 visites qualifiées / 60 j)
- [ ] **P10 · — · (Dobby)** Tester l'édition #1 en pré-vente bornée (coût ~300–400 €, kill criteria : ≥ 8 préventes = GO) — uniquement après presets + WildLens
- [x] **P2 · — · (JC)** Valider le workflow montage reels CapCut (Miel) comme gabarit — ✅ validé 28/11 (`gabarit-reel.md` figé)
- [x] **P1 · — · (Forge + Dobby)** Publier le reel « Stillness » — ✅ publié, **v3 retenu 03/12** (`instagram.com/reel/DgfEdcTBwfa/`) ; vidéo hébergée sur VPS + script étendu au format REELS ; lien en bio ✅ vérifié (`wildlens.arteon.be`) ; reste : insights + **suppression manuelle v1 (`Dga8N9Figal`) et v2 (`Dge7hzdBHsS`)** — suppression API bloquée (permission `instagram_manage_contents` manquante)
- [ ] **P2 · — · (JCH + Argus)** Enregistrer des comparaisons A/B avec tutoriel et une validation sur image inédite ; aucune généralisation ou lot automatique avant ces données réelles
- [ ] **P2 · — · (Argus)** Prochaine fournée d'analyses seulement après décision de JC ; aucun appel IA payant effectué dans ce chantier
- [ ] **P1 · — · (Dobby)** Résoudre l'application du crop dans LrC : piste sidecar `.xmp` à côté du CR3 (au lieu du preset) ; test à refaire demain matin
- [ ] **P2 · — · (Dobby)** Repasser `untitled-2643.CR3` pour lui donner son crop (nombre d'or)
- [ ] **P2 · — · (Dobby)** Maintien — keyworder et presets ; valider le prochain traitement réel après le correctif `headline`
- [ ] **P2 · — · (JC + Dobby)** À la sortie de PureRaw V7, re-peser bénéfice/redondance (benchmark DeepPRIME vs Topaz sur un RAW haute ISO au préalable)

## 07_TRAVELS

Source : `07_TRAVELS/thread-travels.md`

- [ ] **P2 · — · (Cigogne + Dobby)** Traiter 36 `skipped` (OCR échoué → vision forcée) + 9 `parked_routes` + 5 `rejected`
- [ ] **P2 · — · (JC + Dobby)** Maquette boîte vélo pliant → marquer axes/boîtier/chainring → valider encoches
- [ ] **P2 · — · (JC + Dobby)** Compléter l'inventaire matériel : colonnes `localisation` + `saison`, puis les 8 familles non techniques (éclairage, chauffage/clim, cuisine, couchage, camping, outillage, sport, divers)
- [x] **P1 · — · (Dobby)** ✅ Enrichissement roadtrip ← Découvertes : `bin/pka-roadtrip-enrich` (détour routier ≤ 20 km via OSRM, dédoublonnage GPS fiche, exclusion GPS suspects). Premier run Moselle : 6 POI → `Moselle_v2_trajet.decouvertes.md` + `.geojson`.
- [x] **P2 · — · (Dobby)** ✅ Fusion section Découvertes dans `moselle_v2.md` (## 13) + carte Leaflet `Moselle_v2_trajet.decouvertes.html` (tracé + 6 POI)
- [x] **P2 · — · (Dobby)** ✅ GPS corrigés en base : Gengenbach → 48.4035,8.0153 ; Forêt-Noire → 48.5070,8.3720 (Nominatim/OSM)
- [x] **P2 · second temps · (Dobby)** ✅ Roadtrip « Moselle_v2 — Découvertes ≤ 20 km » ajouté à `lupo-planner-import.json` (6 spots) ; `decouvertes-to-planner.py` préserve désormais les roadtrips ; planner régénéré (601 spots)
- [x] **P1 · — · (Dobby)** ✅ Réserves Moselle sourcées : +5 Naturschutzgebiete (Trier/Cochem) + Haff Réimech → 30 réserves sur carte/fiche ; fiches `VALIDATED_PLACES/2026-12-07_*.md` ; PDF designé (14 p.) via `bin/pka-fiche-pdf`

## 08_VETALYX

Source : `08_VETALYX/thread-vetalyx.md`

- [ ] **P0 · — · (JC)** Envoyer le mail unique aux Chinois via Outlook — `legal/courriers/2026-11-24_email-vetalyx-documents-merged-EN.md` (statuts v3 + pacte v4 + statut contrat-cadre)
- [ ] **P0 · — · (JC + Dobby)** Traiter l'alerte Jacques Noury (dette DiaHo→Euro Land) : valider le brouillon de réponse (scission + option désengagement), confirmer la structure du capital DiaHo (détenteurs des 57 %, Jacques actionnaire ?), puis sauvegarder le mail en `legal/courriers/`
- [ ] **P1 · — · (Renard)** Relecture indépendante des statuts v3 + pacte v4 (traductions EN incluses) avant signature
- [ ] **P1 · — · (JC + Notaire)** Envoyer l'email d'avis ISC à Maître Olivier Jacques (Herstal) puis obtenir sa validation notaire (ISC, exercice fiscal 8 jan 2027 → 30 juin 2027, plafond « 2 administrateurs » Art. 15)
- [ ] **P1 · — · (JC)** R3 garantie Dixun — trancher puis rédiger la v5 du contrat-cadre (à partir du rapport AB), suite au call Li Yan
- [ ] **P2 · — · (Clio)** Trancher qualification AFMPS/FAMHP (DM vétérinaire vs médicament)
- [ ] **P2 · — · (Dobby)** Export BP statique (PDF) pour tiers
- [ ] **P2 · — · (veille)** 7 briefs actifs en mode exploration (voir tableau ci-dessous)

## 11_IOT

Source : `11_IOT/thread-iot.md`

- [ ] **P1 · avant intervention 10/12 · (JC + Dobby)** Banc WiCAN Pro hors véhicule : acheter le pigtail femelle OBD2 16 fils (~10 €, Amazon BE `B0F5G9Z4DM`), alimenter 12 V sur pin 16/pins 4-5, valider Wi-Fi 2,4 GHz + MQTT + découverte HA — checklist `iot-van/BENCH-TEST-WICAN.md`.
- [ ] **P1 · prochaine session · (JC + Dobby)** Mettre à jour **RPi Home** et **RPi Lupo** vers **HAOS 18.5** (release sécurité RPi-only, fix CVE-2026-98432 — use-after-free IPv4, kernel 6.18.59) ; Lupo était encore en 18.3 au 25/11. Source : benchmark Nod du 02/12.
- [ ] **P2 · continu · (Dobby)** Surveiller que `binary_sensor.raspberry_pi_power_status` reste `off` ; ré-intervenir sur l'alimentation/câble si récidive.
- [ ] **P1 · prochaine session · (JC + Dobby)** GRILLPLATS : appairer dans **Apple Home** (scan QR, téléphone près de la prise), puis partage Matter multi-admin vers HA ; si Apple Home échoue, vérifier le réseau Thread de l'Apple TV (Wi-Fi vs Ethernet). Le mode Zigbee est écarté (non fonctionnel).
- [ ] **P1 · après appairage · (JC + Dobby)** Vérifier l’entité switch et ON/OFF sans enceintes, puis les libellés Chrome/Music, les délais 5/90 s, l’interrupteur manuel et le sommeil du M5 avant de déclarer la chaîne opérationnelle.
- [ ] **P1 · après 03:17 · (Dobby)** Vérifier l'exécution automatique Time Machine et la rétention ; tester une restauration uniquement avec confirmation explicite de JC et prévoir une copie hors du RPi.
- [ ] **P2 · — · (JC + Dobby)** Reconnecter Claude ; résoudre séparément les modèles Codex refusés par le compte. Ne pas exposer HA publiquement pour ChatGPT Web.
- [ ] **P1 · si doute sur un capteur · (JC + Dobby)** Contrôler une mesure fraîche ; aucune entité LQI/linkquality/last_seen n'est exposée, donc ne pas conclure à une panne sur les seules valeurs retenues.
- [ ] **P1 · si nouvelle coupure USB · (JC + Dobby)** Tester une courte rallonge USB2 saine, puis l'alimentation officielle directe du RPi, une variable à la fois. Ne pas mettre à jour le firmware pour masquer une coupure USB.
- [ ] **P0 · M5 · (JC + Dobby)** Décider si le second dongle doit équiper le M5 ; ensuite corriger le pont série ou arrêter le service Zigbee2MQTT inutilisé. Ne pas laisser la boucle de redémarrage sans traitement.
- [ ] **P0 · avant achat · (Dobby + Forge)** RPi alimenté par la Bluetti via **230 V + alim officielle** (décision 07/12) → X1200/DC-DC abandonnés, UPS non nécessaire. Reste : câbler la sortie Bluetti → étagère banquette arrière.
- [ ] **P0 · 15/12 · (JC + Dobby)** Revalider les 10 articles P1 (~121 € historiques), les silentblocs et le coating ; aucun total final tant que les prix manquent.
- [ ] **P0 · jeudi 10/12 · (JC + Dobby + Forge)** Intervention locale : brancher/configurer le RUT240, établir le réseau van, valider WiCAN → MQTT → HA et les entités réelles (Exosfer reporté). Aucun flash requis.
- [ ] **P1 · avant itinérance · (JC)** Procurer une carte SIM + forfait pour le **RUT240** (le 4G distant Tailscale en dépend ; sans SIM, l'accès distant ne marche qu'en Wi-Fi).
- [ ] **P0 · avant flash · (Dobby + Forge)** Corriger le GPIO8 du DS300 Tap et valider la chaîne d'alimentation.
- [ ] **P0 · 15/12 · (Dobby + JC)** Installer et tester l'ensemble dans Lupo.
- [x] **Reçu 07/12 · (JC + Dobby)** Second ZBDongle-E reçu et affecté au **RPi Lupo** ; documenter son installation (serre/maison reste gelé).
- [ ] 🔁 **REPORTÉ (07/12) — P2 · (JC + Dobby)** Installer le Cozmo d'Anki en compagnon IA : réutiliser les leçons du Karotz → `iot-companion/cozmo-reborn/README.md` + `iot-companion/karotz-reborn/resurrection-karotz-2026-11-09.md`.
- [ ] **P1 · reçues 02/12 · (JC + Dobby)** Appairer les 2 prises **Sonoff S60ZBTPF** reçues le 02/12 : bureau → RPi Home (`192.168.128.132`, canal 11) pour l'automatisation enceintes ; van → RPi Lupo (canal 15) pour la coupure 230 V. Ne pas confondre les deux coordinateurs.
- [ ] **P2 · après appairage van · (Dobby + Forge)** Intégrer le Bluetti Elite 100 V2 (**reçu 07/12**) au HA du van (intégration `bluetti_bt` via BLE sur RPi Lupo), puis automatisations : (1) **alarme sur batterie Bluetti basse** pour éviter le crash RPi (le Bluetti alimente le RPi), (2) couper la prise **S60ZBTPF** (230 V) quand la batterie < seuil défini par JC (+ règle de rallumage optionnelle). Plancher batterie et charge à couper à définir.
- [ ] 🔁 **REPORTÉ (07/12) — P2 · (Dobby + Forge)** VB FullAir : paramètres hauteur/pression/compresseur/ASCU hors OBD — étudier l'interface ASCU plus tard ; hors périmètre 15/12.
- [ ] 🔁 **REPORTÉ (07/12) — P2 · (JC + Dobby)** Objectif : voir HA sur l'écran du van via CarPlay (app Companion, dashboard simplifié). Séquence HA iPhone → iPad → écran van. Réf. `iot-van/carplay/CARPLAY.md`.
