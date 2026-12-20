# Xiaomi Smart Air Purifier 4 Lite (zhimi.airp.rmb1)

ESP-WROOM-32D plus a control MCU that speaks MIoT serial at 115200 baud on GPIO17/16. ESPHome replaces the firmware of the original ESP32. See also the [wiki page of esphome-miot](https://github.com/dhewg/esphome-miot/wiki/Xiaomi-Smart-Air-Purifier-4-Lite-(zhimi.airp.rmb1)).

This is for `rmb1`. The Chinese model `rma3` has no separate MCU and does **not** work.

**The power supply inside runs on mains voltage.** Keep it covered and do all wiring with the plug pulled.

## Flash header

Both headers are at the corner of the board next to the ESP module and are unpopulated:

| Hole | USB-UART adapter (3.3 V) |
|---|---|
| J3 `GND` | GND |
| J3 `D_TX` | **TXD** |
| J3 `D_RX` | **RXD** |
| J4 `BT` and `GND` | bridge them with a jumper wire |

`D_TX` and `D_RX` are labelled **from the adapter's point of view**, so the wires are not crossed. Do not connect 3.3 V or 5 V of the adapter.

Jumper wires with pins work without soldering. The holes are a bit large, a toothpick next to each pin keeps it in place.

## Back up and flash

1. With the mains plug pulled: connect the wires and bridge `BT` to `GND`. The bridge has to be in place **before** power comes on.
2. Make sure the power cable is on J1.
3. Plug in the adapter (laptop on battery), then the purifier. No beep is normal, it waits in download mode.
4. Back up the original firmware twice and compare the files:
   ```
   esptool --port /dev/ttyUSB0 read-flash 0 ALL original-1.bin
   esptool --port /dev/ttyUSB0 read-flash 0 ALL original-2.bin
   cmp original-1.bin original-2.bin
   ```
5. Only if both are identical, write ESPHome (the factory image from `esphome compile`):
   ```
   esptool --port /dev/ttyUSB0 write-flash 0x0 firmware.factory.bin
   ```
6. Pull the mains plug, remove all wires including the bridge, plug all connectors back in and put it back together.

## Notes

- **Three beeps and it stays off:** the cover is open. It is fine once the cover is closed.
- **Unplugged connectors:** flashing worked with J8 unplugged. Most likely only the power cable on J1 is needed, but we have not tested that. Plug everything back in before closing the housing.
