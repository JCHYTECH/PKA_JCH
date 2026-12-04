# Plan — IP statiques locales LAN (bureau Esneux)

> **Dobby 🦉 — 2026-12-02** · Source de vérité des IP : `_local/network-hosts.json`
> **Décision :** fixer les appareils critiques sur des **IP statiques locales** dans le pool
> `192.168.128.128 → 192.168.128.254` (pool « IP fixes » de l'Internet Box Proximus, non
> distribué par le DHCP → zéro collision, survit aux coupures de courant).

---

## 1. Contexte — pourquoi des IP statiques (pas des réservations DHCP)

La box est une **Internet Box Proximus (bbox4)**, pas une b-box3 :
- réseau `192.168.128.0/23`, gateway `192.168.128.1`, pool invité `10.0.0.x` ;
- **pas de menu local `192.168.1.1`** — gestion uniquement via MyProximus (web/app) ;
- les réservations DHCP existent *peut-être* dans MyProximus → Advanced, mais le chemin est
  mal documenté et incertain. → On ne dépend pas de MyProximus.

Pools Proximus (source : forum officiel) :

| Pool | Plage | Usage |
|------|-------|-------|
| Proximus DHCP | `192.168.128.2 → .127` | décodeurs TV (à ne pas toucher) |
| **IP fixes locales** | `192.168.128.128 → .254` | **← notre plage cible** |
| Privé DHCP | `192.168.129.0 → .254` | appareils en DHCP (c'est là qu'ils sont aujourd'hui) |
| Invité | `10.0.0.2 → .254` | réseau invité |

## 2. Paramètres communs

- **Subnet** : `192.168.128.0/23`
- **Netmask** : `255.255.254.0`
- **Gateway** : `192.168.128.1`
- **DNS** : `192.168.128.1` (primaire) + `8.8.8.8` (secondaire)

## 3. Table d'attribution (MAC → IP cible)

| # | Appareil | MAC | IP actuelle | **IP cible** | Méthode |
|---|----------|-----|-------------|--------------|---------|
| 1 | M5 (MacBook JC, en7 USB LAN) | `34:29:8f:77:03:c7` | `.94` | **`192.168.128.130`** | `networksetup` |
| 2 | M1 (Mac mini) | `9c:69:d3:6c:23:4d` | `.96` | **`192.168.128.131`** | `networksetup` (SSH) |
| 3 | RPi Home (HAOS) | `88:a2:9e:dd:22:51` | `.57` | **`192.168.128.132`** | UI HA → Network |
| 4 | RPi Lupo (HAOS van) | `2c:cf:67:7c:6f:b3` | `.16` | **`192.168.128.133`** | UI HA → Network |
| 5 | TP-Link RE450 (répéteur) | `98:da:c4:71:b6:78` | `.5` | **`192.168.128.140`** | UI admin |
| 6 | TP-Link TL-SG605E (switch) | `58:d8:12:6e:f9:8a` | `.77` | **`192.168.128.141`** | UI admin |
| 7 | TP-Link TL-WPA8631P (CPL) | `58:d8:12:11:6f:18` | `.74` | **`192.168.128.142`** | UI admin |
| 8 | EPSON ET-8550 (imprimante) | `d4:80:8b:a6:f1:c4` | `.200` | **`192.168.128.143`** | UI web |

> Apple TV, Ring, iPhone/iPad : **laissés en DHCP** (pas critique, ils peuvent dériver).

## 4. Procédures par appareil

### 4.1 M5 (MacBook JC) — exécutable par Dobby

Interface à fixer : **`en7`** = service « **USB 10/100/1000 LAN** » (Sitecom CN-390).
Route par défaut déjà via en7.

```bash
[M5] sudo networksetup -setmanual "USB 10/100/1000 LAN" 192.168.128.130 255.255.254.0 192.168.128.1
[M5] sudo networksetup -setdnsservers "USB 10/100/1000 LAN" 192.168.128.1 8.8.8.8
```

**Rollback** (si perte de réseau) :
```bash
[M5] sudo networksetup -setdhcp "USB 10/100/1000 LAN"
[M5] sudo networksetup -setdnsservers "USB 10/100/1000 LAN" empty
```

**Doublon d'interface à traiter** : le M5 a aussi le Wi-Fi `en0` actif sur `.86` (même réseau).
Recommandation : couper le Wi-Fi tant qu'il est câblé (évite le routage asymétrique) :
```bash
[M5] networksetup -setairportpower en0 off
```

### 4.2 M1 (Mac mini) — exécutable par Dobby via SSH

Identifier le service réseau puis fixer (par ex. `en8` = dongle UGREEN) :
```bash
[M5] ssh m1@192.168.129.96 "networksetup -listallhardwareports"
[M5] ssh m1@192.168.129.96 "sudo networksetup -setmanual '<SERVICE>' 192.168.128.131 255.255.254.0 192.168.128.1 && sudo networksetup -setdnsservers '<SERVICE>' 192.168.128.1 8.8.8.8"
```
**Rollback** : `sudo networksetup -setdhcp '<SERVICE>'`.

### 4.3 RPi Home & Lupo (HAOS) — à faire via UI HA (2 clics)

`http://<rpi>:8123` → **Settings → System → Network** → « Configure network interfaces » →
**IPv4 : Static** → IP cible / `255.255.254.0` / gateway `192.168.128.1` / DNS `192.168.128.1`.

> Préférer l'UI HA (le réseau HAOS est géré par NetworkManager ; un `nmcli` mal fait coupe l'accès).

### 4.4 TP-Link (RE450, switch, CPL) — à faire via UI admin (credentials requis)

Ouvrir `http://192.168.129.5` / `http://192.168.129.77` / `http://192.168.129.74` →
**Network / LAN** → IP statique + `255.255.254.0` + gateway `192.168.128.1`.

### 4.5 EPSON ET-8550 — à faire via UI web (credentials requis)

`http://192.168.129.200` → **Network Settings → TCP/IP → Manual** → IP cible / masque / gateway.

> ⚠️ **Après changement d'IP, réaligner la file CUPS du Mac** (sinon l'impression pointe sur l'ancienne IP morte) :
> `[M5] lpadmin -p EPSON_ET_8550_Series_3 -v "ipp://<nouvelle-ip>/ipp/print"`
> *Constaté le 04/12 : file restée sur `.200` alors que l'EPSON était déjà à `.143`.*

## 5. Ordre d'exécution (pour ne jamais perdre le contrôle)

1. **Appareils secondaires** : EPSON → CPL → switch → RE450 (via UI).
2. **RPi Home**, puis **RPi Lupo** (via UI HA).
3. **M1** (via SSH, rollback prêt).
4. **M5 en dernier** (machine de contrôle — une fois le reste fixé, on fixe le M5 et on teste).

Après chaque appareil : `ping 192.168.128.1` + `ping 8.8.8.8` pour valider.

## 6. Post-exécution (Dobby)

- Mettre à jour `ip_canonique` dans `_local/network-hosts.json` (champ « IP cible » ci-dessus).
- Mettre à jour la section réseau de `hardware-state.md`.
- Re-vérifier `bin/pka-net` → la section « STABILITÉ » doit afficher zéro dérive.
- Corriger les intégrations qui pointaient vers les anciennes IP (MQTT broker, HA, `pka-vision` M1).
- **Réaligner les files CUPS** des imprimantes sur leurs nouvelles IP (`lpadmin -p <file> -v ipp://<ip>/ipp/print`) — maillon souvent oublié.
