# Pédagogie — Comprendre le CAN bus (pour tous)

> **Statut :** document pédagogique — pas une spécification technique signée.
> **Date :** 2026-12-07 · Dobby 🦉
> **Véhicule :** Westfalia Kelsey 2026 — Ford Transit Custom V710 « Lupo »
> **Complète :** [`SPEC-CAN-BUS.md`](specs/SPEC-CAN-BUS.md) · [`OPERATIONS-CAN-OBD.md`](OPERATIONS-CAN-OBD.md) · [`ADR-006`](adr/ADR-006-obd-can-wican-pro.md)

---

## 1. Ce que c'est

**CAN** = *Controller Area Network*, inventé par Bosch dans les années 1980. C'est le **système nerveux du véhicule** : un réseau par lequel tous les calculateurs (moteur, boîte, ABS, carrosserie, climatisation…) se parlent en continu. Une voiture moderne est moins un ensemble de pièces qu'un réseau de petits ordinateurs qui échangent des messages.

## 2. Comment ça circule

Deux fils seulement : **CAN-High** et **CAN-Low**, torsadés ensemble. Le signal est *différentiel* (c'est la différence de tension entre les deux fils qui porte l'information), ce qui le rend quasi insensible aux parasites électriques — essentiel dans un compartiment moteur.

## 3. Pas de maître, que des messages

Contrairement à Ethernet ou au Wi-Fi (où un serveur adresse un client), le CAN est en **diffusion (broadcast)** :

- chaque calculateur envoie des messages porteurs d'un **identifiant numérique** (ex. `0x225B1D`) ;
- tous les autres écoutent et ne retiennent que ce qui les concerne ;
- pas de chef d'orchestre, pas d'adresse IP.

Si deux calculateurs émettent en même temps, le message avec l'identifiant le plus bas (donc le plus prioritaire) gagne — c'est l'**arbitrage**.

## 4. Les deux réseaux d'un Ford (le point clé pour nous)

```
   PCM (moteur) ──► HS-CAN  (500 kbit/s)  ◄── vitesse, régime, températures, carburant
                    │   rapide : moteur / boîte / ABS
                    │
              GATEWAY (BCM)  ── pont entre les deux bus
                    │
   BCM (carrosserie) ► MS-CAN (125 kbit/s) ◄── portes, pneus (TPMS), clim, fenêtres, batterie
                        moyen : confort / carrosserie
```

| Bus | Vitesse | Rôle | Exemples de données |
|---|---|---|---|
| **HS-CAN** (High Speed) | 500 kbit/s | réactif, moteur/boîte/ABS | vitesse, régime, températures, carburant |
| **MS-CAN** (Medium Speed) | 125 kbit/s | confort/carrosserie | portes, pneus, clim, fenêtres, batterie |

Le **gateway** (souvent le BCM) fait le pont : il ne laisse pas tout passer d'un bus à l'autre, par sécurité.

## 5. Où entre l'OBD-II

La prise **OBD-II** (16 broches, sous le volant) est une **fenêtre de diagnostic** sur ces bus. Sur Ford, deux paires de broches correspondent justement aux deux réseaux :

- broches **6 / 14** → **HS-CAN**
- broches **3 / 11** → **MS-CAN**

C'est pour cela que nous avons retenu le **WiCAN Pro** (il lit les deux bus), plutôt qu'un dongle basique qui ne verrait que le HS-CAN.

## 6. Les PIDs — la partie « standard »

Le protocole de diagnostic standard (SAE J1979, « Mode 01 ») permet de **demander** une valeur par son numéro de paramètre :

> On envoie `0x0D` → le véhicule répond « vitesse ».
> On envoie `0x0C` → il répond « régime moteur ».

Cela couvre ~60 paramètres *génériques* (vitesse, RPM, températures, charge…). **Mais** : leur présence et leur interprétation restent propres à chaque véhicule — rien n'est garanti sans test.

## 7. Le constructeur — la partie « riche »

Les données intéressantes (portes, TPMS, FAP, AdBlue, huile…) ne sont **pas** des PIDs standard : ce sont des **messages constructeur** sur le MS-CAN, avec un identifiant et un décodage bit à bit propres à Ford. Pour les lire, il faut connaître leur ID et leur mapping — exactement ce que fait **FORScan**, et ce que notre spec appelle « à identifier sur le véhicule réel ».

## 8. Pourquoi la suspension VB n'est pas dedans

Le **VB-ASCU** (unité de la suspension VB Air) est un calculateur **ajouté après coup** (aftermarket). Il a son propre câblage (capteurs de hauteur, capteur de pression, compresseur) et **ne publie rien sur le HS/MS-CAN du Ford** que la prise OBD expose. Il a peut-être son propre petit bus privé, mais il n'est pas relié au réseau Ford pour nos usages → c'est un **chemin séparé**, hors du WiCAN Pro.

## 9. En une phrase

> Le WiCAN Pro branché sur l'OBD peut lire le **HS-CAN** (moteur, via PIDs standard) **et** le **MS-CAN** (carrosserie, via mapping Ford) → les ~33 candidats de la spec v1.2. La suspension VB Air est un troisième monde, hors de cette prise.

---

*Document pédagogique maintenu par Dobby 🦉 — 2026-12-07.*
