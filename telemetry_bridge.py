#!/usr/bin/env python3
"""
Lightweight MQTT Telemetry Bridge for embedded nodes and sensor pipelines.
Publishes structured JSON telemetry payloads at a configurable interval.
"""

import json
import os
import random
import signal
import sys
import time
from datetime import datetime, timezone

import paho.mqtt.client as mqtt

MQTT_BROKER = os.getenv("MQTT_BROKER", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
MQTT_TOPIC = os.getenv("MQTT_TOPIC", "telemetry/nodes")
PUBLISH_INTERVAL = float(os.getenv("PUBLISH_INTERVAL", "5.0"))
NODE_ID = os.getenv("NODE_ID", "node-01")

running = True


def handle_stop(signum, frame):
    global running
    print("\n[INFO] Stopping telemetry bridge...")
    running = False


def sample_metrics() -> dict:
    return {
        "node_id": NODE_ID,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "readings": {
            "temperature_c": round(22.0 + random.uniform(-1.5, 2.5), 2),
            "humidity_pct": round(48.0 + random.uniform(-3.0, 4.0), 2),
            "bus_voltage_v": round(3.30 + random.uniform(-0.05, 0.05), 3),
        },
    }


def on_connect(client, userdata, flags, reason_code, properties=None):
    if reason_code == 0:
        print(f"[OK] Connected to {MQTT_BROKER}:{MQTT_PORT}")
    else:
        print(f"[WARN] Connection returned code {reason_code}")


def main():
    signal.signal(signal.SIGINT, handle_stop)
    signal.signal(signal.SIGTERM, handle_stop)

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"{NODE_ID}-pub")
    client.on_connect = on_connect

    try:
        client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)
    except Exception as exc:
        print(f"[ERROR] Unable to connect to MQTT broker: {exc}")
        sys.exit(1)

    client.loop_start()
    topic = f"{MQTT_TOPIC}/{NODE_ID}"

    try:
        while running:
            payload = sample_metrics()
            res = client.publish(topic, json.dumps(payload), qos=1)
            if res.rc == mqtt.MQTT_ERR_SUCCESS:
                print(f"[PUB] {topic} -> {payload['readings']}")
            else:
                print(f"[WARN] Publish failed with rc={res.rc}")
            time.sleep(PUBLISH_INTERVAL)
    finally:
        client.loop_stop()
        client.disconnect()
        print("[INFO] Disconnected cleanly.")


if __name__ == "__main__":
    main()
