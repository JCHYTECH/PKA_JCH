# Rapport WiFi — box Proximus (avant)

- **Tag** : `avant`
- **Relevé** : 2026-11-27 09:37:42 CET
- **Poste de mesure** : Mac M5, interface WiFi `en0` (IP `192.168.129.14`), trafic forcé via `en0`
- **Box** : passerelle `192.168.128.1`, BSSID `<redacted>`

## 1. Liaison radio (link)

- **Signal / Bruit / SNR** : -82 dBm / -92 dBm / **10 dB**

```
<redacted>:
PHY Mode: 802.11ax
Channel: 36 (5GHz, 160MHz)
Country Code: BE
Network Type: Infrastructure
Security: WPA2/WPA3 Personal
Signal / Noise: -82 dBm / -92 dBm
Transmit Rate: 272
MCS Index: 2
```

## 2. Latence (ping bindé `en0`, 20 paquets)

### LAN — box (`192.168.128.1`)

```
20 packets transmitted, 20 packets received, 0.0% packet loss
round-trip min/avg/max/stddev = 2.973/3.477/8.335/1.142 ms
```

### WAN — `1.1.1.1`

```
20 packets transmitted, 20 packets received, 0.0% packet loss
round-trip min/avg/max/stddev = 12.796/13.329/15.547/0.638 ms
```

## 3. Débit TCP (Cloudflare, bindé `en0`)

- **Download** : 26.07 Mbit/s (50000000 octets en 15.344908 s, HTTP 200)
- **Upload** : 1.96 Mbit/s (10000000 octets en 40.759344 s, HTTP 200)

---
*Rapport généré par `scripts/wifi_perf_test.sh avant`.*
