# Nitehawk-36: what to do with the spare

One Nitehawk-36 Rev C is on hand. The Stealthburner uses the Nitehawk SB from the kit, so this board is a spare (decisions.md 2027-01-01). No use is chosen yet.

## What's on the board

RP2040, one TMC2209 stepper driver, ADXL345 accelerometer, USB with a second USB port, 24 V supply at up to 120 W. One heater output, one thermistor input, a part fan output, a hotend fan output with speed sensing, a probe port, an X endstop input, a filament sensor input and a neopixel output. The fan and probe ports can be set to 24 V or 5 V. It runs Klipper, and LDO publishes the pin map.

It's essentially a small Klipper board with one of everything. It doesn't have to ride on a toolhead.

## Options

| Use | What it would use | Fit |
| --- | --- | --- |
| **Chamber heater and filter controller** (suggested) | Two fan outputs (one reads speed), the thermistor input for chamber temperature, the heater output to switch a relay or SSR signal | Good. It goes with the heater and filter we plan to make ourselves. Mount it in the electronics bay, away from the heat |
| Filament dry box or feeder | Stepper, filament sensor, heater, thermistor, fan | Good. Sits outside the printer on one USB cable and 24 V |
| Portable input shaper | ADXL345 over USB, clamped to the bed or another printer | Good, and it can be combined with any other use. The Nitehawk SB already covers the toolhead |
| Electronics bay helper | Bay fans, LEDs, door sensor | Works, but the Leviathan may have enough free ports |
| Motorized extra: filter flap, nozzle brush, camera slider | Stepper, endstop input | Possible, nothing planned |
| Second toolhead | What it was made for: a tool with a 36 mm extruder motor | Depends on the toolchanger. Wait for that choice |
| Bench controller for other projects | RP2040 with a driver and switched outputs | Possible with your own firmware |
| Emergency spare | | It doesn't replace the SB directly: different mount and wiring |

## Limits

- The heater output switches low voltage DC. It must never switch mains directly. With a relay or SSR, the heater still needs its own over-temperature cutout that works when Klipper or this board fails.
- LDO tested it in enclosed printers up to 65 °C. Keep it out of the heated chamber unless the use needs it there.
- The driver's sense resistor is 0.100, not Klipper's default, and LDO recommends under 0.7 A. Set both in the config.

Sources: [LDO Nitehawk-36 docs](https://docs.ldomotors.com/en/Toolboard/nitehawk-36), [MotorDynamicsLab/Nitehawk-36](https://github.com/MotorDynamicsLab/Nitehawk-36).
