# WILDNEXUS_BAT — Détecteurs de chauves-souris (référence)

> ⚠️ **Ceci n'est PAS un sous-projet.**
> Dossier de **trace/référence** pour conserver les outils de détection de chauves-souris repérés.
> Décision JC 2026-12-03 : « pas un projet, on en a assez, mais important de garder une trace de cet outil ».
> Le portefeuille WILDNEXUS reste inchangé : **WILDNEXUS_DEVICE** (capture) + **INSECTNET** + **NEXUS_ACOUSTIC** (classification).

---

## 01Space ESP32 Bat Detector Display

- **Référence repérée le** : 2026-12-03
- **Source** : https://github.com/Sarah-C/01Space_ESP32_Bat_Detector_Display
- **Auteur** : Sarah-C (GitHub)
- **Nature** : afficheur de fréquence temps réel pour détecteur de chauves-souris
- **Statut** : trace archivée — **aucun achat, aucun montage, aucune intégration** prévus

### Ce que ça fait

Code Arduino pour la carte **01Space ESP32-C3-OLED-Pico** (ESP32-C3 + écran OLED 0,42″),
reliée au circuit du **Haynes Build Your Own Bat Detector Kit** : le kit transforme les
ultrasons des chauves-souris en son audible, et ce code affiche en plus la **fréquence
écoutée** sur l'OLED en temps réel.

### Spécifications du détecteur (kit Haynes / Franzis)

- **Technologie** : hétérodyne analogique (transforme l'ultrason en son audible)
- **Plage** : **20 kHz → 100 kHz** (accordable)
- **Alimentation** : pile **9 V** — **~25 h** d'observation
- **Montage** : **sans soudure** (PCB SMD pré-équipée), boîtier carton fourni
- Âge conseillé : 14+

### Contenu du dossier (copies locales — la trace est autonome)

| Fichier | Rôle |
|---------|------|
| `src/FrequencyMeterSimple_Final.ino` | ✅ Firmware à flasher (1 interruption + polling timer) |
| `src/FrequencyMeter3.ino` | Prototype historique (lib interruption Espressif) — pour intérêt |
| `src/README-original.md` | README d'origine du repo (copie texte) |
| `images/01-apercu.png` | Vue d'ensemble du montage |
| `images/02-frequence.png` | Affichage de la fréquence |
| `images/03-cablage.png` | **Schéma du câblage** (ESP32 + OLED + buck 9V→5V) |
| `images/04-test-ultrasons.png` | Test au générateur d'ultrasons (onde carrée) |

### Câblage / broches (extrait du code `FrequencyMeterSimple_Final.ino`)

- **Entrée fréquence** → **GPIO 8** (`attachInterrupt(8, IRQcounter, RISING)`).
  ⚠️ Le code définit `freqInputPin GPIO_NUM_7` mais ne l'utilise **pas** en version finale :
  l'interruption est câblée en dur sur la **pin 8**. Ne pas se fier au `#define`.
- **OLED I2C** → **SDA = GPIO 5**, **SCL = GPIO 6** (`Wire.begin(SDA_PIN, SCL_PIN)`).
- **Écran** : SSD1306 **72×40** (0,42″) via lib **U8g2** (`U8G2_SSD1306_72X40_ER_F_HW_I2C`).
- **Mesure** : compteur d'impulsions remis à zéro toutes les **250 ms** → fréquence = `compteur × 4`.
- **Alimentation** : **buck converter 9 V → 5 V** depuis la pile 9 V du kit.

### Matériel

- Carte **01Space ESP32-C3-OLED-Pico** (ESP32-C3 + OLED 0,42″) — AliExpress
- **Haynes Build Your Own Bat Detector Kit** (= kit **Franzis Fledermaus-Detektor**)
- **Buck converter 9 V → 5 V**
- (test) générateur d'ultrasons bon marché (module onde carrée)

### Coût estimé (unité, prix retail)

| Poste | Prix |
|-------|------|
| Kit Haynes / Franzis (le détecteur) | ~30–40 € |
| Carte 01Space ESP32-C3-OLED-Pico | ~5 € |
| Buck converter 9 V → 5 V | ~1–2 € |
| **Total** | **~45 €** |

Le gros du coût et de la valeur est dans le **kit Haynes/Franzis** ; l'ajout ESP32+OLED
(l'affichage de fréquence) ne coûte que ~6 €. Prix loisir, pièce unique — pas de PCB ni d'économie d'échelle.

### Dimensions

- **Carte ESP32-C3-OLED** : format « super mini », ~**28 × 20 mm** (taille d'un timbre-poste) ; écran 0,42″ (64×32 px).
- **Détecteur (kit)** : petit boîtier à main ~**10 × 7 × 3 cm** (ordre de grandeur) — référence de taille : pile 9 V (PP3, 48×26×17 mm) + PCB SMD + haut-parleur, boîtier carton.

### Où l'acheter

- **Amazon.fr** — Haynes HBD2766 Bat Detector Building Kit (ASIN `B07PWQZPC3`), livre en Belgique :
  https://www.amazon.fr/dp/B07PWQZPC3
- **Équivalent Franzis** (même kit, marque allemande, souvent ~29–35 €) — recherche « Franzis détecteur chauve-souris kit » sur Amazon.fr ; ref. Franzis `65141-7` / `4019631670137`
- **eBay** — « Haynes Bat Detector Kit » : https://www.ebay.com/itm/880025259828
- **AliExpress** — carte 01Space : https://www.aliexpress.com/item/1005004942536689.html

### Vidéos YouTube

Aucune vidéo ne couvre **exactement** l'assemblage « afficheur de fréquence Sarah-C sur kit Haynes ».
Les plus utiles, par ordre de pertinence :

1. **« Build Your Own Bat Detector with Analog Parts! »** — element14 presents (2022)
   Montage d'un détecteur hétérodyne analogique (le principe du kit) : composants, PCB, boîtier, sortie terrain.
   https://www.youtube.com/watch?v=pqAeHEvl7ag

2. **« $2 Aliexpress Module is FANTASTIC? — ESP32 C3 OLED 64×32 »** — Hacktuber (2025)
   La carte **exacte** (ESP32-C3 + OLED 0,42″ 64×32) : pinout, flashage, exemples.
   https://www.youtube.com/watch?v=kxe7LhoTPgI

3. **« THIS $1 Aliexpress Module ESP32 C3 OLED is INCREDIBLE? »** (2025)
   Autre présentation de la même carte OLED 0,42″.
   https://www.youtube.com/watch?v=vh-dQe9X4Nw

### Liens d'origine

- Repo GitHub : https://github.com/Sarah-C/01Space_ESP32_Bat_Detector_Display
- Carte 01Space : https://www.aliexpress.com/item/1005004942536689.html
- Template carte : https://templates.blakadder.com/01space_ESP32-C3-0_42LCD.html
- Photos câblage (grandes) : https://imgur.com/gallery/J18tl9b
- Test écrit du kit Franzis : https://www.stefanbion.de/test-franzis-fledermaus-detektor

### Pertinence WildNexus (convergence hardware)

- **Convergence de compétence** : même famille **ESP32** (WildNexus = ESP32-S3, ici ESP32-C3) → même
  écosystème Arduino/ESP-IDF, firmware Forge transférable. Et les deux utilisent un buck DC-DC.
- **Pas de réutilisation matérielle** : le front-end audio est opposé. WildNexus = 2× MEMS Knowles
  SPH0645LM4H-B I2S à **16 kHz** (bande audible) ; le bat = **hétérodyne analogique 20–100 kHz**.
  Le micro WildNexus ne peut pas entendre une chauve-souris. Le bat couvre exactement la bande que
  WildNexus ne couvre pas. Aucun écran dans WildNexus ; ici un OLED 0,42″.

**Conclusion** : référence d'**approche** (faire de l'ultrason pas cher), pas une brique à plugger dans le device.
Un éventuel volet « chauves-souris » sur WildNexus exigerait de changer le front-end audio, pas de réutiliser ce hardware.
