# Umbilical, gantry wiring and filament path plan

Planned 2026-12-29. Nothing here is built or tested. Cable lengths come from the Thunderbird model and need a trial with string or spare wire before anything is cut.

## Short version

- Two loops. Loop 1 runs from the toolhead to the middle of the rear gantry extrusion. Loop 2 runs from the gantry to the back of the frame.
- Everything then goes down the back of the printer, through the bottom deck, into the electronics bay.
- The top of the printer stays free for toolchanger umbilicals and the tophat. The Z drives moved to the bottom for this on 2026-12-30.
- The filament tube is separate from the wires, so either can be changed alone.

## Sideways route, 2027-01-01

**Calculated, not tested.** The user asked for a sideways exit at the toolhead. Both lines were simulated as springy tubes with gravity, moving the head through a 5 x 5 grid of positions at Z 350 in both directions. The filament tube was also checked lower down and at Z 0. Stiffness was varied by at least 30% either way, because the real values aren't known.

**Result: sideways works, with an 80 mm riser under the top door.** At 50 mm the loops can flip into a second shape and drop to nozzle height or below. At 70 mm the filament tube still can.

| | Filament tube | Wires (loop 1) |
| --- | --- | --- |
| At the toolhead | Printed elbow on the G2E inlet, 45 mm radius, pointing to the left front (50° forward of straight left) | Gland lying flat on top of the extruder motor, pointing to the left rear (50° behind straight left) |
| Other end | Through the left side of the riser, near the middle (y -30), 42 mm above the current door sheet, tilted up 25° into the printer | On the rear gantry extrusion, 80 mm left of centre, pointing right and up 50° |
| Free length | 660 mm of 4 mm tube | 500 mm, with a 1.2 mm spring steel wire instead of 0.8 mm |
| Tightest bend | 44 mm radius | 39 mm radius |
| Clearance | At least 32 mm above the gantry. Slides along the door near full height and can brush a corner idler, so the riser needs a smooth guard there | 7 mm to the toolhead, 1 mm to the top rear idlers. Slides along the door at the rear |

The two lines stay 55 mm apart. Drawing: `design/filament-path/loops-at-z350.png` (solid is filament, dashed is wires). Shapes in the model: `CHECK filament path, sideways, 80 mm riser`.

Not covered: friction, the twist in the cable, the real stiffness of the bundle, and loop 2. Before printing the riser, try it with real tube and a wire bundle. Dry PA-CF is brittle: bend the actual filament to a 44 mm radius as a test.

## Loop 1: toolhead to gantry

| Item | Plan |
| --- | --- |
| Carries | Nitehawk SB cable (USB and 24 V) and the Beacon USB cable |
| Toolhead end | PG7 cable gland on the G2E, pointing sideways (section above). hartk's `G2E_Umbilical` mount (Galileo 2 repo, user mods) points up, so this needs our own version. The stock mount needs a PG7 gland, M3x35 and M3x50 screws |
| Gantry end | Printed strain relief at the centre of the rear gantry extrusion. To design |
| Support | 1.2 mm spring steel wire inside the sleeve (was 0.8), so the loop stands up and stays off the print |
| Length | The farthest corner is about 420 mm away in plan view. Start the trial at 500 mm (was 550) |

Beacon needs its own USB run unless the Nitehawk SB has a port that can carry it. Check the board when it's in hand. Use a flexible USB cable: Beacon's stock cable isn't recommended for constant bending.

## Loop 2: gantry to frame

| Item | Plan |
| --- | --- |
| Carries | Everything from loop 1, the A and B motor wires, and the X and Y endstop wires |
| Gantry end | Same rear bracket as loop 1 |
| Frame end | Fixed bracket on a rear frame extrusion, about halfway up the Z travel, so the loop is shortest |
| Along the gantry | Motor and endstop wires follow the rear and side extrusions. The Monolith cable clips (`print/optional-cable-clips`) screw to the milled Z joints |
| Length | Set by a trial with the gantry at the top and at the bottom |

Keep the loop clear of the rear Z belts at both ends of travel.

## Into the electronics bay

The bottom deck has a 12 mm hole at the rear. It's probably too small for two USB cables, 24 V, two motor cables and the endstop wires, especially with connectors fitted. Measure the bundle and its largest connector **before the deck panels are cut**, then enlarge the hole or add a second one. Fit a grommet.

Keep these wires away from the mains side of the bay, which is on the rear DIN rail.

## Filament path

- The tube goes into the top of the G2E through a push-fit coupler.
- It leaves sideways and goes to a fitting in the left side of the riser (section above). The spool or dry box sits outside, on the left or behind.
- Use tube with 2.5 or 3 mm bore. The smaller bore drags more on a long path.
- Coil the tube around the umbilical only if a trial shows that it sags or snags.

## Height above the toolhead

The model gives these figures for a flat, closed top deck:

| | mm |
| --- | --- |
| Bed surface to underside of the top deck | 453 |
| Toolhead height, nozzle to top of extruder | 132 (about 140 with the UHF hotend) |
| Print height left | about 321 (about 313 with the UHF hotend) |

The cable gland, tube and their bends take more off that. **Superseded 2026-12-30:** the heights above are for the 530 mm frame, where opening the deck would only have reached about 326 mm. The 580 mm uprights give the full 350 mm even with a closed deck, before the cable and its bends. **Superseded 2026-12-31:** the flat top deck is gone and a hinged top door replaces it, so the cable can't pass through the top. With the door closed it touches from about Z 165 when the toolhead is at the back. First idea: a sideways exit at the toolhead with a flatter loop. The user will probably add a riser under the top door for the rest (2027-01-01, `plan/top-section-plan.md`).

## Toolchanger later

Loop 2 stays, minus the toolhead cables. Each tool gets its own umbilical to a fixed exit at the top rear, so loop 1 and its gantry bracket are the only parts that are replaced.

## Order of work

1. Design the 80 mm riser, the filament elbow and the two gland brackets, and settle the bottom deck cable hole before that panel is cut.
2. With the gantry running by hand, trial both loops with string, at all four corners and both ends of Z.
3. Design the rear gantry bracket and the frame bracket from the trial.
4. Print them with the toolhead parts in Stage 2.
