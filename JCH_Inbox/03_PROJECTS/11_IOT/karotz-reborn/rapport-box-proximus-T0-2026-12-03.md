# Rapport — Ligne Proximus : T0 (baseline) après remise en état du réseau

- **Relevé** : 2026-12-03
- **Émetteur** : Dobby 🦉 (via JC)
- **Poste de mesure** : Mac M5 (`192.168.128.130`, Ethernet `en7`)
- **Contexte** : remise en état du LAN — RPi Lupo rebranché (`.27`), WiFi M5 + M1 coupé (accès unique), EPSON sur le réseau (`.143`).

## Méthode

1. Ping ICMP (20–30 paquets) vers `192.168.128.1` (box) et `8.8.8.8` (internet).
2. Débit TCP (Cloudflare `speed.cloudflare.com`) : download 50 Mo · upload 10 Mo.

## Résultats — T0 (03/12)

| Mesure | Valeur |
|--------|--------|
| LAN (box) — perte | **0,0 %** |
| LAN (box) — latence | min 2,5 ms · **moy 3,1 ms** · max 5,4 ms |
| WAN (8.8.8.8) — perte | **0,0 %** |
| WAN (8.8.8.8) — latence | min 16,1 ms · **moy 16,9 ms** · max 18,4 ms |
| Download (Cloudflare) | **26,25 Mbit/s** |
| Upload (Cloudflare) | **4,22 Mbit/s** |

## Comparaison au relevé dégradé du 14/11

| Mesure | 14/11 (dégradé) | **03/12 (T0)** |
|--------|-----------------|----------------|
| Latence WAN | ~1 809 ms | **16,9 ms** |
| Perte WAN | 10,5 % | **0,0 %** |
| Download | 6,15 Mbit/s | **26,25 Mbit/s** |
| Upload | 1,79 Mbit/s | **4,22 Mbit/s** |

## Constat

La dégradation continue du 14/11 (latence ~2 s, 10 % de perte, 6 Mbit/s) a **disparu** : la ligne est aujourd'hui saine et stable. Le débit download (26 Mbit/s) reste dans le « plafond amont » déjà observé (~22–26 Mbit/s, plafonné par la liaison montante / CPL), pas par le LAN. Ce relevé sert de **T0** pour tout futur diagnostic de ligne.

*Relevé : ping + Cloudflare speed test, poste M5 en Ethernet.*
