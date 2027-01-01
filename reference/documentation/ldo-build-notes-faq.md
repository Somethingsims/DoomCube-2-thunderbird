# LDO Build Notes / FAQ — Reference
Source: `Build Notes_FAQ _ LDO Documentation.pdf`  
LDO notes reference the Official Voron V2.4 Assembly Manual as of **2023-07-04**.

> Notes in **[brackets]** are specific to this build's stack (Stealthburner + Rapido 2 Plus UHF + G2E, Beacon, Leviathan, Nitehawk SB, Monolith CNC gantry). Updated 2026-09-26; earlier bracket notes referred to Rapidoburner, which was dropped 2026-05-30.
>
> **[Build note — gantry]** The stock manual's A/B drive (p62+), gantry (p82+) and A/B belt (p124+) sections are replaced by the LDO Monolith manual (`ldo-monolith-gantry-v2-batch-2-plus.pdf`). The LDO notes for those pages below apply only where the Monolith manual doesn't cover the step.
>
> **[Build note — parts we don't use]** Deck supports (p29-30): DoomCube's panel frame holds the deck. Drag chains (p194-195): the build has an umbilical. Nevermore (p250-253, 256): probably a custom filter with the chamber heater (decisions.md 2027-01-01).

---

## General Notes

**Extrusion tolerance warning:** Due to tight tolerances on extrusions and roll-in T-nuts, test-fit before assembly to identify which side of each extrusion fits the T-nuts best, or pre-load T-nuts before joining extrusions.

**M5 Shim substitution (applies everywhere):** The kit includes M5 Precision Spacers (1mm brass) — use these wherever the manual says "M5 Shim." This applies throughout the entire build unless a specific note overrides it.

---

## Page-by-Page Deviations from the Voron 2.4 Assembly Manual

### Frame & Early Assembly
| Manual Page | LDO Deviation |
|------------|---------------|
| **p19** | Use M5 Precision Spacers (brass) in place of M5 Shims — applies everywhere unless noted |
| **p29–30** | Install deck supports now. LDO deck panel is **4mm** thick — use `deck_support_4mm` STL, not the 3mm version |
| **p39** | Connect steppers per the LDO wiring guide, not the stock manual |

### Build Plate
| Manual Page | LDO Deviation |
|------------|---------------|
| **p54** | Remove protective plastic film from bed before applying magnetic sheet. After applying, trim holes for mounting bolts (p59) |
| **p55** | **SKIP** — heater pad is pre-applied |
| **p56** | **SKIP** — heater fuse is pre-installed |
| **p57** | Use M4×6 BHCS already attached to the bed |
| **p59** | Use **M3×20 SHCS** (not M3×16 — bed and spacers are thicker in LDO kit) |

### Gantry / Rails
| Manual Page | LDO Deviation |
|------------|---------------|
| **p88** | Do not use the holes at the **ends** of the rails — use the second holes in from each end |
| **p104** | Use the black M5 Washer instead of the M5 Shim |
| **p114–116** | Complete steps on p115–116 first, then set gantry on Z joints (use rubber rail stopper mid-rail, avoids needing long zip ties) |

### Toolhead
| Manual Page | LDO Deviation |
|------------|---------------|
| **p129–130** | Check you have the correct X-carriage for CW2 and follow the Stealthburner manual |
| **p143** | Insulate the inductive probe before installation |
| **p145** | **SKIP** — kit does not use hall effect endstops |
| **p146–147** | V2.4r2 Kit builds Stealthburner + Clockwork 2 — follow the separate Stealthburner manual |

> **[Build note — pages 129–147]** This build IS Stealthburner, with G2E in place of CW2 and the Rapido 2 Plus UHF in place of the Revo. Follow the Stealthburner manual; use the G2E instructions for the extruder and Phaetus's SB adapter for the hotend. Skip the CW2 steps. Probe is Beacon, not the inductive probe (skip p143).

### Electronics & Wiring
| Manual Page | LDO Deviation |
|------------|---------------|
| **p149** | Wiring differs — refer to LDO wiring guide. Kit does **not** use a 5V PSU |
| **p150** | Use LDO Beefy RPi Mount — **does NOT apply to Rev D kits** |
| **p152** | **SKIP** — no 5V PSU |
| **p156** | Use 1.0mm AC inlet with integrated switch. Refer to LDO wiring guide |
| **p158–160** | Use LDO Z endstop printed part and PCB — see wiring guide. Only install the 5mm shaft from p159 |
| **p162** | **SKIP** — kit uses XY Endstop PCB board |
| **p163** | Follow only the step for the XY Endstop board |
| **p169** | **SKIP** — kit does not use a support bracket |
| **p170–171** | Refer to LDO wiring guide for Leviathan and electronics placement |
| **p172** | **SKIP** — no 5V PSU |
| **p174–178** | Follow LDO guide for configuring the **Leviathan** controller board |
| **p182–183** | **SKIP** — kit uses combined inlet. See wiring guide |
| **p186–189** | **SKIP** — see wiring guide |
| **p190** | **SKIP** — Leviathan supplies 5V for RPi (via USB or PCB power adapter depending on revision) |
| **p191** | Refer to LDO wiring guide for appropriate steps |
| **p192–193** | **SKIP** — different electrical components. Rev D uses Nitehawk SB |
| **p194–195** | **CRITICAL:** Keep wires **loose** when running through cable chains. Tight wires cause fatigue and premature breaks |
| **p196** | **SKIP** — kit uses Nitehawk SB toolhead PCB. See LDO Toolhead Wiring guide |
| **p205–209** | **SKIP** — different electrical components. See wiring guide |

> **[Build note — p158–160]** We are NOT using the LDO Z endstop. Beacon probe handles Z homing. Install only the 5mm shaft if needed for carriage clearance; skip the Z endstop PCB and printed mount entirely.

### Screen / Display
| Manual Page | LDO Deviation |
|------------|---------------|
| **p214–216 & 220–221** | Screen instructions differ by revision. For Rev C/D: use BigTreeTech touchscreen, print mount and follow BTT wiring guide |

### Finishing
| Manual Page | LDO Deviation |
|------------|---------------|
| **p234** | Use alternate Z-belt cover if LED wires were routed through the Z-motor opening |
| **p250–253 & 256** | **SKIP** — follow LDO Nevermore mod guide instead. Rev C/D: use BigTreeTech touchscreen |

---

## Summary: Pages to SKIP entirely (Rev D build)
| Pages | Reason |
|-------|--------|
| p55, p56 | Heater pad and fuse pre-installed |
| p145 | No hall effect endstops |
| p146–147 | Stealthburner manual used instead (follow it, with G2E + Rapido 2 Plus UHF deviations) |
| p150 | RPi mount note doesn't apply to Rev D |
| p152, p172 | No 5V PSU |
| p162 | Uses XY Endstop PCB |
| p169 | No support bracket |
| p182–183, p186–189 | See wiring guide |
| p190 | Leviathan handles 5V for RPi |
| p196 | Uses Nitehawk SB toolhead PCB |
| p205–209 | Different electrical components |
| p250–253, p256 | Follow LDO Nevermore guide |

---

## Summary: Critical build tips (don't miss these)
1. **Pre-load or test-fit T-nuts** before joining extrusions — tight tolerances.
2. **Use M5 Precision Spacers**, not M5 shims, everywhere.
3. **Deck support is 4mm**, not 3mm.
4. **Rails:** Skip end holes, use second from each end (p88).
5. **Bed screws:** M3×20, not M3×16 (p59).
6. **Cable chains:** Keep wires loose — tight wires break prematurely (p194–195).
7. **Bed:** Heater pad and fuse are pre-installed; skip those pages.
8. **All electronics:** Follow the LDO wiring guide, not the stock manual wiring pages.
