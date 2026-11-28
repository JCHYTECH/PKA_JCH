# Analyse veille WildNexus DEVICE — album « wildnexus » (12 captures)

> Dobby 🦉 — 2026-11-28.
> Source : 12 captures exportées de Photos (album wildnexus), OCR + gouvernance `wildnexus-governance` + thread device.
> Objectif : détecter des idées à intégrer dans le device, avec l'**étape d'intégration (versioning)**.

---

## 1. Intérêt primaire

**Proton AI Core Vision+** (`protonverse.io` / CrowdSupply) — carte **ESP32-S3 + caméra OV5640 + micro I2S MEMS (ICS-43434) + IMU ICM-42670-P + 8 Mo PSRAM + microSD + élément sécurisé ATECC608B + charge Li-Po MCP73831**.

C'est l'architecture WildNexus P0 quasi à l'identique (MCU + caméra + micro I2S + SD). **Ça valide ADR-013 (micros I2S MEMS)** sur le plan marché, et ça fait remonter **2 candidats P1** : l'élément sécurisé et l'IMU.

---

## 2. Cartographie des captures (filtre P0)

| Capture | Contenu | Verdict P0 |
|---|---|---|
| protonverse.io | Proton AI Core Vision+ (ESP32-S3 + OV5640 + I2S MEMS + SD + ATECC608B + IMU) | ✅ valide ADR-013 ; 2 candidats P1 |
| @audubon_nc (reel + article) | « New Technology Brings Bird Monitoring to the Next Level » — Pine Island installe des enregistreurs pour détecter les oiseaux discrets de marais (Osprey, Purple Martin, Black Rail) | ✅ valide le cas d'usage ARU, aucun changement matériel |
| birdweather.com | Réseau communautaire de monitoring acoustique d'oiseaux (PUC) | ✅ référence positionnement (réseau) |
| soundingstory (BAROm1) | Micro de terrain haut de gamme (Yasushi Utsunomiya) | ⏳ P1+ (P0 = MEMS cheap) |
| @entrenology — MLX90640 | Caméra thermique « voit la chaleur dans le noir » (~60 $) | ⏳ candidat P1+ (animal à sang chaud, nuit) |
| @entrenology — AS3935 | Détecteur de foudre | ❌ hors scope |
| databot 2.0 | Multi-capteurs éducatif (LiPo/BLE/WiFi) | ❌ pas P0 (référence seulement) |
| HW-198 (photos JC) | Module micro électret analogique (MAX9814/MAX4466) | ⚠️ à réconcilier avec ADR-013 (voir §3.5) |
| Developpez — effet Doppler | Géolocalisation audio par bruit d'avion (privacy) | ⚠️ note gouvernance (voir §3.6) |

---

## 3. Actions proposées + versioning

### 3.1 ✅ Confiance ADR-013 — aucune action
Le marché (Proton ICS-43434) confirme le choix **I2S MEMS**. Pas de changement. Consigner une ligne de veille dans `06_ADJACENT/`.

### 3.2 🔐 Élément sécurisé ATECC608B → P1 (renforce ADR-010/011)
Racine de confiance matérielle : identité device + signature des messages LoRa. P0 n'en a pas besoin (LoRa P2P court, pas d'auth). **Intégration** : amender ADR-011 (cycle de vie des clés) ou produire **ADR-015** (numéro libre). Statut : **P1**.

### 3.3 🧭 IMU ICM-42670-P → P1 optionnel
Détection tilt/tamper (position du boîtier). Off-P0 (capteur = conso + complexité, scope lock). **Intégration** : backlog P1, pas d'ADR pour l'instant.

### 3.4 🌡️ Caméra thermique MLX90640 → P1+ candidat
Détection animal à sang chaud de nuit — intéressant pour le déclenchement, mais conso/processing élevés. **Intégration** : documenter dans `06_ADJACENT/` comme capteur candidat, brancher sur ADR-008 (interface capteurs extensible) au moment venu. Statut : **P1+**.

### 3.5 ⚠️ Réconcilier l'interface micro (P0, gate « micros/PIR »)
ADR-013 spécifie **SPH0645LM4H-B (I2S)**, mais le matériel commandé = **MEMS TDK**, et ta photo HW-198 = module **électret analogique**. Trois références différentes. **Intégration** : lever ce point **pendant le gate de reprise « micros/PIR »** (relever la référence réelle + trancher I2S vs analogique). C'est déjà dans « reste à prouver » du thread — la veille le rend prioritaire.

### 3.6 🛡️ Note privacy audio (effet Doppler) → 1 ligne dans ADR-010
Le bruit de fond d'un enregistrement peut géolocaliser (démo avion/ADS-B). P0 atténue déjà (audio brut local + seules les features spectrales partent en LoRa). **Intégration** : ajouter une phrase dans ADR-010 (RGPD/privacy) : « l'audio brut reste local, jamais transmis ».

### 3.7 🎯 Positionnement « WildNexus = ARU DIY »
@audubon_nc + BirdWeather confirment la catégorie (Autonomous Recording Unit pour espèces discrètes). Pas un changement device, mais un argument positionnement → `09_PRODUCT_SHEETS/` ou `executive-summary.md`.

---

## 4. Livrable & routing

- Cette analyse → `TEAM_Inbox/` (ce fichier).
- Les candidats **P1/P1+** (élément sécurisé, IMU, thermique) → à inscrire dans `thread-wildnexus.md` (backlog P1).
- La veille brute (12 captures) → archivée dans `03_WILDNEXUS/WILDNEXUS_DEVICE/06_ADJACENT/veille-2026-11-28-album-wildnexus/`.
- Le point **3.5 (interface micro)** → à ajouter explicitement à la liste des gates de reprise.

*Reel analysé par OCR des captures (les légendes @audubon_nc / @entrenology / protonverse sont intégralement récupérées). Pour un reel précis, je peux le re-télécharger avec `instagram_reel_ocr.py` si tu me donnes l'URL.*

---

## 5. Follow-up — synthèse de chants d'oiseaux (2 captures, 28/11)

**Contenu** : reel « that can recreate the sound of any bird » (Arduino, #arduinoproject, 5 117 likes) + `@yannickjacquet` « Missing Bird » (ESP32, générateur de chants synthétiques — analysé via `instagram_reel_ocr.py`).

**Idée centrale** : la direction **inverse** de WildNexus — *générer* des chants d'oiseaux au lieu de les capturer/classer.

**Actions + versioning :**

| Idée | Projet | Verdict / intégration |
|---|---|---|
| Data augmentation synthétique (espèces rares, peu de données) | NEXUS_ACOUSTIC | **P1 recherche** — à noter au backlog quand le pipeline rouvre |
| Signal de test généré (ground truth connu) | NEXUS_ACOUSTIC + validation device | outillage optionnel pour SOP-13→15 |
| Playback / leurre sur le device | WILDNEXUS_DEVICE | ❌ **rejet P0** (pas de haut-parleur/DAC, conso, scope lock) — P1+ conceptuel + **flag éthique** (perturbation des oiseaux) |

**Verdict gouvernance** : la synthèse est **hors P0** (P0 = capture + trigger binaire + features spectrales). Le seul usage légitime à court terme = **signaux de test synthétiques** pour valider la chaîne acoustique (SOP-13→15). Le playback/lure est à écarter (éthique + matériel).

*Compte exact de la capture (5 117 likes) non identifié — username absent de l'OCR ; `@yannickjacquet` est le concept le plus proche, analysé à la place.*
