# Thread — IOT / Domotique

> Living document maintenu par Dobby 🦉.
> **Dernière mise à jour** : 2026-12-08 — **WiCAN Pro en main (hors van) + checklist banc `iot-van/BENCH-TEST-WICAN.md`** ; pigtail femelle OBD2 à commander ; SPEC-CAN-BUS **v1.2** ; Exosfer reporté ; Bluetti alimente RPi/RUT240 ; **intervention van jeudi 10/12**.
> **Statut** : 🔴 P0 van Lupo — échéance **15 décembre 2026**, inchangée. GRILLPLATS bureau : 🟡 pivot Matter/Apple Home (prochaine session) ; serre/maison : pilote actif, développement gelé.

---

## Vue d'ensemble

L'architecture cible reste distribuée : HA Docker sur M5, un hub maison/serre à Esneux, HAOS dans le van Lupo et un site italien planifié, supervisés via Tailscale.

**Un seul RPi HAOS est actuellement observé** : hostname `lupo`, RPi 5 avec 8 Go de RAM, physiquement au bureau Esneux lors de ce diagnostic. Les rôles « bureau » et « van » ne peuvent donc pas être simultanés sans déplacer ce RPi ou affecter un autre hub à la maison/serre. Aucun second RPi n'est ajouté au stock. L'achat historique d'un RPi 5 4 Go reste à réconcilier avec les 8 Go mesurés.

## État actuel

| Axe | Statut | Détail confirmé |
|-----|--------|-----------------|
| Global | 🔴 P0 | Lupo reste la priorité jusqu'au **15/12/2026** ; le pilote Esneux ne rouvre pas le développement serre/maison |
| Karotz (avatar Dobby) | 🟢 | Ressuscité 2026-11-09 : miniil OS + OpenKarotz, WiFi WPA/TKIP sur RUT240 dédié, web `http://192.168.129.250` |
| Cozmo (compagnon IA) | ⚪ | En préparation — fichier de travail `iot-companion/cozmo-reborn/README.md` créé 2026-11-10 ; PoC SDK + vision à définir |
| RPi HAOS `lupo` | 🟡 | RPi 5 **8 Go**, SD 256 Go, HAOS **18.3**, Core **2026.11.0**, Supervisor **2026.09.3**. Actuellement au bureau, sur le Wi-Fi maison ; Ethernet désactivé |
| RPi — mises à jour | 🟡 | Core **2026.11.0** installé et vérifié. HAOS **18.4**, Supervisor **2026.10.5** et autres modules proposés lors du diagnostic du 05/11 ; pas de nouvelle mise à jour forcée dans ce chantier |
| RPi — alimentation | 🟢 | `binary_sensor.raspberry_pi_power_status` = **off** (pas de sous-tension) au 10/11 ; alerte Repairs acquittée après déplacement propre + re-rallumage. RPi joignable (ping ~9,5 ms) |
| RPi Home — bureau | 🟡 | HAOS **18.5**, Core/Supervisor **2026.11.0**, HTTP 200 sur `http://192.168.128.132/`. Matter Server officiel **9.3.0** démarré ; intégrations Matter/Thread présentes ; réseau Thread Apple `Myhome718172319` préféré. Aucun nœud Matter au 30/11 |
| GRILLPLATS — enceintes bureau | 🟡 | Prise IKEA `306.200.51`. **Mode Zigbee « caché » confirmé non fonctionnel** (4 essais, reset OK mais zéro join reçu par Z2M — firmware probablement sans ce mode). Pivot vers **Matter/Apple Home** : prochaine étape = appairer dans Apple Home (scan QR) puis partage multi-admin vers HA |
| Van — NVMe | ⚫ | Fanxiang 256 Go retiré physiquement ; décision SD seule |
| Van — alimentation | 🟡 | **RPi alimenté par la Bluetti Elite 100 V2** (décision 07/12) : mode **230 V + alim officielle RPi 5** ; pas d'UPS — **alarme HA sur l'état batterie Bluetti** pour éviter le crash RPi. Chaîne X1200/DC-DC abandonnée. Bluetti dans le placard, sortie vers l'étagère au-dessus de la banquette arrière |
| Van — réseau | 🔴 | **RUT240 en stock** (alimenté par la Bluetti, 12 V DC), mais aucune liaison Ethernet sur le RPi, aucun réseau van configuré et **pas encore de SIM 4G**. Le RPi utilise `192.168.129.16` sur le Wi-Fi maison |
| Van — boîtier | 🟡 | X1201-C1 monté ; silentblocs et coating restants ; compatibilité avec le X1200 non présumée |
| Van — capteurs | 🟡 | WiCAN Pro documenté comme physiquement installé ; **AirGuard Lupo SNZB-02UL** appairé. Dernière trame réelle retrouvée à 13:01 : 20,9 °C, 51,8 %, batterie 100 %, LQI 56/255 ; mesure fraîche à revalider. Lot P1 de **10 articles, ~121 € estimés**, température frigo incluse |
| Van — CAN/OBD | 🔴 | Aucun appareil WiCAN ni entité CAN dans le registre HA consulté ; aucune remontée réelle validée. Spec **v1.2** (~33 candidats). **Exosfer reporté** (07/12) → WiCAN Pro branché directement sur l'OBD, sans adaptateur |
| Esneux — pilote HA | 🟡 | HA accessible via Tailscale ; deux appareils **AirGuard Lupo/Serre** enregistrés. Signal Lupo précédemment satisfaisant à 12 m à travers murs |
| Esneux — Zigbee | 🟢 | ZBDongle-E déplacé du port noyau `1-2` vers `3-2`, puis une relance Z2M contrôlée. Test initial de 10 min puis contrôle à 23:50, près de 3 h après le changement : service actif, USB présent, MQTT connecté, aucune nouvelle coupure ni sous-tension. AirGuard Serre à 23:46 : **22,5 °C, 55,7 %, batterie 95 %, LQI 255/255**. Second dongle toujours commandé, réception non confirmée |
| Serre / maison | ⚪ | Développement fonctionnel et automatisations gelés ; AirGuard Serre = SNZB-02DR2 |
| Supervision AirGuard | 🟢 | `http://lupo:8123/airguard-supervision/0` : mesures, batteries, tension et historiques 24 h vérifiés. Lupo 100 %, Serre 95 % et 2700 mV. Pas d'entité LQI/linkquality/last_seen exposée, donc aucune alerte de péremption arbitraire |
| MCP HA Lupo | 🟡 | Relais local persistant M5 `[::1]:8123` → `192.168.129.16:8123`, aucune exposition Internet. Kimi et DeepSeek testés par appels réels read-only ; Claude configuré mais authentification Anthropic expirée ; Codex OAuth HA réussi mais modèles refusés par le compte. ChatGPT Web et MCP M5 non validés |
| Time Machine | 🟡 | v2.4.1 actif par Ingress, démarrage au boot, aucun port externe. Cron **03:17**, Europe/Brussels, rétention 30 et Smart Backup. Première copie `/media/timemachine/2026/11/2026-11-06-120648` : **10 fichiers, 52 KiB**, diff Lovelace sans changement. Restauration non testée, copie encore sur le même RPi |
| HA M5 | 🔴 | HA et Mosquitto Docker actifs. Zigbee2MQTT redémarre en boucle : le pont série cherche `/dev/tty.usbserial-1110`, absent du Mac |

## Décisions clés

| Date | Décision | Contexte |
|------|----------|----------|
| 2026-12-07 | **Exosfer reporté** : non utilisé pendant plusieurs mois → WiCAN Pro branché directement sur la prise OBD, sans adaptateur ni contrainte de compatibilité | Décision JC 07/12 ; lève le blocage « compatibilité Exosfer » pour l'intégration CAN de l'échéance 15/12 ; l'Exosfer reste disponible pour plus tard |
| 2026-12-07 | **Assiette/niveau retiré** : le nivellement automatique VB FullAir couvre le besoin → plus d'applicatif « niveau Lupo » sur iPhone (SPEC-ASSIETTE obsolète) | Décision JC 07/12 ; le van se met de niveau tout seul ; l'inclinomètre iPhone/MPU6050 est abandonné |
| 2026-12-07 | **RPi alimenté par la Bluetti** (230 V + alim officielle RPi 5) ; pas d'UPS — **alarme HA sur batterie Bluetti** pour éviter le crash RPi | Décision JC 07/12 ; chaîne X1200/DC-DC abandonnée ; Bluetti installée dans le placard, sortie vers l'étagère au-dessus de la banquette arrière |
| 2026-12-07 | **RUT240 alimenté par la Bluetti** (sortie 12 V DC → entrée 9–30 V du routeur) | Décision JC 07/12 ; évite la double conversion 230 V, libère une prise ; conso ~3–5 W négligeable |
| 2026-12-07 | **Intervention van : jeudi 10/12** — session locale (RUT240, WiCAN, Ethernet, câblage Bluetti → étagère) | Périmètre 15/12 = Zigbee + alimentation Bluetti + chaîne CAN + DS300 ; Cozmo, VB FullAir ASCU et HA écran van reportés |
| 2026-12-07 | **Second ZBDongle-E reçu, affecté au RPi Lupo** | L'arbitrage M5 vs van est tranché : le dongle est sur Lupo ; le M5 reste sans hub Zigbee opérationnel |
| 2026-12-07 | **Recharge Bluetti : à l'arrêt** (230 V camping / lieux visités type restaurant) ; WiCAN confirmé dans le véhicule ; **pas encore de SIM RUT240** | PV200 et chargeur alternateur non retenus pour l'instant ; le 4G distant attend une carte SIM |
| 2026-12-07 | **SPEC-CAN-BUS v1.2** : ajout `engine_oil_temp` (0x5C), `catalyst_temp` (0x3C/0x3D) + §3.3 Ford-spécifique (AdBlue, huile moteur, alternateur, confort, FAP) — à valider via FORScan/MS-CAN | Liste candidats étendue ~27 → ~33 paramètres ; lecture seule, aucune écriture ECU |
| 2026-12-07 | **VB FullAir hors OBD** : les paramètres suspension (hauteurs, pression, compresseur, ASCU) ne passent pas par le WiCAN Pro — unité ASCU propriétaire séparée | Chemin séparé à étudier si intégration voulue ; hors scope SPEC-CAN-BUS |
| 2026-11-30 | **Abandon du mode Zigbee GRILLPLATS** (indisponible sur l'exemplaire) → bascule sur Matter/Apple Home officiel | 4 essais de la séquence 10s/4×/8× sans aucun join reçu par Z2M malgré Permit Join ouvert ; la fiche Z2M avertit que le mode caché peut être retiré par firmware |
| 2026-11-30 | GRILLPLATS : sortie audio M5 + Chrome/Music au premier plan ; ON après 5 s, OFF après 90 s | Pas de micro, pas de détection YouTube précise et pas de JavaScript from Apple Events. Interrupteur manuel conservé ; cible inactive tant que la prise n'est pas appairée |
| 2026-11-30 | Diagnostic Matter par tentative contrôlée, réseau Apple TV puis test Apple Home/partage | Aucune trace de commissionnement visible dans les journaux consultés : cause non établie. Pas de flash Sonoff, reset Apple TV ou mise à jour corrective aveugle |
| 2026-11-10 | Cozmo : cerveau local (Ollama M1 gemma3:27b vision) plutôt que cloud GPT | Cohérent avec le zéro cloud ; M5 = hôte SDK, RUT240 = SSID 2,4 GHz dédié si besoin |
| 2026-11-06 | Exposer uniquement le MCP natif HA en lecture seule | Outils domotiques d'action filtrés ; boucle locale M5 et dernier kilomètre LAN, aucune exposition publique. Incendie, CO et sécurité restent locaux et déterministes |
| 2026-11-06 | Retenir Time Machine pour les instantanés de configuration, sans le confondre avec une sauvegarde complète | Copie et diff Lovelace validés ; aucune restauration sans confirmation spécifique, prochaine exécution automatique à vérifier et copie externe à prévoir |
| 2026-11-05 | Ne plus compter séparément les rôles RPi bureau et RPi van | Un seul hôte HAOS `lupo` observé au bureau ; 8 Go mesurés. Écart avec la ligne d'achat 4 Go conservé comme anomalie, sans créer un second appareil |
| 2026-11-05 | Traiter l'instabilité USB avant une nouvelle relance Z2M | Le premier redémarrage contrôlé avait restauré le réseau ~2 min avant une nouvelle déconnexion USB. Aucune sous-tension RPi signalée et aucune suspension USB |
| 2026-11-05 | Conserver le dongle sur le nouveau port USB `3-2` | Après changement de port et une seule relance : test de 10 min puis près de 3 h sans nouvelle coupure, mesures fraîches Serre jusqu'à 23:46. Pas de flash ni de mise à jour ; tester rallonge puis alimentation seulement en cas de récidive |
| 2026-11-05 | Ne pas déclarer AirGuard Lupo en panne sans nouvelle mesure | Les publications de 20:41 et 20:51 sont des valeurs retenues avec `linkquality:null` ; dernière trame réelle à 13:01. Réveil et contrôle à distance reportés au 06/11 |
| 2026-11-05 | Distinguer pilote Esneux actif et développement serre/maison gelé | Deux AirGuard enregistrés ; service Zigbee rétabli et mesure Serre validée, sans rouvrir le développement fonctionnel |
| 2026-11-05 | Auto-update sélectif : Supervisor + quatre modules ; HAOS/Core manuels | Sauvegarde complète `c38337a2`, prudence après l'ancien bug HAOS/NVMe |
| 2026-11-05 | Second ZBDongle-E maison/serre commandé | Livraison annoncée le 06/11 ; ne pas marquer reçu avant confirmation |
| 2026-07-11 | SD boot retenu pour Lupo | NVMe boot intermittent sur l'ancienne chaîne d'alimentation |
| 2026-07-11 | Hostname `lupo` + `ha supervisor repair` | Résolution du duplicate_os_installation avec le Docker M5 |
| 2026-07-09 | WiCAN Pro retenu | Cible OBD/CAN Ford Transit, HS-CAN + MS-CAN, 17+ entités à valider |
| 2026-06-13 | Architecture distribuée | Instances autonomes, supervision Tailscale |

## TTD — Pending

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

## TTD — Done

- [x] 2026-11-30 · 2 prises Sonoff S60ZBTPF achetées (bureau + van), remplaçant la reco TRETAKT ; usage van = coupure 230 V si batterie basse
- [x] 2026-11-30 · Confirmé que le mode Zigbee « caché » de la GRILLPLATS ne fonctionne pas (4 essais, reset OK, zéro join Z2M) ; pivot décidé vers Matter/Apple Home
- [x] 2026-11-30 · Accès RPi Home établi : SSH `root@192.168.128.132:22222` (clé M5) + MQTT `:1883` (user `addons`) ; Z2M piloté via MQTT (Permit Join) ; identifiants lus dans `system_user.json`/config Z2M
- [x] 2026-11-30 · RPi Home accessible sur `192.168.128.132` port 80 ; l'ancien diagnostic « non joignable au 10/11 » est soldé. Matter Server, Thread et Companion iOS configurés ; réseau Thread Apple préféré.
- [x] 2026-11-30 · Capteurs Companion M5 activés et package `IOT_HOME/maison/grillplats-enceintes-bureau.yaml` déployé après sauvegarde, contrôle de configuration et redémarrage. Cible switch toujours absente.
- [x] 2026-11-30 · Rapport d’appairage GRILLPLATS créé dans `JCH_Inbox/00_INBOX/2026-11-30_grillplats-enceintes-rapport-appairage.md` ; faits, hypothèses et pistes A–E distingués.
- [x] 2026-11-06 · MCP natif HA Lupo activé en lecture seule ; relais `launchd` vérifié actif sur `[::1]:8123` ; appels capteurs réels réussis dans Kimi et DeepSeek. Aucun outil d'action domotique ni exposition Internet.
- [x] 2026-11-06 · Tableau AirGuard validé : mesures, batteries, tension et historiques 24 h. Aucun seuil de fraîcheur ou LQI inventé ; sécurité non déléguée au LLM.
- [x] 2026-11-06 · Time Machine v2.4.1 configuré : planification enregistrée et journal relu, premier instantané de 10 fichiers/52 KiB, lecture et diff Lovelace AirGuard/map/dashboards vérifiés. Aucune restauration effectuée.
- [x] 2026-11-05 · Inventaire réel du RPi `lupo` : RPi 5 8 Go, SD 256 Go, HAOS sain, un dongle USB, Wi-Fi maison et Ethernet désactivé.
- [x] 2026-11-05 · Diagnostic des deux Zigbee2MQTT : arrêt après événement USB sur RPi ; pont série sans dongle sur M5.
- [x] 2026-11-05 · Retest RPi avec redémarrage Z2M autorisé : dongle et réseau reconnus, MQTT online, deux AirGuard joints ; nouvelle coupure USB après ~2 min, aucune mesure fraîche validée. `throttled=0x0` et port USB forcé actif.
- [x] 2026-11-05 · Dongle déplacé de `1-2` vers `3-2`, puis une relance Z2M : 10 min de stabilité USB/Zigbee/MQTT et aucune nouvelle coupure. AirGuard Serre réveillé à 21:04 : mesures fraîches 20,4 °C, 62,2–63,2 %, batterie 95 %, LQI 236–255/255.
- [x] 2026-11-05 · Contrôle final à 23:50 : Z2M actif, dongle présent, MQTT connecté, aucune sous-tension ni déconnexion USB depuis le changement de port. AirGuard Serre à 23:46 : 22,5 °C, 55,7 %, batterie 95 %, LQI 255/255. Dernière trame réelle Lupo retrouvée à 13:01 ; publications ultérieures retenues, sans preuve de mesure fraîche.
- [x] 2026-11-05 · Diagnostic WiCAN/RUT240 : aucun appareil/entité WiCAN enregistré, aucune liaison RUT240 Ethernet ; tests véhicule restant nécessairement locaux.
- [x] 2026-11-05 · Vérification constructeur X1200 : 5,1 V/5 A, deux 18650, jauge I²C ; prix et compatibilité du boîtier non validés.
- [x] 2026-11-05 · Pilote HA Esneux : deux AirGuard appairés, zones Serre/Lupo et test de signal documentés.
- [x] 2026-11-05 · Auto-update sélectif activé après sauvegarde ; aucune mise à jour HAOS/Core forcée.
- [x] 2026-10-22 · Échéance van unifiée au 15/12.
- [x] 2026-10-01 · Boot RPi résolu, NVMe retiré, HAOS 18.3.
- [x] 2026-11-09 · Karotz ressuscité : flash miniil Karotz OS + OpenKarotz, WiFi WPA/TKIP sur RUT240 dédié, interface web sur `http://192.168.129.250`.
- [x] 2026-11-10 · Fichier de travail Cozmo créé (`iot-companion/cozmo-reborn/README.md`) + leçons Karotz backportées dans `resurrection-karotz-2026-11-09.md`.
- [x] 2026-11-10 · Sous-tension Lupo contrôlée : capteur `off`, alerte Repairs acquittée après déplacement propre + re-rallumage ; RPi joignable (ping 9,5 ms).
- [x] 2026-11-10 · Surveillance box Proximus automatisée : `bin/pka-watch-box` + `scripts/box_monitor.py` + LaunchAgent (08:00/11:00, mail si anomalie). Relevé 15 min : 0 coupure, WAN 28 ms.
- [x] 2026-11-10 · RPi Home diagnostiqué : non joignable (mDNS, scan IP/MAC, Tailscale, ports 8123/22 fermés) — HAOS non booté.

## Historique sessions

| Date | Résumé | Livrable |
|------|--------|----------|
| 2026-12-08 | WiCAN Pro en main : checklist banc sans véhicule (alim 12 V pin 16/4-5, Wi-Fi 2,4 GHz, MQTT, HA) + pigtail femelle OBD2 référencé (~10 €) ; pointer OPERATIONS-CAN-OBD | `iot-van/BENCH-TEST-WICAN.md`, `iot-van/OPERATIONS-CAN-OBD.md` |
| 2026-11-30 | GRILLPLATS : mode Zigbee caché écarté (4 essais, zéro join) ; pivot Matter/Apple Home ; accès SSH/MQTT RPi Home documentés | `thread-iot.md`, `wiki/Daily/2026/11/2026-11-30-inventaire-lupo-vetalyx-dette-diaho-grillplats-pivot-matter.md` |
| 2026-11-30 | GRILLPLATS bureau : socle Matter/Thread/capteurs/package préparé ; appairage en échec sans cause établie ; aucune commande électrique. Lisibilité terminal traitée côté AI_IT_TOOLS | `JCH_Inbox/00_INBOX/2026-11-30_grillplats-enceintes-rapport-appairage.md`, `JCH_Inbox/03_PROJECTS/11_IOT/IOT_HOME/maison/grillplats-enceintes-bureau.yaml`, `wiki/Daily/2026/11/2026-11-30-grillplats-matter-automatisation-préparée-et-diagnostic-appa.md` |
| 2026-11-10 | Cozmo compagnon IA : analyse + fichier de travail `iot-companion/cozmo-reborn/README.md` + backport Karotz | `iot-companion/cozmo-reborn/README.md`, `iot-companion/karotz-reborn/resurrection-karotz-2026-11-09.md` (backport), `INDEX.md`, `thread-iot.md`, `wiki/Daily/2026/11/2026-11-10-cozmo-compagnon-ia-corrections-wildnexus-caméra-et-graphe.md` |
| 2026-11-10 | Box Proximus automatisée + sous-tension Lupo résolue + RPi Home non joignable | `bin/pka-watch-box`, `scripts/box_monitor.py`, `bin/install-box-watch-launchd.sh`, `_local/launchd-plists/com.dobby.pka-watch-box.plist`, `iot-companion/karotz-reborn/rapport-box-proximus-15min-2151-2026-11-10.md`, `iot-van/_archive/99_REFERENCES/claude-ha-mcp_2026-11-10/`, `thread-iot.md` |
| 2026-11-09 | Résurrection du Karotz (miniil OS + OpenKarotz) : WiFi WPA/TKIP, correctif serveur web (inetd), installation OpenKarotz | `iot-companion/karotz-reborn/resurrection-karotz-2026-11-09.md`, `iot-companion/karotz-reborn/README.md`, `thread-iot.md`, `wiki/Daily/2026/11/2026-11-09-résurrection-du-karotz-miniil-os-openkarotz.md` |
| 2026-11-06 | MCP HA natif read-only, dashboard AirGuard et première copie Time Machine ; Kimi/DeepSeek testés, limites Claude/Codex/ChatGPT consignées ; sous-tension RPi à traiter | `scripts/ha_mcp_loopback_proxy.py`, `scripts/mcp_ha_lupo_readonly.sh`, `scripts/launchd/com.jchytech.pka-ha-mcp-lupo-loopback.plist`, `thread-iot.md`, `INDEX.md`, `IOT_GENERAL/_archive/executive-summary.md`, `wiki/Daily/2026/11/2026-11-06-mcp-home-assistant-et-lightroom-testes.md` |
| 2026-11-05 | Changement de port USB du dongle : près de 3 h sans nouvelle coupure, mesures Serre validées à 23:46 ; Lupo toujours sans trame réelle depuis 13:01, réveil reporté au 06/11 | `thread-iot.md`, `INDEX.md`, `IOT_GENERAL/_archive/executive-summary.md`, `IOT_GENERAL/_shared/hub-esneux.md`, `hardware-state.md`, `wiki/Daily/2026/11/2026-11-05-stabilisation-zigbee-rpi-et-revue-multiprojet.md` |
| 2026-11-05 | Retest Zigbee RPi avec redémarrage contrôlé : reprise temporaire puis nouvelle déconnexion USB ; aucune mesure fraîche avant la coupure | `thread-iot.md`, `INDEX.md`, `hardware-state.md` |
| 2026-11-05 | Inventaire réel, consolidation P1, diagnostic Zigbee/M5 et WiCAN/RUT240 ; aucune reconfiguration distante | `thread-iot.md`, `hardware-state.md`, `iot-van/OPERATIONS-CAN-OBD.md`, `IOT_GENERAL/_shared/procurement-register.md` |
| 2026-11-05 | Bilan HA van/Esneux, appairage AirGuard, commande du second dongle, clarification des cibles et achats | `thread-iot.md`, `INDEX.md`, `hardware-state.md` |
| 2026-11-05 | Auto-update sélectif après sauvegarde ; Healthy + Supported, LAN/Tailscale/MQTT validés | `thread-iot.md` |
| 2026-10-01 | RPi réparé, HAOS 18.3, Zigbee2MQTT opérationnel ; liste capteurs créée ; WiCAN physiquement installé | `iot-van/LISTE-CAPTEURS-ZIGBEE-2026-10-01.md` |
| 2026-07-11 | RPi Lupo stabilisé sur SD, hostname `lupo`, double instance HA résolu | `MEMORY.md` |
| 2026-07-09 | Diagnostic boot NVMe et WiCAN Pro retenu | documentation van |
| 2026-07-08 | Assemblage initial RPi van ; échec du boot NVMe | — |
| 2026-06-30 | Réception du matériel RPi initial et commande du van | — |

## Topics

- [Zigbee](topic-zigbee.md) — 🟡 coordinateurs Lupo (canal 11) + M5 (canal 15) opérationnels ; AirGuard ré-appairés ; valve + LuxSerre à ré-appairer.

## Liens

- Index : `INDEX.md`
- Liste P1 : `iot-van/LISTE-CAPTEURS-ZIGBEE-2026-10-01.md`
- Hardware PKA : `../../04_PILOTAGE_STRATEGIQUE/hardware-state.md`
- Boot NVMe : `iot-van/SOLUTION-BOOT-NVME-2026-07-09.md`
- Assemblage : `iot-van/ASSEMBLAGE-RPi5-VANLIFE.md`
- Diagnostic CAN : `iot-van/OPERATIONS-CAN-OBD.md`
- Spécification CAN : `iot-van/specs/SPEC-CAN-BUS.md`
- Procurement : `IOT_GENERAL/_shared/procurement-register.md`
- Appairage Zigbee : `iot-van/PROCEDURE-APPAIRAGE-ZIGBEE-2026-10-05.md`
- Hub Esneux, architecture cible : `IOT_GENERAL/_shared/hub-esneux.md`

---

*Fichier maintenu par Dobby 🦉 ; les états confirmés priment sur les anciennes BOM et architectures cibles.*