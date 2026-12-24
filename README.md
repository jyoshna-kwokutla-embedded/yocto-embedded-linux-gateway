# Embedded Linux Gateway Using Yocto Project

[![tests](https://github.com/jyoshna-kwokutla-embedded/yocto-embedded-linux-gateway/actions/workflows/tests.yml/badge.svg)](https://github.com/jyoshna-kwokutla-embedded/yocto-embedded-linux-gateway/actions/workflows/tests.yml)

Embedded Linux gateway that collects sensor telemetry, buffers it locally during network outages, and publishes it to the cloud over MQTT in order when connectivity returns. The target system is a custom Yocto image containing only the components the device needs.

## Hardware and Tools

- Target board: Raspberry Pi
- OS: Embedded Linux, custom Yocto Project image
- Connectivity: Ethernet, TCP/IP, MQTT
- Sensor interfaces: I2C, SPI
- Languages: Embedded C/C++, Python (telemetry service simulation and tests)
- Tools: Git, systemd (service supervision, roadmap)

## Architecture

```mermaid
flowchart LR
    S["Sensors<br/>I2C / SPI"] --> T["Telemetry service"]
    T -->|network up| M["MQTT publish<br/>gateway/telemetry"]
    T -->|network down| B["Local buffer<br/>store-and-forward"]
    B -->|reconnected, in order| M
```

Board photo and wiring diagram will be added with the Raspberry Pi hardware bring-up.

## Demo

PC simulation output:

```text
publish -> gateway/telemetry: {"device": "gateway-01", "temperature_c": 22, "cycle": 0}
publish -> gateway/telemetry: {"device": "gateway-01", "temperature_c": 21, "cycle": 1}
network down: buffering {"device": "gateway-01", "temperature_c": 25, "cycle": 2}
publish -> gateway/telemetry: {"device": "gateway-01", "temperature_c": 25, "cycle": 2}
publish -> gateway/telemetry: {"device": "gateway-01", "temperature_c": 20, "cycle": 3}
publish -> gateway/telemetry: {"device": "gateway-01", "temperature_c": 26, "cycle": 4}
Simulation complete: no readings lost during the outage.
```

## Result

MQTT telemetry published every cycle; the reading taken during the simulated network outage was buffered and delivered in order after reconnection — zero readings lost. 4 unit tests passing (no loss, buffering, ordered delivery, topic format).

## Build and Run

```bash
python3 gateway_service.py
python3 -m unittest test_gateway_service -v
```

## Status

Started December 2026. Status: in development — PC simulation complete, Yocto image build for Raspberry Pi next, followed by live sensor integration, systemd supervision, and boot-time/image-size measurement.


## Hardware Design

Custom 2-layer Raspberry Pi carrier PCB designed in Altium Designer with 40-pin Pi header, USB-C 5V input with AMS1117-3.3 regulator, I2C, SPI and UART headers and status LED. Schematic, PCB layout, 3D board render (render, not a photograph) and BOM are in the `Hardware Design/` folder. Status: board designed and routed, fabrication and bring-up pending.
