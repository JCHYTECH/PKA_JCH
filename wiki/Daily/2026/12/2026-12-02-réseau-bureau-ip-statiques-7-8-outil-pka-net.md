---
date: 2026-12-02
tags: [daily, PKA, session]
type: daily
status: active
---

# 2026-12-02 — Réseau bureau — IP statiques (7/8) + outil pka-net

## Session — 23:58 — Réseau bureau — IP statiques (7/8) + outil pka-net

### Contexte
- Modèle : deepseek
- Projet : 11_IOT

### Résumé
Diagnostic complet du LAN du bureau (un seul /23 192.168.128.0/23, Internet Box Proximus) révélant une dérive d'IP DHCP après coupures de courant. Création de l'outil bin/pka-net (diagnostic + détection de dérive) et de la source de vérité _local/network-hosts.json. Plan d'IP statiques rédigé puis exécuté : 7 appareils passés dans le pool hors-DHCP 192.168.128.128-254 (M5 .130, M1 .131, RPi Home .132, RE450 .140, switch .141, CPL .142 ; EPSON = USB hors réseau). Réception de 2 prises Sonoff S60ZBTPF consignée.

### Actions
- Créé bin/pka-net (diagnostic réseau : WiFi, ARP, détection TP-Link, dérive) + indexé dans outils-index.md
- Créé _local/network-hosts.json (source de vérité IP/MAC)
- Rédigé docs/system/plan-reseau-ip-statiques.md
- IP statiques appliquées : M5 .130, M1 .131, RPi Home .132 (SSH nmcli), RE450 .140, switch .141, CPL .142
- EPSON identifiée hors réseau (USB)
- Mot de passe TP-Link consigné (credentials-central.md)
- hardware-state.md + thread-iot.md mis à jour (IP + prises S60ZBTPF reçues)

### Décisions
- IP statiques locales (pool Proximus 128.128-254) plutôt que réservations DHCP MyProximus (incertain)
- RPi Home configuré via SSH nmcli (l'UI HA rejette /23) avec rollback auto
- EPSON = USB, pas d'IP à fixer
- RPi Lupo reporté (.133) — hors ligne

### Prochaines étapes
- RPi Lupo : rebrancher + passer en .133 (SSH nmcli)
- Appairer les 2 prises S60ZBTPF (bureau → RPi Home canal 11 ; van → RPi Lupo canal 15)
- Vérifier l'app HA companion du M5 pointe vers .132
- GRILLPLATS : pivot Matter/Apple Home (appairage)
