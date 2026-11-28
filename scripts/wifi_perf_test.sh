#!/usr/bin/env bash
# wifi_perf_test.sh — Mesure de performance WiFi de la box Proximus (avant/après déplacement).
# Dobby 🦉 — 2026-11-27
#
# Usage :
#   scripts/wifi_perf_test.sh avant
#   scripts/wifi_perf_test.sh apres
#
# Mesure via l'interface WiFi (en0) UNIQUEMENT, en forçant le binding source :
#   1. Link radio  : SSID, PHY, bande/canal, RSSI, bruit, SNR, débit Tx, MCS, sécurité
#   2. Latence     : ping box (LAN) + 1.1.1.1 (WAN), bindé en0
#   3. Débit TCP   : download + upload via endpoint Cloudflare, bindé en0
#
# Sortie : rapport Markdown horodaté dans 11_IOT/karotz-reborn/.
set -euo pipefail

TAG="${1:-avant}"
PKA_ROOT="/Users/jchavauxm5/PKA_JCH"
OUTDIR="$PKA_ROOT/JCH_Inbox/03_PROJECTS/11_IOT/karotz-reborn"
WIFI_IF="en0"
BOX="192.168.128.1"
WAN="1.1.1.1"
PINGS=20
DL_BYTES=50000000    # 50 Mo
UP_BYTES=10000000    # 10 Mo

TS="$(date '+%Y-%m-%d %H:%M:%S %Z')"
STAMP="$(date '+%Y-%m-%d-%H%M%S')"
OUT="$OUTDIR/rapport-wifi-box-proximus-${STAMP}-${TAG}.md"
mkdir -p "$OUTDIR"

# ---------------------------------------------------------------- 1. Link radio
LINK_BLOCK="$(system_profiler SPAirPortDataType 2>/dev/null \
  | awk '/Current Network Information:/{inblock=1; next} inblock{ if(/Other Local Wi-Fi Networks:/) exit; print }' \
  | sed 's/^[[:space:]]*//' | grep -v '^$' || true)"

BSSID="$(ipconfig getsummary "$WIFI_IF" 2>/dev/null | sed -n 's/^[[:space:]]*BSSID[[:space:]]*:[[:space:]]*//p' | head -1)"
WIFI_IP="$(ipconfig getifaddr "$WIFI_IF" 2>/dev/null || echo 'n/a')"

SIG="$(printf '%s\n' "$LINK_BLOCK" | sed -n 's/.*Signal \/ Noise:[[:space:]]*\(-[0-9]*\) dBm.*\/ \([^ ]*\) dBm.*/\1/p' | head -1)"
NOISE="$(printf '%s\n' "$LINK_BLOCK" | sed -n 's/.*\/ \([^ ]*\) dBm.*/\1/p' | head -1)"
# Signal/Noise au format "-70 dBm / -80 dBm" -> extraire les deux entiers
PAIR="$(printf '%s\n' "$LINK_BLOCK" | sed -n 's/.*Signal \/ Noise:[[:space:]]*\(-[0-9]*\) dBm \/ \([^ ]*\) dBm.*/\1 \2/p' | head -1)"
SIG="${PAIR%% *}"
NOISE="${PAIR##* }"
SNR=""
if [[ -n "${SIG:-}" && -n "${NOISE:-}" && "$SIG" =~ ^-?[0-9]+$ && "$NOISE" =~ ^-?[0-9]+$ ]]; then
  SNR="$(( SIG - NOISE ))"
fi

# ---------------------------------------------------------------- 2. Latence
ping_run() {
  local target="$1"
  ping -b "$WIFI_IF" -c "$PINGS" -i 0.2 "$target" 2>&1 || true
}
LAN_PING="$(ping_run "$BOX")"
WAN_PING="$(ping_run "$WAN")"
lan_loss="$(printf '%s\n' "$LAN_PING" | grep -E 'packets transmitted' | tail -1)"
lan_rtt="$(printf '%s\n' "$LAN_PING" | grep -E 'round-trip' | tail -1)"
wan_loss="$(printf '%s\n' "$WAN_PING" | grep -E 'packets transmitted' | tail -1)"
wan_rtt="$(printf '%s\n' "$WAN_PING" | grep -E 'round-trip' | tail -1)"

# ---------------------------------------------------------------- 3. Débit TCP
dl_raw="$(curl --interface "$WIFI_IF" --max-time 90 -s -o /dev/null -w '%{speed_download}|%{time_total}|%{http_code}' "https://speed.cloudflare.com/__down?bytes=${DL_BYTES}" 2>/dev/null || echo '0|0|000')"
up_file="$(mktemp /tmp/wifi-up.XXXXXX)"
head -c "$UP_BYTES" /dev/urandom > "$up_file"
up_raw="$(curl --interface "$WIFI_IF" --max-time 90 -s -o /dev/null -w '%{speed_upload}|%{time_total}|%{http_code}' -X POST --data-binary @"$up_file" "https://speed.cloudflare.com/__up" 2>/dev/null || echo '0|0|000')"
rm -f "$up_file"

dl_bps="${dl_raw%%|*}"; dl_rest="${dl_raw#*|}"; dl_time="${dl_rest%%|*}"; dl_http="${dl_rest##*|}"
up_bps="${up_raw%%|*}"; up_rest="${up_raw#*|}"; up_time="${up_rest%%|*}"; up_http="${up_rest##*|}"
dl_mbps="$(python3 -c "print(f'{$dl_bps*8/1e6:.2f}')")"
up_mbps="$(python3 -c "print(f'{$up_bps*8/1e6:.2f}')")"

# ---------------------------------------------------------------- Rapport
{
  echo "# Rapport WiFi — box Proximus (${TAG})"
  echo
  echo "- **Tag** : \`${TAG}\`"
  echo "- **Relevé** : ${TS}"
  echo "- **Poste de mesure** : Mac M5, interface WiFi \`en0\` (IP \`${WIFI_IP}\`), trafic forcé via \`en0\`"
  echo "- **Box** : passerelle \`${BOX}\`, BSSID \`${BSSID}\`"
  echo
  echo "## 1. Liaison radio (link)"
  echo
  if [[ -n "${SNR:-}" ]]; then
    echo "- **Signal / Bruit / SNR** : ${SIG} dBm / ${NOISE} dBm / **${SNR} dB**"
  fi
  echo
  echo '```'
  printf '%s\n' "$LINK_BLOCK"
  echo '```'
  echo
  echo "## 2. Latence (ping bindé \`en0\`, ${PINGS} paquets)"
  echo
  echo "### LAN — box (\`${BOX}\`)"
  echo
  echo '```'
  printf '%s\n' "$lan_loss" "$lan_rtt"
  echo '```'
  echo
  echo "### WAN — \`${WAN}\`"
  echo
  echo '```'
  printf '%s\n' "$wan_loss" "$wan_rtt"
  echo '```'
  echo
  echo "## 3. Débit TCP (Cloudflare, bindé \`en0\`)"
  echo
  echo "- **Download** : ${dl_mbps} Mbit/s (${DL_BYTES} octets en ${dl_time} s, HTTP ${dl_http})"
  echo "- **Upload** : ${up_mbps} Mbit/s (${UP_BYTES} octets en ${up_time} s, HTTP ${up_http})"
  echo
  echo "---"
  echo "*Rapport généré par \`scripts/wifi_perf_test.sh ${TAG}\`.*"
} > "$OUT"

echo "$OUT"
