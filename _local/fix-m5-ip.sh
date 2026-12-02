#!/usr/bin/env bash
# fix-m5-ip.sh — Fixe l'IP statique du M5 (interface câblée en7) avec test + rollback auto.
# Dobby 🦉 — 2026-12-02
#
# À exécuter PAR JC, dans un terminal du M5, avec sudo :
#     sudo bash /Users/jchavauxm5/PKA_JCH/_local/fix-m5-ip.sh
#
# Ne rien changer à la main : le script teste la connectivité après le changement
# et revient automatiquement en DHCP si le gateway/internet ne répondent pas.
set -u

SERVICE="USB 10/100/1000 LAN"   # service réseau correspondant à en7 (Sitecom CN-390)
NEW_IP="192.168.128.130"
MASK="255.255.254.0"
GW="192.168.128.1"

echo "[fix-m5] Passage de \"$SERVICE\" en IP statique $NEW_IP …"
networksetup -setmanual "$SERVICE" "$NEW_IP" "$MASK" "$GW"
networksetup -setdnsservers "$SERVICE" "$GW" 8.8.8.8

echo "[fix-m5] Test gateway + internet…"
sleep 2
if ping -c2 -W 2000 "$GW" >/dev/null 2>&1 && ping -c2 -W 2000 8.8.8.8 >/dev/null 2>&1; then
  echo "[fix-m5] ✓ OK — M5 sur $NEW_IP, gateway $GW, internet OK."
else
  echo "[fix-m5] ✗ Échec — rollback vers DHCP…"
  networksetup -setdhcp "$SERVICE"
  networksetup -setdnsservers "$SERVICE" empty
  echo "[fix-m5] Restauré en DHCP."
fi
