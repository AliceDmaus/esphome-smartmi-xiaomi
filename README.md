# ESPHome for Smartmi and Xiaomi fans and air purifiers

Local control for three devices in Home Assistant, without any vendor cloud or app. All three run this in daily use.

| Device | Model | What runs ESPHome | Config | Guide |
|---|---|---|---|---|
| Smartmi Air Circulator Fan | ZLBPKQXHS02ZM | added ESP32-C3 SuperMini | [yaml](smartmi-air-circulator.yaml) | [guide](docs/smartmi-air-circulator.md) |
| Smartmi Standing Fan 2S | zhimi.fan.za4 | original ESP32 module | [yaml](smartmi-standing-fan-2s.yaml) | [guide](docs/smartmi-standing-fan-2s.md) |
| Xiaomi Smart Air Purifier 4 Lite | zhimi.airp.rmb1 | original ESP32 module | [yaml](xiaomi-air-purifier-4-lite.yaml) | [guide](docs/xiaomi-air-purifier-4-lite.md) |

The Standing Fan 2S and the purifier were flashed **without soldering**, with jumper wires pushed into unpopulated header holes. The Air Circulator needs four soldered wires.

## What is new here

- **Air Circulator:** a datapoint map for its TuyaMCU, including the free oscillation limits for all four directions, and how to get temperature and motor speed out of it. Plus a 3D printable box for the ESP.
- **Standing Fan 2S:** a config for current ESPHome versions, with `nature` / `normal` presets on the fan entity and buttons that turn the head.
- **Air Purifier 4 Lite:** wiring notes for the board with the J3/J4 headers. The component itself comes from [dhewg/esphome-miot](https://github.com/dhewg/esphome-miot).

## Safety

- **Mains voltage:** the purifier and the Standing Fan 2S have a built-in mains power supply. Unplug before opening and never touch or rewire anything while the device is plugged in. If you are not sure which parts carry mains voltage, stop.
- Only connect GND, TX and RX of a **3.3 V** USB-UART adapter. Never connect its 3.3 V or 5 V pin while the device powers itself.
- If the device has to be plugged in while flashing, run the laptop on battery.
- **Back up the original firmware first.** There is no official download, without a backup there is no way back.
- A backup contains your WiFi password and device keys. Keep it private.
- You do this at your own risk. Opening the device will most likely void the warranty.

## Quick start

1. Install [ESPHome](https://esphome.io/) (tested with 2026.12.1).
2. Download the config for your device.
3. Copy `secrets.yaml.example` to `secrets.yaml` next to it and fill in your values.
4. Build it: `esphome compile <config>.yaml`
5. Follow the guide for your device to back up and flash it once over the wire. Later updates work over WiFi.

Home Assistant then discovers the device on its own.

## Credits and license

- [`components/zhimi_miio`](components/zhimi_miio) is from [deviant-aut/esphome-zhimi-miio](https://github.com/deviant-aut/esphome-zhimi-miio) (commit `7b4da2b544`). Changes here: preset modes on the fan entity and a missing include for ESPHome 2026.12.
- The Standing Fan 2S config is based on [dhewg/esphome-miot#117](https://github.com/dhewg/esphome-miot/pull/117) by OhneNik. [Issue #115](https://github.com/dhewg/esphome-miot/issues/115) has board photos.
- The purifier config is based on [dhewg/esphome-miot](https://github.com/dhewg/esphome-miot).

Same license as ESPHome: C++ code under GPLv3, everything else under MIT. See [LICENSE](LICENSE).

This is a hobby project and not affiliated with Smartmi, Xiaomi or Tuya.
