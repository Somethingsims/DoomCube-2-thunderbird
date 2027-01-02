# Umbilical, gantry wiring and filament path plan

Planned 2026-12-29. Nothing here is built or tested. Cable lengths come from the Thunderbird model and need a trial with string or spare wire before anything is cut.

## Short version

- Two loops. Loop 1 runs from the toolhead to the middle of the rear gantry extrusion. Loop 2 runs from the gantry to the back of the frame.
- Everything then goes down the back of the printer, through the bottom deck, into the electronics bay.
- The top of the printer stays free for toolchanger umbilicals and the tophat. The Z drives moved to the bottom for this on 2026-12-30.
- The filament tube and the toolhead wires run as one bundle to the back wall of the riser (section below). Loop 1 to the gantry is no longer the plan.

## Preferred route, 2027-01-01: filament and toolhead wires in one bundle, out the back

User's idea: the toolhead wires follow the filament tube so they stiffen each other, and the filament enters at the back like on the P2S, not through the top door. A riser wall is fine. **Calculated, not tested.** It replaces the two separate lines in the next section.

| | Bundle |
| --- | --- |
| At the toolhead | 45 mm radius elbow, pointing to the right front (45° forward of straight right), tilted up 20° |
| Other end | Exact center (x 0) of the riser's rear wall. A printed guide turns the tube from 25° at the wall to 40°, ending at y 222, z 360 |
| Free length | 760 mm (745 to 775 also pass) |
| Stiffness | 4 mm tube, the wires and a 1 mm spring steel wire. Without the spring wire it drops into the print |
| Tightest bend | About 42 mm radius, checked from Z 0 to Z 350 |
| Clearance | About 50 mm to the toolhead, at least 39 mm above the gantry, about 78 mm to a stock style Z chain. Slides along the door near full height. Can rub the front right idler around mid height, so that corner needs a smooth guard |

Checked on a 5 x 5 grid of toolhead positions with the bundle 30% softer and 40% stiffer. At 40% softer it sags into the print, so the spring wire matters. Of about 50 layouts tried with a 60 mm riser and 430 through the back panel under the frame, none passed. That was a limited search, not proof that they can't work.

The gantry to bay run then carries only the A/B motor and endstop wires. The toolhead wires run down inside a rear corner extrusion to the electronics bay (next section). Join the tube and wires with clips, not tight zip ties, so the tube can be replaced and isn't squeezed. Drawing: `design/filament-path/bundle-rear-exit.png`.

## Toolhead wires down the corner extrusion, 2027-01-01

User's idea: use the open space in the rounded uprights, without changing the corner parts. Measured in the model on the rear right corner; not tried with a real cable.

- The rounded extrusion has two closed hollow chambers along its full 580 mm. Each fits a 12 mm circle. Use one per cable: Nitehawk SB in one, Beacon USB in the other. The two rear uprights give four channels in total, so the cables can be separated further if needed.
- The corner parts already have an open notch on the inside that reaches both chambers, at the top and the bottom. Through the 5 mm accent plates, a cable up to about 5.5 mm goes straight into a chamber. At 6 to 6.5 mm it has to lean by 1 to 4 mm. At 7 mm or more the lower corner is too tight, so the parts would need a bigger notch.
- Bare cable only. Plugs don't fit through the notch, so fit one end after threading. LDO says the 6-pin Micro-Fit at the adapter end is easy to crimp again. The Beacon cable needs its USB plug cut and refitted, or its other connector taken off.
- Cable facts: the Nitehawk cable is rated for a 28 mm bend radius and 105 °C (LDO docs). Its diameter isn't published: measure it. Shops list it at 2 to 2.5 m; the route needs about 2 m. Beacon's cable is listed at 6 ft (1.83 m), which is probably too short.
- Deburr the cut ends of the extrusion and protect the cable there. No mains wires in these chambers.
- The bottom deck hole then only has to pass the A/B motor and endstop wires.
- The filament fitting goes through the plain riser band, below the skirts, so no skirt needs a hole.

## Wires roughed in, 2027-01-01

In the Thunderbird model under `Wiring (rough-in)`. Only the wires whose ends are fixed are in. Cable sizes are assumptions: 5 mm for motor cables, 2.6 mm for endstop wires. Exact board connectors are not checked. Picture: `design/filament-path/wiring-rough-in.png`.

| Colour | Wires | Route |
| --- | --- | --- |
| Blue | A and B motors | Along the top of the rear gantry extrusion, down the Z chain, through the deck, then the rear, right and front ducts to the Leviathan |
| Yellow | X and Y endstops | Same route, ending in the front duct |
| Green | Four Z motors | Through the ducts to the front edge of the Leviathan |
| Black | Z chain, 10 x 10 mm, placeholder | Right of centre, fixed on the rear gantry extrusion at x 50 and low on the frame at x 98 |

- **Chain:** about 548 mm long, 24 mm bend radius at the centreline. It arches up above the gantry: its top is at z 274 with the gantry at Z 350, under the door (z 323.6). The user approved a Z chain (2027-01-01). The chain and both brackets are placeholders.
- **Chain clearances:** about 7 mm to the toolhead at the back stop and about 5 mm to the A/B belts that cross the back. Tight, so the brackets have to hold the chain straight.
- **Deck hole:** about 16 mm at x 98, y 210. It isn't cut in the model. Settle it before the deck panel is cut.
- **Not in yet:** filament tube, toolhead cables, bed, mains and fan wires.

## Route at full height, 2027-01-01

The gantry was parked at Z 350 to check the route, with the toolhead in the middle. Pictures: `design/filament-path/gantry-at-z350.png` and `beacon-wire-inside.png`. **Since the end of 2027-01-01 it is back at mid height (Z 146),** with the chain, wires and bundle redrawn for that height. The notes below describe Z 350. The shapes don't move with the gantry, so redraw them if it is moved.

- **Orange:** filament tube, from the elbow on the G2E to the fitting at the exact center of the back. **Red:** Nitehawk cable (5.5 mm assumed). **Pink:** Beacon cable (3 mm assumed).
- **Beacon wire inside the toolhead** (user: it must not run on the outside). From the connector through the window in the spacer bar, up between the two X carriage halves, across behind the hotend heatsink, up the wire channel in the Printhead rear part and past the Nitehawk board, then out of the top of the G2E cable cover with the Nitehawk cable. It clears every part. Closest: almost touching the front printhead half beside the heatsink, and about 10 mm from the hotend heater block. **3 mm is the limit at the tight spot. Measure the real cable.** Tightest bend about 7 mm radius, fixed. Its plug has to pass, or be fitted afterwards.
- The cable cover needs an opening at the top for both cables. It belongs to the elbow and strain relief part, which isn't designed yet.
- At this height the bundle lies against the underside of the door and the right side of the riser. The gantry clears the frame, Z idlers and riser. The motor tops pass about 2 mm under the height of the Z idlers.
- The turn down into the corner extrusion has a 28 mm radius for the Nitehawk cable, which is what LDO asks for. The cable brushes the edge of the chamber in the model, so deburr it.
- Length from the toolhead to the bottom of the corner extrusion: about 1.7 m for Nitehawk and 1.85 m for Beacon. The run through the bay isn't drawn. **The stock 1.83 m Beacon cable is too short.**

## Motor wire exits and orientation, 2027-01-01

Turn every motor so its wires point to the middle of the printer. Checked against the space in the model.

| Motors | Where the wires come out | Point them | Why |
| --- | --- | --- | --- |
| A and B (LDO 2504 S45R, as in the model) | Fixed leads from the middle of one side, close to the rear cap. About 12 mm from the cap end, estimated from a [product photo](https://www.fabreeko.com/products/ldo-42sth48-2504ahs45r-high-temp-stepper-motor-by-ldo). The cap faces up here, so that is near the top | At each other, along the rear gantry extrusion | Clear on both. The Monolith manual says the same (p44, p52). Outward hits the uprights, backward faces the back insulation |
| Z, four (LDO-42STH48-2004AC) | 6-pin plug on one side of the rear cap, 16 mm wide, 5 mm proud ([LDO drawing](https://cdn.shopify.com/s/files/1/0541/6638/8905/files/LDO-42STH48-2004AC_RevA.pdf)) | Toward the middle of the bay, left motors right and right motors left | Clear on all four. Outward hits the belt drive, upward leaves about 16 mm to the deck insulation |

The Z plug leads are 1000 mm. Wires in the model were redrawn to match.

## Filament fitting to buy, 2027-01-01

Recommendation: run one unbroken 4 mm tube through the riser wall and only clamp it there, so there is no joint for filament to catch on. Nothing is bought.

- **Use:** a PC4-M10 push-fit coupler of the pass-through kind, as in this [dry box pass-through](https://www.printables.com/model/80802-dry-box-filament-pass-through). Some have an internal stop, and sellers often don't say. One with a stop can be drilled out to about 4.1 to 4.2 mm. Its temperature rating at the 65 °C chamber is `[UNVERIFIED]`.
- **Fallback:** a [Tameson 4 mm bulkhead fitting](https://tameson.com/products/f26g7-4mm-push-in-fitting-brass-fkm-bulkhead), brass with FKM seal, rated to 150 °C. It joins two tubes inside instead of passing one through, its bore isn't listed, and the shop sells only to businesses.
- **Avoid:** push-fit elbows, whose corner is too tight for filament, and the [SMC KQ2E bulkhead](https://my.rs-online.com/web/p/pneumatic-fittings/7714920), which is rated to 60 °C.
- The 45 mm radius bend at the toolhead is a printed guide, not a bought part.

**Stiffening the bundle:** [danec's Nitehawk umbilical](https://www.printables.com/model/1573432-voron-nitehawk-sb-complete-umbilical-mounting-rout) uses a 2 mm PTFE tube with two 0.51 mm music wires as a spine, and clip-on links instead of zip ties. A good starting point for our clips.

## Sideways route, 2027-01-01

**Superseded the same day by the bundle above.**

**Calculated, not tested.** The user asked for a sideways exit at the toolhead. Both lines were simulated as springy tubes with gravity, moving the head through a 5 x 5 grid of positions at Z 350 in both directions. The filament tube was also checked lower down and at Z 0. Stiffness was varied by at least 30% either way, because the real values aren't known.

**Result: sideways works, with an 80 mm riser under the top door.** At 50 mm the loops can flip into a second shape and drop to nozzle height or below. At 70 mm the filament tube still can.

| | Filament tube | Wires (loop 1) |
| --- | --- | --- |
| At the toolhead | Printed elbow on the G2E inlet, 45 mm radius, pointing to the left front (50° forward of straight left) | Gland lying flat on top of the extruder motor, pointing to the left rear (50° behind straight left) |
| Other end | Through the left side of the riser, near the middle (y -30), 42 mm above the current door sheet, tilted up 25° into the printer | On the rear gantry extrusion, 80 mm left of centre, pointing right and up 50° |
| Free length | 660 mm of 4 mm tube | 500 mm, with a 1.2 mm spring steel wire instead of 0.8 mm |
| Tightest bend | 44 mm radius | 39 mm radius |
| Clearance | At least 32 mm above the gantry. Slides along the door near full height and can brush a corner idler, so the riser needs a smooth guard there | 7 mm to the toolhead, 1 mm to the top rear idlers. Slides along the door at the rear |

The two lines stay 55 mm apart. Drawing: `design/filament-path/loops-at-z350.png` (solid is filament, dashed is wires). The check shapes were removed from the model on 2027-01-01.

Not covered: friction, the twist in the cable, the real stiffness of the bundle, and loop 2. Before printing the riser, try it with real tube and a wire bundle. Dry PA-CF is brittle: bend the actual filament to a 44 mm radius as a test.

## How others do it, 2027-01-01

Research only, nothing chosen. Parts looked at are in `reference/mods/umbilical-refs/` (local copy, not in git).

**Stock Voron 2.4:** all wires go through drag chains. The toolhead wires run through the X and Y chains to the back of the gantry. There they join the A and B motor wires, and everything goes down one Z chain to the electronics bay (assembly manual p195 to 204). The Z chain arches up above the gantry.

**DoomCube:** its README keeps the stock Z chain for the A/B motors and Y endstop, and offers an umbilical in place of the X and Y chains. The DoomCube mods folder has an upper Z chain anchor with a cable gland and a PTFE pass-through.

| Source | Useful part |
| --- | --- |
| [Monolith, OlBamboozler](https://github.com/Monolith3D/Monolith_Gantry/tree/HEAD/UserMods/OlBamboozler) | Z chain box for the rear Monolith extrusion, 31 x 67 x 48 mm, with room for motor connectors, and a lower mount |
| [DoomCube, crag-h4k](https://github.com/FrankenVoron/DoomCube-2/tree/HEAD/Mods/crag-h4k/z-chain-cable-gland-ptfe-anchor) | Gland, chain and filament tube on one bracket. Made for the stock A drive, so it won't bolt on here |
| [Galileo 2, hartk](https://github.com/JaredC01/Galileo2/tree/HEAD/user_mods/hartk/G2E_Umbilical) and [JosAr](https://github.com/JaredC01/Galileo2/tree/HEAD/user_mods/JosAr/G2_Umbilical_for_z_chain) | G2 toolhead gland mounts. Both point up |
| [z-umbilical_mod](https://github.com/juliusjj25/z-umbilical_mod) | Replaces the Z chain with a second umbilical: gantry box with a sideways gland, and a deck box |
| [DraftShift CableManagement](https://github.com/DraftShift/CableManagement) | Rear plates for 2 to 6 tools, TPU cable clips (Stage 4) |

**Would a Z chain fit here? First check, straight-line geometry only, replaced by the modeled chain in "Wires roughed in" above.** About 93 mm is free between the bed heater and the rear gantry extrusion. With a 28 mm bend radius the chain is about 590 mm long. Its top is at about z 280 with the gantry at Z 350, under the current door (z 323.6), and about 240 mm above the gantry at Z 0. Right of centre it clears the simulated wire loop by about 20 to 29 mm at Z 350. Left of centre it hits it. With the gantry low, the wire loop can touch the tall arch when the toolhead is at the rear right. That needs a proper simulation.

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
| Frame end | Fixed bracket on a rear frame extrusion, about halfway up the Z travel, so the loop is shortest. **Doubtful:** the gantry passes about 4 mm from the back insulation. A stock style Z chain is the alternative (section above) |
| Along the gantry | Motor and endstop wires follow the rear and side extrusions. The Monolith cable clips (`print/optional-cable-clips`) screw to the milled Z joints |
| Length | Set by a trial with the gantry at the top and at the bottom |

Keep the loop clear of the rear Z belts at both ends of travel.

## Into the electronics bay

The bottom deck has a 12 mm hole at the rear. It's probably too small for two USB cables, 24 V, two motor cables and the endstop wires, especially with connectors fitted. Measure the bundle and its largest connector **before the deck panels are cut**, then enlarge the hole or add a second one. Fit a grommet. **Update 2027-01-01:** the toolhead cables now go down the corner extrusion, so this hole only passes the motor and endstop wires: about 16 mm at x 98, y 210.

Keep these wires away from the mains side of the bay, which is on the rear DIN rail.

## Filament path

- The tube goes into the top of the G2E through a push-fit coupler.
- It leaves sideways and goes to a fitting in the back wall of the riser (preferred route above). The spool or dry box sits behind the printer.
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

1. The 80 mm riser is modeled (`plan/top-section-plan.md`). Design the filament elbow and the chain brackets, and settle the bottom deck cable hole before that panel is cut.
2. With the gantry running by hand, trial both loops with string, at all four corners and both ends of Z.
3. Design the rear gantry bracket and the frame bracket from the trial.
4. Print them with the toolhead parts in Stage 2.
