# Comparaison WiFi — box Proximus (final, 4 relevés)

- **Date** : 2026-11-28
- **Poste de mesure** : Mac M5, interface WiFi `en0`, trafic forcé via `en0`
- **Topologie** : box Proximus au garage (RDC) · CPL base au garage · CPL mural au bureau (étage) · multiswitch → RPi/M1/M5/RE450 · RE450 en **Access Point**
- **Méthode** : `scripts/wifi_perf_test.sh` — link radio + ping LAN/WAN bindé `en0` + débit TCP Cloudflare bindé `en0`

## Contexte

La box a été déplacée de 2 m **dans le garage** le 2026-11-28. Le bureau (étage) n'est pas en portée directe de la box ; il passait par le répéteur TP-Link RE450 en **mode répéteur** (backhaul radio garage→étage). Après diagnostic, le RE450 a été basculé en **mode Access Point** avec backhaul **filaire CPL** (courant porteur).

## Relevés

| Métrique | 11-27 09:55 `apres-final` | 11-28 10:18 `repeteur` | 11-28 10:28 `stabilise` | 11-28 12:30 `ap-mode-cpl` |
|----------|---------------------------|-------------------------|--------------------------|----------------------------|
| Signal (RSSI) | −55 dBm | −57 dBm | −56 dBm | −54 dBm |
| SNR | 38 dB | 37 dB | 38 dB | 39 dB |
| Perte LAN (box) | 0 % | 25 % | 20 % | **0 %** |
| Perte WAN (1.1.1.1) | 0 % | 0 % | 15 % | **0 %** |
| Latence LAN (avg/max) | 4,1 / 8 ms | 33 / 224 ms | 19,6 / 203 ms | 6,4 / 26 ms |
| Latence WAN (avg/max) | 11,4 / 15 ms | 81 / 353 ms | 84 / 329 ms | 65 / 143 ms |
| Download | 20,2 Mbit/s | 11,0 Mbit/s | 8,9 Mbit/s | 16,7 Mbit/s |
| Upload | 4,3 Mbit/s | 2,1 Mbit/s | 3,2 Mbit/s | 3,1 Mbit/s |

## Conclusion

1. **La radio M5 ↔ RE450 est intacte** sur les quatre relevés (−54 à −57 dBm, SNR 37-39 dB).
2. **Le backhaul radio garage→étage était le maillon faible** : le déplacement de 2 m de la box l'a dégradé de façon durable (20-25 % de perte, débit ÷2), le répéteur restant sensible à toute coupure secteur.
3. **Le passage en Access Point + backhaul CPL a réglé la stabilité** : 0 % de perte, latence LAN retombée à 6,4 ms, débit stable à ~16,7 Mbit/s.
4. **Le CPL est désormais le goulot** (~16,7 Mbit/s vs ~26 Mbit/s de ligne) : les prises du garage et du bureau sont sur **deux circuits électriques différents**, ce qui atténue le signal porteur.

## État final

- RE450 en mode Access Point, les **deux bandes** (2,4 + 5 GHz) en `Proximus-Home-D858_EXT` + WPA2/AES.
- M5 connecté à `_EXT` (sécurisé).
- Connexion stable à ~16,7 Mbit/s, sans perte — suffisant pour navigation, streaming HD, visio, domotique (seul le 4K reste limite).

## Pistes d'amélioration (optionnel)

- Brancher les CPL **directement au mur** (pas de multiprise) et sur la **même phase** si possible.
- Ou changer de backhaul : **MoCA** (coaxial), **câble Ethernet direct**, ou **mesh WiFi 6** avec backhaul dédié.

---

*Sources :*
- `rapport-wifi-box-proximus-2026-11-27-095545-apres-final.md`
- `rapport-wifi-box-proximus-2026-11-28-101804-apres-2m-repeteur.md`
- `rapport-wifi-box-proximus-2026-11-28-102816-apres-2m-stabilise.md`
- `rapport-wifi-box-proximus-2026-11-28-123012-ap-mode-cpl.md`
