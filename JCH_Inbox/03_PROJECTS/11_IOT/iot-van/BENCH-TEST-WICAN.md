# BENCH-TEST-WICAN — Banc de test WiCAN Pro (sans véhicule)

> **Statut :** checklist prête à exécuter — non encore réalisée
> **Création :** 2026-12-08 · Dobby 🦉
> **Matériel :** WiCAN Pro en main (hors du van) · pigtail femelle OBD2 à prévoir
> **Références :** [SPEC-CAN-BUS](specs/SPEC-CAN-BUS.md) · [OPERATIONS-CAN-OBD](OPERATIONS-CAN-OBD.md) · [datasheet MeatPi WiCAN PRO rev 1.0](https://docs.meatpi.com/wican-pro/hardware/datasheet/)

---

## 1. Objectif et périmètre

Valider la **chaîne réseau + MQTT + Home Assistant** du WiCAN Pro hors de Lupo,
avant l'intervention sur place. C'est la moitié « réseau » de
`OPERATIONS-CAN-OBD.md` §4–5, réalisable au bureau.

**Ce banc ne valide PAS** (exige la présence dans Lupo, contact/moteur) :
données véhicule (PIDs, MS-CAN pins 3/11, HS-CAN pins 6/14), TPMS, portes,
batterie porteur, carburant, négociation réelle sur le Ford Transit Custom.

---

## 2. Matériel

- WiCAN Pro (en main)
- **Pigtail femelle OBD2 16 fils** (ex. YAODHAOD `B0F5G9Z4DM`, ~10 €) — ou câble d'alim OBD dédié
- **Alimentation 12 V DC (7–18 V)** — une petite alim/batterie 12 V suffit
  (module : ~50–120 mA actif, ~3,8 mA en veille)
- **Multimètre** (contrôle de continuité fil ↔ broche)
- **Réseau Wi-Fi 2,4 GHz** (RUT240 ou réseau maison) — le WiCAN Pro est **2,4 GHz only** (802.11 b/g/n)
- **RPi 5 HAOS avec Mosquitto** (broker MQTT)
- Téléphone ou ordinateur (navigateur) pour l'interface web

---

## 3. Étape 0 — Alimentation (sécurité, non négociable)

1. **Vérifier au multimètre** la correspondance fil ↔ broche du pigtail :
   - **pin 16 = +12 V** (batterie)
   - **pin 4 = masse châssis** · **pin 5 = masse signal**
2. Alimenter : **+12 V → pin 16**, **− → pin 4 (et 5)**. Plage **7–18 V**.
3. **Contrôler la polarité AVANT d'enficher le WiCAN** — une inversion peut griller le module.
4. Enficher le WiCAN dans la femelle, mettre sous tension, observer les LED
   (patterns : doc MeatPi « LED patterns »).
5. **Ne jamais alimenter par l'USB-C** : il ne sert qu'au flash du firmware, il n'alimente pas le module.

---

## 4. Étape 1 — Mise sous tension et accès web

1. Au premier démarrage, le module diffuse un point d'accès :
   - **SSID `WiCAN-XXXX`** (4 derniers du MAC) · **mot de passe usine `12345678`** (valeurs wican-fw, à confirmer sur l'étiquette/la doc du module)
2. Rejoindre l'AP depuis le téléphone/PC, puis ouvrir **`http://192.168.4.1`**.
3. Relever : **version firmware**, configuration actuelle, état du module.
   **Ne pas flasher par réflexe** (règle OPERATIONS-CAN-OBD §4.5).
4. Alternative firmware v6 (beta) : un **Quick Setup** se lance dans le navigateur ;
   sa première moitié (Wi-Fi + AP + broker) se fait **sans véhicule** — choisir
   « Finish without vehicle data » à l'étape véhicule.

---

## 5. Étape 2 — Mode station (Wi-Fi 2,4 GHz)

1. Passer le WiCAN en **mode station** (client Wi-Fi).
2. Saisir le **SSID 2,4 GHz** du réseau local + mot de passe (si RUT240 : vérifier que le 2,4 GHz est activé).
3. Relever l'**adresse IP DHCP** attribuée ; vérifier que le WiCAN rejoint le réseau et répond.

---

## 6. Étape 3 — MQTT

1. Dans **Settings → MQTT** : activer MQTT, renseigner :
   - **URL/port du broker** : IP du RPi HAOS, **1883** (ou 8883 TLS)
   - **user / pass dédiés** (jamais le compte admin HA)
2. **Discovery prefix** `homeassistant/` (défaut) · **base topic** `wican/`.
3. Vérifier dans le **log Mosquitto** que le client WiCAN se connecte, sans boucle connexion/déconnexion.
4. Observer les topics publiés (statut, uptime, réseau) — **aucune donnée véhicule attendue** à ce stade.

---

## 7. Étape 4 — Découverte Home Assistant

1. HA : **Paramètres → Appareils et services → MQTT**. Un **appareil WiCAN** doit apparaître.
2. Noter les entités réellement créées (uptime, statut réseau…). Les valeurs
   `unknown` / `unavailable` sont un résultat **normal** hors véhicule, pas des zéros.
3. **Ne pas créer à la main** les anciens noms (`sensor.vehicle_speed`, `sensor.engine_rpm`, etc.).

---

## 8. Étape 5 — Sauvegarde

1. Sauvegarder **firmware + configuration** WiCAN hors Git (aucun secret dans les notes).
2. Consigner la **correspondance topics ↔ entités** réellement observées.

---

## 9. Critère de réussite du banc

- WiCAN en ligne (mode station) · connecté à Mosquitto · appareil + entités de
  **statut** visibles dans HA. **Aucune donnée véhicule n'est requise à ce stade.**

---

## 10. Ce qui reste pour Lupo (post-banc)

Enchaîner sur `OPERATIONS-CAN-OBD.md` §3–6 : alimenter/connecter le RUT240, relever
le montage OBD (Exosfer reporté), puis tests contact → moteur → carrosserie → trajet.
