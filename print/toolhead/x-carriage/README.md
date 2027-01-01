# X carriage for the Monolith belt clamp, and Beacon spacer

Made 2026-12-29 in Project Thunderbird (`Toolhead T0 (Stealthburner)`). Fits on screen only: **not printed or tested**.

| File | Qty | What it is |
| --- | --- | --- |
| `x_carriage_monolith_right.stl` | 1 | Right half of the X carriage |
| `x_carriage_monolith_left.stl` | 1 | Left half |
| `beacon_spacer_bar_uhf.stl` | 1 | Spacer between the carriage and the Beacon. **Don't print yet**, see below |

Print in black ABS: 0.4 mm nozzle, 0.2 mm layers, 4 walls, 40% infill. The files are in the position they have in the printer, so turn them in the slicer.

## What was changed

It is the stock Voron Stealthburner MGN12 carriage with:

- the 6 mm belt teeth filled in, because the Monolith clamp holds the belts
- the back opened up so it goes over the clamp
- two holes under it for M3 heat-set inserts (4.7 mm wide, 6 mm deep) that hold the Beacon spacer. Check the hole size against the inserts on hand

Hardware: 4x M3x10 socket head screws into the MGN12H block (3.3 mm of thread), 2x M3x18 for the Beacon.

## Checks in the model

- No overlap with the clamp, block, beam or rail.
- Left travel: 175.5 mm, enough for the 350 mm bed (needs 175).
- Right travel: 173.6 mm, **1.4 mm short**. The lower right screw tab of the G2E cable cover touches the right joint plate. Trim about 2.5 mm off that corner and leave its screw out. The Nitehawk cover may have a different shape, so check it at assembly.

## Before printing the Beacon spacer

It is 11.0 mm tall. That puts the Beacon's face 2.8 mm above the nozzle tip and its screw heads 2.4 mm above it. Beacon's docs ask for about 3 mm. The height relies on Phaetus's spec sheet: the Rapido 2 Plus UHF is 79 mm long and the HF is 71 mm, so the nozzle sits 8 mm lower. Those are whole millimetres and the Undertaker nozzle may differ, so with the toolhead assembled, measure from the bottom of the carriage to the nozzle tip. The model has 18.0 mm. If yours differs, change the spacer height by the same amount.

**Never fit this spacer with the shorter HF hotend:** the Beacon would sit below the nozzle and hit the bed first.

The standard Stealthburner printhead doesn't fit the UHF hotend. The model uses Siboor's UHF front body and front duct, taken from [seriousrob/SB_Rapido_UHF_G2E](https://github.com/seriousrob/SB_Rapido_UHF_G2E), a set for this same hotend and extruder. They are 8.3 mm longer than stock and use the stock CW2 rear half. They clear the Beacon in the model. The print files are in `../uhf-printhead/`, kept out of git because that repo states no licence. The Voron logo is removed from the body (2026-12-29). Its front plate is built in, so the kit's separate front plate isn't used. Check both in the slicer's preview. An alternative is Baze's printhead (Printables 683307).

## Source and licence

Derived from [VoronDesign/Voron-Stealthburner](https://github.com/VoronDesign/Voron-Stealthburner), GPL-3.0. The clamp shape is from Monolith3D's toolhead files.
