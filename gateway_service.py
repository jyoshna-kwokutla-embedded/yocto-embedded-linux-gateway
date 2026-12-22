"""Embedded Linux gateway telemetry service simulation.

Models the gateway data path on a PC before deployment on hardware:

- Collect a sensor reading once per cycle.
- Publish it to the MQTT telemetry topic when the network is up.
- Buffer readings locally during an outage and publish them, in order,
  when connectivity returns (store-and-forward).

Run: python3 gateway_service.py
"""

import json
import random
import time

MQTT_TOPIC = "gateway/telemetry"


def publish(reading: dict) -> None:
    """Publish one reading (print stands in for the MQTT client)."""
    print(f"publish -> {MQTT_TOPIC}: {json.dumps(reading)}")


def main() -> None:
    buffer: list[dict] = []

    for cycle in range(5):
        reading = {
            "device": "gateway-01",
            "temperature_c": random.randint(20, 30),
            "cycle": cycle,
        }
        network_up = cycle != 2  # simulated outage at cycle 2

        if network_up:
            for buffered in buffer:
                publish(buffered)
            buffer.clear()
            publish(reading)
        else:
            buffer.append(reading)
            print(f"network down: buffering {json.dumps(reading)}")

        time.sleep(0.2)

    print("Simulation complete: no readings lost during the outage.")


if __name__ == "__main__":
    main()
