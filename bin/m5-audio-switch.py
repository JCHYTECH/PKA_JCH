#!/usr/bin/env python3
"""m5-audio-switch — listener MQTT qui bascule la sortie audio par défaut du M5.

Écoute le topic `dobby/m5/audio_output` (payload = nom du device cible).
Pour les appareils Bluetooth (table BT_DEVICES), force d'abord la connexion
via blueutil (le Phantom ne s'auto-reconnecte pas). Réessaie jusqu'à 45 s
(boot + reconnexion), puis exécute SwitchAudioSource.
Publie le résultat sur `dobby/m5/audio_output/result`.

Identifiants MQTT lus dans ~/.config/pka-jch/mqtt-addons.json (0600).
"""
import json
import os
import subprocess
import time

import paho.mqtt.client as mqtt

CONF = os.path.expanduser("~/.config/pka-jch/mqtt-addons.json")
TOPIC = "dobby/m5/audio_output"
RESULT_TOPIC = "dobby/m5/audio_output/result"
SAS = "/opt/homebrew/bin/SwitchAudioSource"
BLUEUTIL = "/opt/homebrew/bin/blueutil"
RETRY_SECONDS = 90

# Appareils Bluetooth qui nécessitent une connexion explicite (nom -> adresse MAC)
BT_DEVICES = {
    "PHANTOM-FC0C": "20-fa-bb-04-fc-0c",
}


def load_conf():
    with open(CONF) as f:
        return json.load(f)


def list_outputs():
    r = subprocess.run([SAS, "-a", "-t", "output"], capture_output=True, text=True)
    return [line.strip() for line in r.stdout.splitlines() if line.strip()]


def bt_connected(addr):
    try:
        info = subprocess.run([BLUEUTIL, "--info", addr],
                              capture_output=True, text=True, timeout=10).stdout
        # ", connected" évite de matcher « not connected »
        return ", connected" in info
    except Exception:
        return False


def bt_connect(addr):
    try:
        subprocess.run([BLUEUTIL, "--connect", addr],
                       capture_output=True, text=True, timeout=20)
    except Exception as ex:
        print("[bt] connect error: {}".format(ex), flush=True)


def switch(target, timeout=RETRY_SECONDS):
    addr = BT_DEVICES.get(target)
    deadline = time.time() + timeout
    last_bt_try = 0
    while time.time() < deadline:
        if addr and not bt_connected(addr) and (time.time() - last_bt_try) > 8:
            print("[bt] connecting {} ({})".format(target, addr), flush=True)
            bt_connect(addr)
            last_bt_try = time.time()
        if target in list_outputs():
            s = subprocess.run([SAS, "-s", target], capture_output=True, text=True)
            msg = (s.stdout or s.stderr or "").strip()
            return "ok: switched to {}{}".format(target, (" — " + msg) if msg else "")
        time.sleep(2)
    return "error: '{}' not found after {}s".format(target, timeout)


def main():
    cfg = load_conf()

    def on_connect(client, userdata, flags, rc):
        print("[connect] rc={}".format(rc), flush=True)
        client.subscribe(TOPIC)

    def on_message(client, userdata, msg):
        target = msg.payload.decode().strip()
        print("[cmd] {}".format(target), flush=True)
        result = switch(target)
        print("[result] {}".format(result), flush=True)
        client.publish(RESULT_TOPIC, json.dumps({"target": target, "result": result}))

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, client_id="m5-audio-switch")
    client.username_pw_set(cfg["user"], cfg["password"])
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(cfg["broker"], cfg["port"], 30)
    print("listening {} via {}:{}".format(TOPIC, cfg["broker"], cfg["port"]), flush=True)
    client.loop_forever()


if __name__ == "__main__":
    main()
