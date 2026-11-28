# Rapport WiFi — box Proximus (apres-final)

- **Tag** : `apres-final`
- **Relevé** : 2026-11-27 09:55:45 CET
- **Poste de mesure** : Mac M5, interface WiFi `en0` (IP `192.168.129.73`), trafic forcé via `en0`
- **Box** : passerelle `192.168.128.1`, BSSID `<redacted>`

## 1. Liaison radio (link)

- **Signal / Bruit / SNR** : -55 dBm / -93 dBm / **38 dB**

```
<redacted>:
PHY Mode: 802.11ac
Channel: 36 (5GHz, 80MHz)
Country Code: BE
Network Type: Infrastructure
Security: WPA/WPA2 Personal
Signal / Noise: -55 dBm / -93 dBm
Transmit Rate: 104
MCS Index: 7
```

## 2. Latence (ping bindé `en0`, 20 paquets)

### LAN — box (`192.168.128.1`)

```
20 packets transmitted, 20 packets received, 0.0% packet loss
round-trip min/avg/max/stddev = 3.372/4.120/6.083/0.720 ms
```

### WAN — `1.1.1.1`

```
20 packets transmitted, 20 packets received, 0.0% packet loss
round-trip min/avg/max/stddev = 10.708/11.362/14.657/0.823 ms
```

## 3. Débit TCP (Cloudflare, bindé `en0`)

- **Download** : 20.16 Mbit/s (50000000 octets en 19.838451 s, HTTP 200)
- **Upload** : 4.28 Mbit/s (10000000 octets en 18.701367 s, HTTP 200)

---
*Rapport généré par `scripts/wifi_perf_test.sh apres-final`.*
