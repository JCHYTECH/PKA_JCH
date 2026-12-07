# Rapport WiFi — box Proximus (ap-mode-cpl)

- **Tag** : `ap-mode-cpl`
- **Relevé** : 2026-11-28 12:30:12 CET
- **Poste de mesure** : Mac M5, interface WiFi `en0` (IP `192.168.129.97`), trafic forcé via `en0`
- **Box** : passerelle `192.168.128.1`, BSSID `<redacted>`

## 1. Liaison radio (link)

- **Signal / Bruit / SNR** : -54 dBm / -93 dBm / **39 dB**

```
<redacted>:
PHY Mode: 802.11ac
Channel: 48 (5GHz, 80MHz)
Country Code: BE
Network Type: Infrastructure
Security: None
Signal / Noise: -54 dBm / -93 dBm
Transmit Rate: 173
MCS Index: 8
```

## 2. Latence (ping bindé `en0`, 20 paquets)

### LAN — box (`192.168.128.1`)

```
20 packets transmitted, 20 packets received, 0.0% packet loss
round-trip min/avg/max/stddev = 4.250/6.429/26.318/4.740 ms
```

### WAN — `1.1.1.1`

```
20 packets transmitted, 20 packets received, 0.0% packet loss
round-trip min/avg/max/stddev = 14.709/65.147/142.780/48.069 ms
```

## 3. Débit TCP (Cloudflare, bindé `en0`)

- **Download** : 16.73 Mbit/s (50000000 octets en 23.902809 s, HTTP 200)
- **Upload** : 3.14 Mbit/s (10000000 octets en 25.461694 s, HTTP 200)

---
*Rapport généré par `scripts/wifi_perf_test.sh ap-mode-cpl`.*
