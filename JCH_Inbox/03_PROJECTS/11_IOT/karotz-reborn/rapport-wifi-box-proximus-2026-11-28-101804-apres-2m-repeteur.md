# Rapport WiFi — box Proximus (apres-2m-repeteur)

- **Tag** : `apres-2m-repeteur`
- **Relevé** : 2026-11-28 10:18:04 CET
- **Poste de mesure** : Mac M5, interface WiFi `en0` (IP `192.168.129.73`), trafic forcé via `en0`
- **Box** : passerelle `192.168.128.1`, BSSID `<redacted>`

## 1. Liaison radio (link)

- **Signal / Bruit / SNR** : -57 dBm / -94 dBm / **37 dB**

```
<redacted>:
PHY Mode: 802.11ac
Channel: 36 (5GHz, 80MHz)
Country Code: BE
Network Type: Infrastructure
Security: WPA/WPA2 Personal
Signal / Noise: -57 dBm / -94 dBm
Transmit Rate: 117
MCS Index: 8
```

## 2. Latence (ping bindé `en0`, 20 paquets)

### LAN — box (`192.168.128.1`)

```
20 packets transmitted, 15 packets received, 25.0% packet loss
round-trip min/avg/max/stddev = 3.333/33.231/224.040/56.302 ms
```

### WAN — `1.1.1.1`

```
20 packets transmitted, 20 packets received, 0.0% packet loss
round-trip min/avg/max/stddev = 10.503/81.356/352.685/104.491 ms
```

## 3. Débit TCP (Cloudflare, bindé `en0`)

- **Download** : 10.99 Mbit/s (50000000 octets en 36.381172 s, HTTP 200)
- **Upload** : 2.14 Mbit/s (10000000 octets en 37.339212 s, HTTP 200)

---
*Rapport généré par `scripts/wifi_perf_test.sh apres-2m-repeteur`.*
