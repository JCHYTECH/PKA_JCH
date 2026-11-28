# Rapport WiFi — box Proximus (apres-2m-stabilise)

- **Tag** : `apres-2m-stabilise`
- **Relevé** : 2026-11-28 10:28:16 CET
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
Transmit Rate: 144
MCS Index: 7
```

## 2. Latence (ping bindé `en0`, 20 paquets)

### LAN — box (`192.168.128.1`)

```
20 packets transmitted, 16 packets received, 20.0% packet loss
round-trip min/avg/max/stddev = 3.512/19.649/203.334/48.391 ms
```

### WAN — `1.1.1.1`

```
20 packets transmitted, 17 packets received, 15.0% packet loss
round-trip min/avg/max/stddev = 10.876/83.587/328.825/112.103 ms
```

## 3. Débit TCP (Cloudflare, bindé `en0`)

- **Download** : 8.90 Mbit/s (50000000 octets en 44.924655 s, HTTP 200)
- **Upload** : 3.24 Mbit/s (10000000 octets en 24.673587 s, HTTP 200)

---
*Rapport généré par `scripts/wifi_perf_test.sh apres-2m-stabilise`.*
