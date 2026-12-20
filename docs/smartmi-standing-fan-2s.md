# Smartmi Standing Fan 2S (zhimi.fan.za4)

Board `SWF2_B01_V2` with an ESP-WROOM-32D and an STM32 control MCU. ESPHome replaces the firmware of the original ESP32, nothing is added. The two chips speak the **legacy miio protocol** (`props power "on"`) at 115200 baud on GPIO17/16, not MIoT.

## Opening

Unplug the fan. Work from the **front**: take off the grille and the rotor, the screws of the housing are behind them. The visible screw between stand and head is not enough.

The mains power supply is built in, most likely in the base, and 12 V go up to the board. Check that only the low voltage cable reaches the head before you continue.

## Flash header

There are 2 × 3 plated holes next to the ESP module. Seen from the component side with the module at the top:

```
  (o) GPIO0    (o) TX
  (o) ?        (o) RX
  (o) ?        (o) GND
```

Leave the two unknown holes empty. Jumper wires with pins hold well enough when slightly tilted, no soldering needed.

| Hole | USB-UART adapter (3.3 V) |
|---|---|
| TX | RXD |
| RX | TXD |
| GND | GND |
| GPIO0 | GND, only while powering up |

Do **not** connect the adapter's 3.3 V or 5 V. The fan powers the board itself.

## Back up and flash

Do all wiring with the mains plug pulled.

1. Connect the wires, GPIO0 to GND.
2. Plug in the adapter (laptop on battery), then plug in the fan. The ESP32 now waits in download mode.
3. Back up the original firmware twice and compare the files:
   ```
   esptool --port /dev/ttyUSB0 read-flash 0 ALL original-1.bin
   esptool --port /dev/ttyUSB0 read-flash 0 ALL original-2.bin
   cmp original-1.bin original-2.bin
   ```
4. Only if both are identical, write ESPHome (the factory image from `esphome compile`):
   ```
   esptool --port /dev/ttyUSB0 write-flash 0x0 firmware.factory.bin
   ```
5. Pull the mains plug, remove all wires, plug it in again.

## Notes

- **Turn left / right** only works while the fan is on and oscillation is off.
- The motor cannot run backwards.
- The related za3 has a Bluetooth remote that is received by the ESP, so it needs extra configuration. See [deviant-aut/esphome-zhimi-miio](https://github.com/deviant-aut/esphome-zhimi-miio). Our za4 came without a remote.
