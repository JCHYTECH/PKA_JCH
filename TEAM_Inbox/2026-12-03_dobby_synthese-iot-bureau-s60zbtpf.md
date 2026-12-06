# Synthèse — IOT Bureau : prise SONOFF S60ZBTPF + automatisation enceintes

> Dobby 🦉 — 2026-12-03 — session d'installation

## Objectif
Allumer automatiquement les enceintes du bureau (Devialet Phantom) quand le M5 lit du son
(Chrome/Music au premier plan), basculer la sortie audio dessus, puis couper après 90 s d'inactivité.

## Décision clé
La prise IKEA GRILLPLATS (Matter/Thread) est **abandonnée** — appairage impossible/instable.
Remplacée par une prise **Zigbee SONOFF S60ZBTPF** (16 A, mesure de puissance).

## Réalisé
1. Appairage S60ZBTPF sur RPi Home (Z2M canal 11, dongle `/dev/ttyUSB0`).
2. Renommage `enceintes_bureau` (Z2M + 14 entity_id HA renommés via registre + reboot HA).
3. Firmware OTA → **2.1.3**.
4. Automatisation `automation.enceintes_bureau_lecture_m5` corrigée + étendue :
   - lecture Chrome/Music 5 s → allume `switch.enceintes_bureau` → 20 s → `mqtt.publish` "PHANTOM-FC0C"
   - silence 90 s → `mqtt.publish` "MacBook Pro Speakers" → 3 s → éteint la prise
5. Brique audio M5 : listener launchd `com.pka.m5-audio-switch` (`bin/m5-audio-switch.py`)
   - écoute `dobby/m5/audio_output`, force `blueutil --connect`, bascule `SwitchAudioSource`.

## Faits techniques à retenir
- Accès : RPi Home `root@192.168.128.132:22222`, MQTT `192.168.128.132:1883` (user `addons`).
- **Le Phantom (`PHANTOM-FC0C`, BT `20-fa-bb-04-fc-0c`) ne s'auto-reconnecte PAS** → `blueutil --connect` obligatoire.
- Boot Phantom : ~13 W consommés ; sortie CoreAudio = `PHANTOM-FC0C` ; retour = `MacBook Pro Speakers`.
- HAOS RPi minimal : pas de `ssh-keygen` ni client `ssh` → pont HA→M5 = **MQTT** (pas SSH).

## Reste à faire / problèmes à éviter
- **Tuning délai** : boot Phantom ~45-60 s. Actuellement delay 20 s + retry listener 45 s. À ajuster sur le réel.
- **Fallback audio** : si le Phantom se déconnecte, macOS retombe sur la Xiaomi Soundbar (connectée en permanence).
- Test réel : JC lance YouTube/Chrome → vérifier allumage + bascule automatique de bout en bout.
- `blueutil --connect` peut accrocher → timeouts ajoutés (10 s info / 20 s connect) dans le listener.

## Fichiers
- Automation HA : `/mnt/data/supervisor/homeassistant/packages/enceintes_bureau.yaml`
- Listener : `bin/m5-audio-switch.py` + launchd `~/Library/LaunchAgents/com.pka.m5-audio-switch.plist`
- Config MQTT : `~/.config/pka-jch/mqtt-addons.json` (0600)
- Rapport GRILLPLATS (obsolète) : `JCH_Inbox/00_INBOX/2026-11-30_grillplats-enceintes-rapport-appairage.md`
