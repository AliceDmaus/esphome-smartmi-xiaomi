# Smartmi Air Circulator Fan (ZLBPKQXHS02ZM)

The control board `CF2_MB V2.0` sits in the head, under the button panel. It carries a control MCU and a Tuya WiFi module (TYWE3SE). The two talk **TuyaMCU at 9600 baud**.

This config runs on an external ESP32-C3 SuperMini that takes over the job of the WiFi module. The remote control keeps working, because the MCU receives it, not the WiFi module.

> **Not tested:** flashing the original TYWE3SE. Ours was damaged by a wrong GND connection (see below) before it could be backed up and had stopped transmitting when the external ESP was connected. If your module still works, it drives the same line as the external ESP, so it must be removed or held in reset. We have not tried that.

## Wiring

| ESP32-C3 SuperMini | Fan board |
|---|---|
| GPIO21 (TX) | CN1, square pad (`WF_TX`) |
| GPIO20 (RX) | CN1, middle pad (`WF_RX`) |
| G | test pad `GND` |
| 3.3 | test pad `3V3` |

```
CN1 (unpopulated 3-pin header next to the WiFi module)

  [#]  square  WF_TX   data to the MCU
  (o)  middle  WF_RX   data from the MCU
  (o)          not used
```

The pad names are printed on the button side of the board.

**Things that went wrong for us:**

- **`BAT_IN` sits right next to `GND`.** Our GND wire was on `BAT_IN` at first, and that most likely killed the WiFi module. Check twice.
- **Never connect USB and the fan's 3V3 at the same time.** Unplug one before connecting the other.
- With an empty battery and no power supply the MCU is off and does not answer. It looks like a wiring fault.

## Flashing

1. Keep the SuperMini **disconnected from the fan**.
2. Hold its BOOT button while plugging in USB.
3. Run `esphome run smartmi-air-circulator.yaml`.
4. Unplug USB, then connect the four wires.

## Datapoints

| DP | Type | Meaning |
|---|---|---|
| 1 | bool | power |
| 2 | enum | mode: 0 nature, 1 normal, 2 smart (temperature) |
| 3 | value | level 1-4, equals 1 / 37 / 77 / 100 % of DP 107 |
| 4 | bool | vertical oscillation |
| 5 | bool | horizontal oscillation |
| 6 | enum | vertical angle: 30, 60, 90 (raw value = degrees) |
| 7 | enum | horizontal angle: 30, 60, 90, 120 (raw value = degrees) |
| 13 | bool | beeper |
| 14 | bool | child lock |
| 15 | bool | light |
| 22 | enum | countdown (not used here) |
| 101 / 102 | bool | center horizontally / vertically |
| 103 / 104 | | move by 7.5° (from the app, not used here) |
| 105 / 106 | bool | oscillate / center both axes |
| 107 | value | stepless speed 1-100 % |
| 108 | | fault code (from the app, never seen on the wire) |
| 109 | bool | WiFi switch (not used here) |
| 110 / 111 | value | oscillation limit left / right in degrees, factory 1 / 118 |
| 112 / 113 | value | oscillation limit bottom / top in degrees, factory 2 / 97 |
| 114 | bool | "test switch", enables DP 115 and 116 |
| 115 | value | temperature × 0.1 °C |
| 116 | value | motor speed in RPM |

### Temperature and motor speed

The MCU sends DP 115 and 116 **only while DP 114 is on**. DP 114 is off again after every MCU restart and does not show up in the datapoint query. The config therefore turns it back on whenever no reading has arrived for 15 seconds.

### Oscillation limits

DP 110-113 are absolute positions. The fan sweeps **between** left and right, and between bottom and top. If both values of a pair are close together, the head stays almost fixed: bottom 89 and top 92 makes it look straight up.

### Other notes

- The fan does not report a battery level.
- The MCU also sends a command `0x36` that ESPHome does not know. It logs a warning and everything still works.

## Box for the ESP

The SuperMini did not fit inside the housing, so it sits in a small printed box glued to the side of the head. That flat spot is about 50 × 50 mm and moves with the head, so the wires do not get twisted.

- Ready to print: [`box-and-lid.stl`](../case/box-and-lid.stl), or [`box.stl`](../case/box.stl) and [`lid.stl`](../case/lid.stl)
- Parametric source: [`case.py`](../case/case.py)
- Outer size 48 × 36 × 46 mm, no supports

![Box](../case/preview.png)
