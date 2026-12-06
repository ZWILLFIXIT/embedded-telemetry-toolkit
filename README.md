# Embedded Telemetry Toolkit

Lightweight open-source Python utilities for edge telemetry, MQTT JSON publishing, and time-series monitoring pipelines (such as Mosquitto, InfluxDB, and Grafana) across embedded Linux nodes and control/sensor setups.

## Features
- **Simulation & hardware-ready sampling:** Run pipelines immediately with synthetic telemetry or plug in real sensor/serial/GPIO readers.
- **Configurable via environment variables:** Easy integration with `systemd`, Docker, or edge gateways.
- **Graceful shutdown:** Cleanly stops loops and closes MQTT connections on `SIGINT` / `SIGTERM`.

## Quick Start

```bash
git clone [https://github.com/ZWILLFIXIT/embedded-telemetry-toolkit.git](https://github.com/ZWILLFIXIT/embedded-telemetry-toolkit.git)
cd embedded-telemetry-toolkit
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 telemetry_bridge.py
