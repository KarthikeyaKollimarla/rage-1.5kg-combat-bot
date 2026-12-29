# RAGE — 1.5 kg (3 lb) Invertible Eggbeater Combat Robot

**RAGE** is a 1.5 kg (Beetleweight) 2WD, fully invertible vertical eggbeater combat robot designed for inter-college robowars. Built around a sculpted TPU 95A chassis, bolt-on 6061/7075 aluminum D-plates, hinged spring-steel forks top and bottom, and a belt-driven 334 g steel eggbeater (~123 J at 10,500 RPM).

![RAGE v2 Assembly — Lid Off](docs/images/RAGE2_preview_lid_off.png)

---

## Highlights

- **Invertible 2WD layout:** 70 × 22 mm wheels protrude 13 mm above and below the 44 mm chassis (`Z = 13–57 mm`), keeping the robot drivable and the weapon at hitting height upside down.
- **Armored wheel pods & deflector cheeks:** Front corners angle back to deflect horizontal hits, while rounded side pods with 6 mm outer walls protect the wheels.
- **Top & bottom hinged forks:** Four 2 mm spring-steel forks bolt outside the rounded uprights so you keep the ground game even when flipped.
- **Modular belt-driven weapon:** 2-tooth steel eggbeater on an M8 Grade 12.9 dead shaft with 608 bearings and a 2:1 round-belt reduction to protect the brushless motor from shock loads.
- **100% parametric CAD:** Every critical dimension is defined as a named variable at the top of [`cad/rage_beetle_v2.py`](cad/rage_beetle_v2.py) (Build123d / OpenCASCADE).

---

## Repository Structure

```text
rage-1.5kg-combat-bot/
├── README.md
├── .gitignore
├── cad/
│   ├── rage_beetle_v2.py              # Parametric Build123d source script
│   ├── step/
│   │   ├── RAGE2_assembly.step        # Full 29-part reference assembly
│   │   ├── RAGE2_body_TPU.step        # Main chassis tub + uprights
│   │   ├── RAGE2_lid_TPU.step         # Vented & engraved top cover
│   │   ├── RAGE2_D_plates_6061.step   # 2× 4 mm upright reinforcement plates
│   │   ├── RAGE2_forks_springsteel.step # 4× 2 mm top/bottom hinged forks
│   │   └── RAGE2_eggbeater.step       # 2-tooth eggbeater + 32 mm pulley
│   └── stl/
│       ├── RAGE2_body_TPU.stl         # Print-ready TPU 95A body
│       ├── RAGE2_lid_TPU.stl          # Print-ready TPU 95A lid
│       └── RAGE2_assembly.stl         # Full assembly mesh (preview only)
└── docs/
    └── images/
        ├── RAGE2_preview_lid_off.png  # Lid-off orthographic + iso render
        └── RAGE2_preview_body.png     # TPU body render
```

![RAGE v2 TPU Body](docs/images/RAGE2_preview_body.png)

---

## Key Specifications

| Parameter | Value |
| :--- | :--- |
| **Weight class** | 1.5 kg (3 lb / Beetleweight) |
| **Estimated total mass** | ~1,425 g (~75 g safety margin) |
| **Body dimensions** | 184 × 188 × 44 mm (`X = -92..92`, `Y = ±94`, `Z = 13..57 mm`) |
| **Fork tip reach** | `X = 126 mm`, `Z = 0.5 mm` above floor |
| **Wheelbase / Track** | 150 mm track width (center-to-center) |
| **Wheels** | 2× 70 mm OD × 22 mm W (armored wells, invertible) |
| **Weapon swing / width** | Ø65.7 mm swing, 78 mm wide hit zone (+8 mm pulley) |
| **Weapon mass & energy** | 334 g steel rotor · ~123 J @ 10,500 RPM (~36 m/s tip speed) |
| **Weapon reduction** | 2:1 belt drive (16 mm motor pulley → 32 mm weapon pulley) |
| **Belt center distance** | 63 mm |

---

## Electronics & Hardware BOM

| Subsystem | Recommended Part | Notes |
| :--- | :--- | :--- |
| **Drive motors** | 2× **25GA-370** (12V, 400–500 RPM) | Overvolted on 4S for ~500–620 RPM & high torque. 4 mm D-shaft. |
| **Drive ESCs** | 2× **15A–20A Bidirectional Brushed ESC** | Instant reverse (no brake) — plugs directly into FlySky RX. |
| **Weapon motor** | **2806.5 / 2807 (1700KV)** brushless outrunner | Mounted on 19×19 mm M3 pattern inside center bulkhead. |
| **Weapon ESC** | **50A AM32** (or BLHeli_32) brushless ESC | AM32 handles high-inertia spinner spin-up best. |
| **Weapon belt** | **3 mm polyurethane round belt** or Viton O-ring | Size for ~10–12% stretch; slips safely on dead-stop hits. |
| **Weapon shaft** | **M8 Grade 12.9 shoulder bolt** | Dead-shaft setup clamped across the D-plates. |
| **Weapon bearings** | 2× **608-2RS** (8×22×7 mm) | Light press fit into the eggbeater end plates. |
| **Battery** | **4S 850–1000 mAh LiPo** (75C–100C, XT30/XT60) | Wrap in thin foam inside the TPU pocket. |
| **Radio / RX** | **FlySky FS-i6 / FS-i6X** + **FS2A 4CH** (or decased FS-iA6B) | Enable built-in Elevon mix & **set Failsafe to 0%**. |
| **Power disconnect** | Removable **XT30/XT60 link** | Accessible through the rear lid cutout. |
| **Fasteners** | M3 (lid & motors), M4 (forks + nyloc nuts) | Use **blue Loctite 243** on all metal-to-metal threads. |

---

## Materials Guide

| Part | Recommended | Budget / Alternative | Avoid |
| :--- | :--- | :--- | :--- |
| **Eggbeater rotor** | Hardox 450/500 or EN24 (45–50 HRC) | EN8 / EN19 hardened & tempered | Mild steel, bare aluminum, 3D prints |
| **Weapon pulley (32 mm)** | 6061-T6 or 7075-T6 aluminum (CNC turned) | PA12-CF *(test fitting only)* | PLA / PLA-CF |
| **Motor pulley (16 mm)** | Aluminum with locknut on motor shaft | Turned steel prop adapter | 3D-printed pulleys |
| **Upright D-plates (4 mm)** | 7075-T6 aluminum | 6061-T6 aluminum or 4–5 mm G10/FR4 | 3D-printed plates |
| **Forks (2 mm)** | EN42/EN47 spring steel (45–50 HRC) | 2 mm Hardox 450 or Grade 5 titanium | PLA-CF, PETG, mild steel |
| **Dead shaft** | M8 Grade 12.9 shoulder bolt / EN24 rod | — | Grade 8.8 bolts |
| **Chassis body** | **TPU 95A** | — | PLA, PETG |
| **Top lid** | **TPU 95A** | PETG-CF or PA-CF (saves ~10–15 g) | PLA |

---

## Weight Budget

| Component | Est. Weight | Source |
| :--- | :---: | :--- |
| Body (TPU 95A, printed) | ~325 g | CAD solid: 404 g |
| Lid (TPU 95A, printed) | ~55 g | CAD solid: 71 g |
| 2× Upright D-plates (4 mm 6061 Al) | 50 g | CAD exact |
| 4× Hinged forks (2 mm spring steel) | 47 g | CAD exact |
| Eggbeater rotor (steel) | 334 g | CAD exact |
| Pulleys, M8 shaft, 608 bearings, belt | ~95 g | Typical |
| 2× 25GA-370 drive motors | ~180 g | Typical |
| 2× 70×22 mm wheels + hubs | ~90 g | Typical |
| 2807 weapon motor + 50A ESC | ~85 g | Typical |
| 2× Brushed drive ESCs | ~35 g | Typical |
| 4S 850–1000 mAh LiPo | ~110 g | Typical |
| FlySky RX + XT30 link + wiring/screws | ~65 g | Typical |
| **Total** | **~1,471 g** *(~1,425 g w/ lighter print infill)* | **1,500 g limit** |

---

## 3D Printing Settings (TPU 95A)

Print [`cad/stl/RAGE2_body_TPU.stl`](cad/stl/RAGE2_body_TPU.stl) and [`cad/stl/RAGE2_lid_TPU.stl`](cad/stl/RAGE2_lid_TPU.stl) **flat, floor-down, with no supports**.

- **Nozzle:** 0.4 mm (or 0.6 mm for faster/stronger prints)
- **Walls / Perimeters:** 4–5 walls
- **Top / Bottom layers:** 6 layers
- **Infill:** 35–40% gyroid
- **Speed:** 25–30 mm/s
- **DFM check:** Watertight single solid, ~1.2% overhang area (< 5% limit), min wall 1.76 mm, zero knife edges.

---

## Pre-Build Checklist

1. **Verify drive motor mounting:** The motor wall expects an Ø8 mm collar boss and 2× M3 holes spaced **17 mm** apart (`DRIVE_HOLE_SP`). Measure your 25GA-370 motors before printing.
2. **Verify weapon motor pattern:** Bulkhead is drilled for **19×19 mm M3** (`WM_PAT`). Update if using a 16×16 mm motor.
3. **Laser/waterjet Hardox holes:** Cut all eggbeater holes directly from [`cad/step/RAGE2_eggbeater.step`](cad/step/RAGE2_eggbeater.step) — Hardox is difficult to drill manually.
4. **Fork hinging:** Each fork has two M4 holes (hinge + stop). Slightly slot the stop hole in your CAM file so the forks pivot freely on uneven floors.
5. **Safety & tech check:** Configure FlySky failsafe to kill throttle (`0%`) on signal loss, add a physical weapon lock for the pits, and verify the removable link is easily accessible.

---

## Regenerating the CAD

Install [Build123d](https://build123d.readthedocs.io/) and run the parametric source script:

```bash
python cad/rage_beetle_v2.py
```

All key dimensions (`BX0/BX1`, `WHEEL_R`, `SX/SZ`, `DRIVE_HOLE_SP`, `WM_PAT`, `FORK_BOT`, `LOBE`) are defined at the top of the file. Regenerated files are written to `cad/exports/`.

---

## License

Open-source hardware — feel free to fork, modify, and build for competition. Credits appreciated!
