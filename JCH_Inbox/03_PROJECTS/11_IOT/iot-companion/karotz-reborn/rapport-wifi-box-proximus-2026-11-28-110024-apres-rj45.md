# Rapport WiFi — box Proximus (apres-rj45)

- **Tag** : `apres-rj45`
- **Relevé** : 2026-11-28 11:00:24 CET
- **Poste de mesure** : Mac M5, interface WiFi `en0` (IP `192.168.129.73`), trafic forcé via `en0`
- **Box** : passerelle `192.168.128.1`, BSSID `<redacted>`

## 1. Liaison radio (link)

- **Signal / Bruit / SNR** : -56 dBm / -94 dBm / **38 dB**

```
<redacted>:
PHY Mode: 802.11ac
Channel: 36 (5GHz, 80MHz)
Country Code: BE
Network Type: Infrastructure
Security: WPA/WPA2 Personal
Signal / Noise: -56 dBm / -94 dBm
Transmit Rate: 585
MCS Index: 6
```

## 2. Latence (ping bindé `en0`, 20 paquets)

### LAN — box (`192.168.128.1`)

```
20 packets transmitted, 19 packets received, 5.0% packet loss
round-trip min/avg/max/stddev = 5.051/87.729/336.753/78.623 ms
```

### WAN — `1.1.1.1`

```
20 packets transmitted, 20 packets received, 0.0% packet loss
round-trip min/avg/max/stddev = 13.520/33.094/171.168/45.897 ms
```

## 3. Débit TCP (Cloudflare, bindé `en0`)

- **Download** : 3.28 Mbit/s (50000000 octets en 90.002365 s, HTTP 000)
- **Upload** : 0.99 Mbit/s (10000000 octets en 80.922488 s, HTTP 200)

---
*Rapport généré par `scripts/wifi_perf_test.sh apres-rj45`.*
