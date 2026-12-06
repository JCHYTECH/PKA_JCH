#!/usr/bin/env python3
"""m5-frontmost-audio — détecteur local (sans app Companion) pour l'automatisation bureau.

Publie sur MQTT (changement d'état uniquement) :
  - dobby/m5/frontmost_app   → nom de l'app au premier plan (NSWorkspace, sans permission)
  - dobby/m5/audio_in_use    → "ON"/"OFF" (assertion coreaudiod audio-out, sans permission)

Identifiants MQTT lus dans ~/.config/pka-jch/mqtt-addons.json (0600).
Poll toutes les 4 s. Aucune dépendance à l'app Companion → stable.
"""
import json
import os
import subprocess
import time

import paho.mqtt.client as mqtt

CONF = os.path.expanduser("~/.config/pka-jch/mqtt-addons.json")
TOPIC_FRONT = "dobby/m5/frontmost_app"
TOPIC_AUDIO = "dobby/m5/audio_in_use"
DISCOVERY_PREFIX = "homeassistant"
POLL_SECONDS = 4

# NSWorkspace via ObjC bridge — ne nécessite ni Accessibilité ni Screen Recording
FRONTMOST_AS = '''use framework "AppKit"
set frontApp to current application's NSWorkspace's sharedWorkspace()'s frontmostApplication()'s localizedName() as text
return frontApp'''


def load_conf():
    with open(CONF) as f:
        return json.load(f)


def frontmost_app():
    try:
        r = subprocess.run(["osascript"], input=FRONTMOST_AS,
                           text=True, capture_output=True, timeout=5)
        return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None
    except Exception:
        return None


def audio_in_use():
    try:
        r = subprocess.run(["pmset", "-g", "assertions"],
                           text=True, capture_output=True, timeout=5)
    except Exception:
        return False
    out = r.stdout
    # "audio-out" n'apparaît que lorsqu'un flux audio sort réellement
    return "coreaudiod" in out and "audio-out" in out


def publish_discovery(client):
    client.publish("{}/sensor/m5_frontmost_app/config".format(DISCOVERY_PREFIX),
                   json.dumps({"name": "M5 Frontmost App",
                               "unique_id": "m5_frontmost_app", "state_topic": TOPIC_FRONT}),
                   retain=True)
    client.publish("{}/binary_sensor/m5_audio_in_use/config".format(DISCOVERY_PREFIX),
                   json.dumps({"name": "M5 Audio In Use",
                               "unique_id": "m5_audio_in_use", "state_topic": TOPIC_AUDIO,
                               "payload_on": "ON", "payload_off": "OFF"}),
                   retain=True)
    print("[discovery] publié", flush=True)


def main():
    cfg = load_conf()
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, client_id="m5-frontmost-audio")
    client.username_pw_set(cfg["user"], cfg["password"])
    client.connect(cfg["broker"], cfg["port"], 30)
    client.loop_start()
    print("listening/detecting via {}:{}".format(cfg["broker"], cfg["port"]), flush=True)
    publish_discovery(client)

    last_front = None
    last_audio = None
    while True:
        f = frontmost_app()
        a = audio_in_use()

        if f is not None and f != last_front:
            client.publish(TOPIC_FRONT, f, retain=True)
            print("[front] {}".format(f), flush=True)
            last_front = f

        a_str = "ON" if a else "OFF"
        if a_str != last_audio:
            client.publish(TOPIC_AUDIO, a_str, retain=True)
            print("[audio] {}".format(a_str), flush=True)
            last_audio = a_str

        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    main()
