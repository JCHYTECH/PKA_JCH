# Comparaison WiFi — box Proximus (avant / après déplacement)

- **Date** : 2026-11-27
- **Poste de mesure** : Mac M5, interface WiFi `en0`, trafic forcé via la radio (jamais l'Ethernet `en8`)
- **Box** : passerelle `192.168.128.1` (Sagemcom), réseau `/23`, domaine `home`
- **Méthode** : `scripts/wifi_perf_test.sh` — link radio + ping LAN/WAN bindé `en0` + débit TCP Cloudflare bindé `en0`
- **Référence ligne (hors WiFi)** : débit mesuré via Ethernet `en8` le même jour

## Avant / Après — synthèse

| Métrique | Avant (09:37) | Après (09:55) |
|----------|---------------|---------------|
| Signal (RSSI) | −82 dBm | **−55 dBm** |
| SNR | 10 dB | **38 dB** |
| MCS Index | 2 | **7** |
| PHY / largeur | 802.11ax / 160 MHz | 802.11ac / 80 MHz |
| Sécurité | WPA2/WPA3 | WPA/WPA2 |
| Latence LAN (box) | 3,5 ms · 0 % perte | 4,1 ms · 0 % perte |
| Latence WAN (1.1.1.1) | 13,3 ms · 0 % perte | 11,4 ms · 0 % perte |
| Download (WiFi) | 26,1 Mbit/s | 20,2 Mbit/s |
| Upload (WiFi) | 2,0 Mbit/s | 4,3 Mbit/s |

## Ce que ça montre

1. **Couverture radio : nette amélioration.** Le signal passe de −82 à −55 dBm (SNR 10 → 38 dB, MCS 2 → 7). Avant, la liaison était au bord de la rupture (flottement 2,4 ↔ 5 GHz, −70 à −83 dBm selon l'instant). Après, elle est stable et confortable. Le déplacement est un succès pour la **portée et la stabilité** (fini les coupures en bout de portée).

2. **Débit : inchangé, mais pas à cause du WiFi.** La ligne Proximus plafonne à **~26 Mbit/s en download** (mesuré en Ethernet, sans passer par le WiFi). Le WiFi suit ce plafond : 26,1 Mbit/s avant, 20,2 Mbit/s après. Autrement dit, **le goulot d'étranglement est la ligne, pas la radio**. Le signal faible d'avant suffisait déjà à saturer les 26 Mbit/s de la ligne.

3. **Upload faible et variable** : ~2 à 4 Mbit/s selon les relevés (référence Ethernet 0,9 Mbit/s). Cohérent avec une ligne/plan à faible upload, et l'endpoint de test upload est plus bruité que le download.

## Points d'attention

- **La box a changé de config WiFi au redémarrage** (déplacement = coupure secteur probable) : 802.11ax → 802.11ac, WPA3 → WPA2, 160 MHz → 80 MHz. À vérifier dans l'admin de la box (le mode ax/WPA3/160 MHz s'est désactivé).
- **Canal 36 congestionné** : un voisin émet sur le canal 36 (80 MHz) à −52 dBm. La box s'est placée dessus au redémarrage. Pas critique (0 % perte constatée après stabilisation), mais un canal plus libre (100/112/52) serait plus sain.
- **Perte LAN transitoire** : 30–35 % de perte dans les minutes suivant le déplacement (box en cours de stabilisation), revenue à 0 % après ~5 min.

## Conclusion

Le déplacement a **corrigé la couverture WiFi** (signal ×4 en linéaire, SNR ×3,8). Il n'a pas augmenté le débit parce que celui-ci est **plafonné par la ligne Proximus (~26 Mbit/s down)** — si l'abonnement est censé fournir plus (100–400 Mbit/s), c'est la ligne qu'il faut faire diagnostiquer par Proximus, pas le WiFi.

---

*Sources :*
- `rapport-wifi-box-proximus-2026-11-27-093742-avant.md`
- `rapport-wifi-box-proximus-2026-11-27-095545-apres-final.md`
- Référence Ethernet : download 26,21 Mbit/s / upload 0,89 Mbit/s (2026-11-27, via `en8`)
