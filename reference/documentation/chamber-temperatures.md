# Chamber temperatures by material

Research 2027-01-01, to size the chamber heater and choose the day-to-day materials. Nothing here is tested on this printer.

## Short version

- **60 °C covers almost everything planned:** ABS, ASA, PA-CF, PAHT-CF and smaller PC parts.
- 70 °C helps with large ABS and PC parts. 80 °C and up is for big unfilled nylon and PC parts, and is beyond what this build can take.
- PLA, PETG and TPU want a cool chamber: heater off, door or top open.
- **Design temperature: 65 °C** (user, 2027-01-01). 60 °C is enough for most prints. Don't go above 65 °C until the limit of the Nitehawk SB is known.

## By material

| Material | General range (OrcaSlicer) | What makers of 60 °C printers and filament use | For this printer |
| --- | --- | --- | --- |
| PLA | Ambient | Keep it cool. Above about 45 °C it can soften and clog | Heater off, open |
| PETG | Not in the table we read | Keep it cool | Heater off |
| TPU | Ambient | Keep it cool | Heater off |
| ABS | 50 to 70 °C | 60 °C (Creality), 40 to 60 °C (Flashforge) | 60 °C |
| ASA | 50 to 70 °C | 60 °C (Creality), 40 to 60 °C (Flashforge) | 60 °C |
| PC-ABS | 60 to 80 °C | | 60 to 65 °C |
| PC | 80 to 100 °C | 50 to 60 °C (Polymaker), 60 °C (Bambu, Creality) | 60 to 65 °C, smaller parts |
| PA-CF, PAHT-CF | Listed as nylon | 60 °C (Bambu, Creality), 40 to 60 °C for PA6-CF (Flashforge) | 60 °C |
| Nylon 6 and 12, unfilled | 70 to 100 °C | | 65 °C, expect warping on big parts |
| POM | 70 to 100 °C | | Not a target |
| PP | 40 to 70 °C | | 50 to 60 °C |

The OrcaSlicer numbers are the ideal for the plain polymer. Carbon fibre cuts shrinkage and warping, which is why the makers run filled nylon cooler.

## What the parts in the chamber can take

| Part | Limit | Source |
| --- | --- | --- |
| Nitehawk SB (toolhead board) | No published rating found [UNVERIFIED]. Assume the same as the Nitehawk-36 | |
| Nitehawk-36 | Tested by LDO in enclosed printers up to 65 °C. A motor current above 0.6 A heats it further | LDO docs |
| ACM panels (polyethylene core) | 80 °C | 3A Composites, Dibond guide. Check the datasheet of the sheet we buy |
| Beacon | 120 °C at the coil, 110 °C at the amplifier. Beacon doesn't extend its general statement to actively heated chambers | Beacon FAQ |
| Panel foam (polyimide) | About 200 °C, its adhesive about 120 °C | decisions.md 2026-12-30 |
| A/B motors and the gantry | No datasheet limit found [UNVERIFIED]. Builders' advice is around 60 °C | |
| Printed ABS parts | Lose stiffness well before they soften. Another reason to stay at 60 to 65 °C | |

The toolboard is the lowest limit we know of. The panels are the next one.

## For the heater design

- Open: power, voltage, position, control and the filter that shares its housing.
- It needs an over-temperature cutout that works without Klipper, set below 80 °C because of the panels.
- The P2S chamber heater is a useful reference for parts and controls, but this chamber is much larger, so its 200 W doesn't carry over.
- If any of it runs on mains, the earth, fuse and isolation plan is settled with the user before anything is bought or wired.

## Sources

- [OrcaSlicer wiki, material temperatures](https://www.orcaslicer.com/wiki/material_settings/filament/material_temperatures.html)
- [Bambu Lab wiki, chamber temperature](https://wiki.bambulab.com/en/software/bambu-studio/chamber-temperature)
- [Creality wiki, K2 Plus chamber temperature](https://wiki.creality.com/en/k2-flagship-series/k2-plus/chamber-temp)
- [Flashforge carbon fibre filament guide (PDF)](https://wiki.flashforge.com/resource/pictures/filament/carbon_fiber_filament_usage_guide.pdf)
- [Polymaker wiki, by material](https://wiki.polymaker.com/printing-tips/by-material-type)
- [Beacon FAQ](https://docs.beacon3d.com/faq/)
- [LDO Nitehawk-36](https://docs.ldomotors.com/en/Toolboard/nitehawk-36)
- [3A Composites Dibond guide (PDF)](https://www.display.3acomposites.com/files/downloads/products/en/aluminium-composite-sheets/EN_DIBOND_ProductGuide.pdf)
