# Nevermore options for Thunderbird

> **2027-01-01: probably none of these.** The user will probably make a custom filter together with the chamber heater. The Micro V6 in the model is a stand-in for the space. This page is background: the fan, carbon and fit notes still help with our own design. Heater limits: `reference/documentation/chamber-temperatures.md`.

Research 2026-12-23. Sources: the Nevermore GitHub repos (`nevermore3d/Nevermore_Micro`, `nevermore3d/StealthMax`), LDO's Voron 2.4 docs (docs.ldomotors.com: printed part guide Rev D, build FAQ, wiring guide Rev D) and the Thunderbird Fusion model.

## Update 2026-12-29: options compared, not decided

The user may use something other than the kit's Nevermore. A Micro V6 is in the Thunderbird model as a candidate: it fits between the bed rails, in front of the bed heater.

| Option | Filter | Where | For and against |
| --- | --- | --- | --- |
| **Nevermore Micro V6** (best of the ready-made ones) | Carbon | Under the bed | Replaces the V5 Duo upstream. Same size, quieter, handles more heat, magnet-held cartridge. Needs 2x 5015 fans and 8x 6x3 mm magnets (the kit has 3x6) |
| Nevermore Micro V5 Duo | Carbon | Under the bed | The kit has its hardware. Thin lids can warp |
| SEPARATOR by Thejiral (Printables 590107) | Recirculating | Under the bed | Different design in the same spot. Fit not checked |
| BentoBox | HEPA and carbon | Anywhere in the chamber | Catches particles too, but restricts airflow more. Needs a mount |
| Nevermore StealthMax | HEPA and 2 L carbon | Panel | Strongest and biggest. Better left to Stage 4 |

## What the LDO kit gives us

- The kit builds a **Nevermore Micro V5 Duo** (printed part guide Rev D: "Print the version which uses 3x6 magnets"). The kit has the hardware but **no fan** for it, and no carbon.
- The LDO build FAQ replaces manual pages 250-253 and 256 (the stock exhaust) with LDO's guide at `ldomotion.com/guides/nevermore-v5-duo---v24`. Not read yet: the fetch tool could not reach that domain. Read it before printing.
- Wiring guide Rev D: the pre-wired "Filter Fan" goes to **FAN3 (PF9)**. LDO's Leviathan config (`MotorDynamicsLab/LDOVoron2`, `Firmware/leviathan-printer-rev-d.cfg`, checked 2026-12-28) uses the same port on the Leviathan: `[heater_fan exhaust_fan]`, `pin: PF9`. That file is headed Leviathan V1.1 and ours is V1.2, so check the FAN3 label on the board. Still open: whether this lead is the Nevermore fan or a separate one. The Leviathan fan ports are 5 V or 24 V selectable; match the fan before plugging it in.
- LDO also ships `exhaust_cover.stl` to blank the stock exhaust opening. DoomCube's rear panel has no exhaust cutout, so we don't need it.

## Nevermore Micro V5 Duo (the kit's version)

- Two 5015 blowers, intake on top, exhaust upward. Made for the Voron V2: it sits **under the bed, between the two bed extrusions**, fixed with one M3 into a 2020 T-nut on each side.
- **Fits Thunderbird as is.** The V2 plenum (`V5_Duo/V2/V2_Duo_Plenum.stl`) is 130.0 mm wide, and Thunderbird's bed extrusions are 130 mm apart (x -65 to +65). The plenum is 20.6 mm tall. The space from the extrusion tops (z -225) to the bed heater (z -220.5) leaves room for the lid, but check the cartridge height against the heater before printing.
- Cartridge: regular or XL (XL is 10 mm longer and holds more carbon, but needs a stronger fan and pellets). Vorlong's longer bed extrusions leave room for XL, or for a second Micro.
- Fans: a 5015 rated over 200 Pa. Nevermore suggests the Delta BFB0524HH or a Sunon MF50152VX (24 V).
- Print in ABS/ASA (the repo says "made for ABS/PC/PETG"). It sits under the heated bed, so print it like any chamber part.
- Toolchanger: it's under the bed, clear of the docks, the tophat and the umbilicals, so it stays through Stage 4.

## Nevermore StealthMax (possible Stage 4 upgrade)

- 2 L carbon basket (20 times a Micro) plus HEPA, with an optional exhaust slider for slight negative pressure. 12 V Delta BFB0712HF fan; needs a 12 V source or a selectable fan port.
- Mounts: the **Back Panel Mount** uses the stock V2 back panel cutout and the top rear 2020. DoomCube has no back panel cutout, and the top rear is where the gantry and the future umbilicals are. The **Direct On Panel Mount** goes on any panel: you drill two 40 mm holes. A user mod includes an "Umbilical Mount BPM".
- Choose at Stage 4, once the tophat and umbilical layout are set. The DOPM on a side or rear panel, low in the chamber, is the likely fit.

## Hot chamber note

The target materials include Nylon and PA-CF in a heated chamber. Nevermore's notes say plain carbon works less well when hot. "Nevermore Scorch" (zeolite with KMnO4) works better hot, and "Boost" (50/50 carbon and Scorch) is their pick for chambers around 50 °C ±10. Use Boost or Scorch for the hot-chamber prints.
