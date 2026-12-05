# Roadmap — Manufacturing of an Aerospace Nozzle (v2: RS-25 chamber + bell)

**Innovative Manufacturing (1 CFU) · four-person team · 7 days (5–12 Dec 2026)**

**Deliverables:** ① written report (~8–9 pages, weighted toward AM/printing), ② **one printed RS-25-style thrust chamber (combustion chamber + first part of the bell) with internal helical cooling channels** as the physical demo, ③ peer contribution statement.

> **Scope in one sentence:** print one scaled replica of the **NASA RS-25 main combustion chamber and the first part of its Rao bell** (Ø30 mm throat, 120 mm tall, real RS-25 proportions) with a **conformal 7.5 mm wall** carrying **8 helical cooling channels**, using a **0.2 mm nozzle at 0.08 mm layers**, and **prove with a water test whether the channels print open and leak-tight**.

> **What changed from v1:** real RS-25 proportions instead of a generic bell; the part is 120 mm tall with a Ø113 mm exit and ≈ 288 g of PETG; the outer wall follows the gas path (constant thickness, like a real engine); 8 channels instead of 6; 0.2 mm nozzle. **The print takes ≈ 25–40 h on the 0.2 mm nozzle (≈ 8–12 h on 0.4 mm) instead of ~2 h — the biggest new risk (§4 gate G2, §7).**

> **How to use this file:** single source of truth for *what* we build, *who* does what, *when* and *how*. If a task is not on this page we don't do it.

---

## 0. First hour (D1)

1. `git pull --rebase` (this file replaced v1).
2. Names are in §3 (Gigi, Fede, Matte, Anita).
3. Replace the four `Student N — ID 0000000` placeholders in `03_Project_Report/LaTeX_Source/main.tex`.
4. **Book the Bambu Lab H2D for 36 h continuous: D4 (Tue 8) 10:00 → D5 (Wed 9) 22:00.** Confirm the **0.2 mm hotend** for the H2D is available. Have ≥ 400 g of PETG.
5. 10-minute sync: confirm scope (§1), roles (§3), the three hard gates (§4), and the nozzle decision rule (G2).

---

## 1. What we build

### Why RS-25, and why this is an "innovative manufacturing" project

The RS-25 (SLS core stage, ex-Space Shuttle Main Engine) cools its main combustion chamber (MCC) with ~390 **axial** coolant channels **milled** into a copper-alloy (NARloy-Z) liner and closed out by electroforming. Milling limits channels to simple, mostly straight paths. Layered manufacturing removes that limit: a **helical** channel inside a curved, conformal wall cannot be milled in one piece but can be printed. NASA already prints channel-cooled chambers (GRCop-42/84, laser powder bed fusion). Our DFAM question: *can FDM/PETG produce helical internal channels in a real-engine geometry that are open, dimensionally correct and leak-tight?*

### How the inner profile is built (real data + standard method)

| Item | RS-25 / SSME (real) | Our part | Source |
| :--- | :--- | :--- | :--- |
| Throat diameter | 261.75 mm (standard throat) | **30.00 mm** (scale ≈ 1 : 8.7) | Pizzarelli et al., JPC 2012 |
| Contraction ratio (chamber/throat area) | 3 | **3** → chamber Ø51.96 | same |
| Area ratio at end of MCC | 5 | **5** → Ø67.08 at z = 74.81 (marked on the part) | same |
| Injector face → throat | 15.222 in ≈ **1.40 Dt** (large-throat MCC) | **42.00 mm** | cryo-rocket.com SSME LTMCC model (from Rocketdyne/Boeing data) |
| Full-nozzle area ratio | 69.5 (≈ 69–78 depending on source) | shapes the divergent; full nozzle not built | same; L3Harris spec sheet |
| Divergent wall | MCC divergent = first part of the full-nozzle **Rao bell** | 80 % Rao (TOP) bell for ε 69.5: θn = 32.28°, θe = 7.31°, **cut flat at z = 120** (Ø112.93, ε 14.17, wall angle 24.73°) | Rao 1960/1961; θn/θe from Rao's graph (digitised) |
| Throat blends | Rao standard | 1.5·Rt upstream, 0.382·Rt downstream | Rao; Sutton; Huzel & Huang |
| Coolant channels | ~390 axial, milled, rectangular | **8 helical**, teardrop Ø3.5 mm, printed | Copper Development Assoc.; NASA TM 19870007469 |
| Chamber pressure | ~206 bar (2994 psia) | gas-path sizing at 4 bar (paper study) | L3Harris |

**Assumptions (to declare in §2):** the exact RS-25 contour is not public. The 30° convergent half-angle and the barrel-to-cone blend R = 1·Rt are common practice, not RS-25 data. The Rao parabola approximates the method-of-characteristics optimum. Our throat → MCC-exit length is 1.09 Dt vs. ≈ 0.83–0.88 Dt on the real engine (its downstream throat blend is not published) — state this difference. P4 checks θn/θe against Rao's graph in Huzel & Huang or Sutton before the CAD freeze; if they differ, change them in the script and re-run.

The whole profile is **tangent-continuous (G1)**: every line/arc/parabola joint is tangent (independently checked: all joint angles match within 0.01°).

### The part: `05_RS25_Chamber_Helical`

All numbers come from `03_Project_Report/Scripts/nozzle_geometry.py` (run it, don't retype). z = 0 is the injector-face plane (bottom of the part).

| Feature | Value |
| :--- | :--- |
| Gas path | barrel Ø51.96 → 30° cone → throat Ø30.00 → RS-25 bell → flat exit Ø112.93 |
| Key heights | barrel end 12.93 · throat **42.00** · end of real MCC (ε 5) 74.81 · exit / part height **120.00** |
| Wall | **conformal, constant 7.5 mm** (normal to the bore) = 2.0 inner skin + Ø3.5 channel + 2.0 outer skin |
| Ends | **flat exit face** at z = 120 (annulus Ø112.9 → Ø129.4); bottom flange Ø87 × 6 mm with 6 × Ø4.4 holes on Ø78 PCD |
| Outside | follows the gas path (max Ø129.4); sharp outer edge just after the throat (see §5.1, step 2) |
| **Cooling channels** | **8 × Ø3.5 mm teardrop (45° cap pointing +Z), one per 45°** |
| Channel path | normal offset **3.75 mm** from the bore; **constant helix angle β = 25°**; z = 8.73 → 112.17; total twist **100.7°**; length 127.7 mm |
| Ports | **16 × Ø3.5 radial**: 8 inlets at z = 8.73 (barrel, 0°), 8 outlets at z = 112.17 (100.7°) |
| Checks (script + independent check) | skins 2.00 / 2.00 mm at the circle, ≥ 1.72 mm at the teardrop tip; min rib at throat 10.86 mm; max wall angle 32.2°; max channel lean 39.9° from vertical |
| Print orientation | flange-down, zero supports (everything ≤ 40° from vertical) |
| Volume / mass | ≈ 227 cm³ / **≈ 288 g PETG** |
| Print time | **≈ 25–40 h** (0.2 mm / 0.08 mm) · ≈ 8–12 h (0.4 mm / 0.12 mm) — the slicer decides (gate G2) |

### Effort split

| Area | Share | Where |
| :--- | :--- | :--- |
| AM/printing: calibration (0.2 nozzle), DFAM, slicing, long print, metrology, channel test | ~70 % | §3–§6 of the report |
| RS-25 background + gas path (1-D isentropic: Mₑ = 3.18 at ε 5, 4.32 at ε 14.17; Rao contour) | ~30 % | §1–§2 |

### ❌ Out of scope

- The rest of the RS-25 nozzle (ε 14 → 69.5): huge print — §1 only.
- A collector-ring (manifold) version — describe it in §3 as "how a real engine feeds the channels", don't build it.
- Method-of-characteristics contour, cooling performance measurement, CFD, gas firing, metal AM.
- A second full-size print "to make it nicer". The small fallback exists only if the main print fails (§7).
- A leak-proof guarantee: **a leak is a valid result**.

### What goes where in this repo

| Path | What | Owner |
| :--- | :--- | :--- |
| `01_Filament_Calibration/` | calibration workbook (`.xlsx`, 0.2 mm nozzle), photos, post-print inspection log | P2 |
| `02_CAD_and_Slicing/CAD_SolidWorks/` | `05_RS25_Chamber_Helical.SLDPRT` | P1 |
| `02_CAD_and_Slicing/CAD_STEP/`, `Mesh_STL/` | `.STEP`, `.STL` (flange-down) | P1 |
| `02_CAD_and_Slicing/BambuStudio_3MF/` | H2D project + sliced plate (`.3mf`) | P3 |
| `03_Project_Report/Scripts/` | `nozzle_geometry.py` + its outputs in `out/` (`channel_xyz_Dt30.txt`, `profile_inner_Dt30.csv`), other helpers | P1 (geometry) / P4 |
| `03_Project_Report/LaTeX_Source/` | `main.tex`, `figures/`, final PDF | P4 + all |

### Git rules (unchanged)

`git pull --rebase` before you start, `git push` when you stop; one owner per file; short prefixed commits (`cad:`, `cal:`, `slicing:`, `report:`, `data:`); never commit build products; `main` must always build.

---

## 2. How it maps to the course program

| Course theme | Where we deliver it |
| :--- | :--- |
| FDM process, material conditioning, machine calibration | PETG drying + calibration for the **0.2 mm nozzle** on the H2D (P2, §4) |
| Design for AM (DFAM) | conformal wall, helical vs. axial channels, teardrop, ≤ 45° rule, rib/skin sizing (P1, §3) |
| Slicing and toolpath verification | 0.08 mm layers, wall loops around channels, no-support proof, port breakouts, time/mass (P3, §5) |
| Metrology and QC | throat/chamber/exit Ø, area error, flow/leak test on 8 channels (P4, §6) |
| Industrial AM applications | RS-25 milled channels vs. NASA printed GRCop chambers (P4, §1) |

---

## 3. Team of 4 — who owns what

| # | Person | Workstream | Owns | Report § | ≈ h |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **P1** | Gigi | **CAD & channel design** | `05_RS25_Chamber_Helical` `.SLDPRT` → `.STEP` + `.STL`; geometry script | §3 DFAM | 8.0 |
| **P2** | Fede | **Filament & calibration** | PETG drying + 0.2 mm calibration + Excel log | §4 | 5.5 |
| **P3** | Matte | **Slicing & printing** | `.3mf`, the long print + monitoring, post-processing, photos | §5 | 6.5 |
| **P4** | Anita | **RS-25 research, test, report** | sources, Rao-angle check, flow/leak test, measurements, PDF, peer statement | §1, §2, §6, integration | 6.0 |

≈ 26 h total. Log real hours.

---

## 4. The 7-day plan

**Hard gates:** **G1 — CAD frozen D3 18:00.** **G2 — slicer time known D3 20:00: if the 0.2 mm / 0.08 mm print is > 34 h, print on 0.4 mm / 0.12 mm (§7).** **G3 — print started D4 before 10:00.**

| Day | P1 — CAD | P2 — Calibration | P3 — Slicing / printing | P4 — RS-25 & report | Checkpoint |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **D1** Sat 5 | Run the script; inner profile + conformal wall + flat exit, revolve | Dry PETG; fit 0.2 mm hotend; H2D auto-calibration | Bambu Studio: H2D + 0.2 nozzle + PETG profile; wall loops, gap closing, support preview | Collect & verify sources (§8); find Rao's θn/θe graph | Names in §3, H2D booked |
| **D2** Sun 6 | Channel curve (XYZ import) + teardrop swept cut on 1 channel | Temperature tower + flow dynamics (0.2 nozzle) | Dry-run slice of the plain revolve on 0.2 and 0.4: time estimates | Draft §1 RS-25 + §2 gas path/contour; confirm θn/θe | 1 channel cut OK |
| **D3** Mon 7 | 16 ports + 8× circular pattern; section checks; export STEP/STL | Flow ratio + dimensional ring; hand values to P3 | **Slice the final STL: no support, 8 hollow channels, 16 open ports, time & mass** | Draft §3 with P1's screenshots | **G1 18:00 · G2 20:00** |
| **D4** Tue 8 | Section screenshots, CAD figure | Excel sheet 2 template | **Start print < 10:00**, watch first 30 min, check every ~2 h in lab hours; timelapse on | Draft §4 | Print running |
| **D5** Wed 9 | Help P4 | Inspection log | Print ends D5 (0.2 mm) or D4 night (0.4 mm); remove, clean ports, photos | Measurements as soon as the part is out | Part off the plate |
| **D6** Thu 10 | §3 final | §4 final | §5 final | **Channel test (8 channels) in the morning**, §6 results, integrate PDF | **Draft PDF 18:00** |
| **D7** Fri 11 | Proof-read | Peer-statement hours | Photos vs. report | Final PDF + `git push` | **Submitted** |
| *D8* Sat 12 | — | — | Fallback print if needed | Buffer | — |

---

## 5. How to do each workstream

### 5.1 P1 — CAD (~8 h)

**Step 0 — numbers (10 min).** `python3 03_Project_Report/Scripts/nozzle_geometry.py --out 03_Project_Report/Scripts/out` prints the key points and writes `profile_inner_Dt30.csv` (for checking only — never build a spline from it) and `channel_xyz_Dt30.txt`. Make the body parametric with SolidWorks **Equations / Global Variables**: `Rt = 15`, `Rc = Rt*sqr(3)`, `Lc = 2.8*Rt`, `Rup = 1.5*Rt`, `Rdn = 0.382*Rt`, `Rfil = Rt`, `Tw = 7.5`, `H = 120`.

**Step 1 — inner profile (≈ 1.5 h).** Front plane, origin = bottom centre (injector face), r horizontal, z vertical (= the nozzle axis). Build it from tangent entities, not a spline:

| Point | r [mm] | z [mm] | Segment to next point |
| :--- | :--- | :--- | :--- |
| A | 25.981 | 0.000 | vertical line (barrel) |
| B | 25.981 | 12.933 | tangent arc R15.0 (Rfil) |
| C | 23.971 | 20.433 | line at 30° (cone) |
| D | 18.014 | 30.750 | tangent arc R22.5 (Rup) |
| T (throat) | 15.000 | 42.000 | tangent arc R5.73 (Rdn) |
| N | 15.886 | 45.060 | **Conic, ρ = 0.5 (= parabola)** to E+, top vertex Q+ (42.492, 87.180) |
| E+ (construction end) | 63.160 | 135.000 | — (trimmed at z = 120 in step 2) |

The bell is drawn 15 mm longer than the part on purpose, so that its 7.5 mm offset also reaches z = 120 (step 2). Q+ is the intersection of the tangents at N (32.28° from the axis) and at E+ (23.37°): draw the two construction lines and use their intersection, so the conic stays parametric. Checks: throat Ø30.00; on the bell, r = 33.541 at z = 74.81 (end of the real MCC, ε 5) and r = 56.467 at z = 120 (Ø112.93).

**Step 2 — conformal wall, flat exit, flange (≈ 1 h).** Offset Entities 7.5 mm outward on the A→E+ chain. ⚠️ The downstream throat arc (R5.73) is smaller than the 7.5 mm offset, so its offset inverts: offset the chain **without** the T–N arc, then extend/trim the two neighbouring offsets until they meet (sharp outer edge at z ≈ 42–45, fine to print). Draw a **horizontal line at z = 120** and trim the inner bell and its offset there → **flat exit face** (inner Ø112.93, outer Ø129.4). Bottom at z = 0; flange r 33.48 → 43.5, z 0 → 6; revolve 360°; 6 × Ø4.4 holes on Ø78 PCD. Mass properties of the plain body (no channels) ≈ 237 cm³.

**Step 3 — one channel (≈ 2.5 h).** Insert → Curve → *Curve Through XYZ Points* → `channel_xyz_Dt30.txt` (36 points, mm, columns x y z with **z = nozzle axis**; first point (29.731, 0, 8.730), last (−10.615, 55.954, 112.172)). If your sketch axis is not the model Z axis, swap the columns or use a coordinate system. Plane normal to the curve at its start. Profile: Ø3.5 circle + 45° cap pointing +Z. **Swept Cut**, follow path. If the swept cut fails, use a plain Ø3.5 circle.

**Step 4 — ports + pattern (≈ 1 h).** Inlet: radial Ø3.5 hole from the outer surface at z = 8.73, angle 0°, into the channel start. Outlet: radial Ø3.5 at z = 112.17, angle 100.7° (the last point of the curve). **Circular Pattern** of swept cut + both ports: 8 × 45° about the nozzle axis — do not edit coordinates for the other channels.

**Step 5 — checks & export (≈ 2 h).** Section views at z = 10, 25, 42 (throat), 75, 110: inner and outer skin ≈ 2.0 mm (≈ 1.7 at the teardrop tip), channels never touching. Mass properties ≈ 227 cm³ (≈ 288 g PETG). Count 16 ports. Export `05_RS25_Chamber_Helical.STEP/.STL` (0.01 mm deviation); section screenshots for §3.

If θn/θe or any input changes: edit and re-run the script, update the sketch, re-import the XYZ curve (the channel curve is regenerated by the script, it is not parametric in SolidWorks).

### 5.2 P2 — Filament & calibration for the 0.2 mm nozzle (~5.5 h)

1. **Material:** PETG, dry 65 °C / 6–8 h (wet PETG through a 0.2 mm nozzle = bubbles, stringing, clogs). Part ≈ 288 g + brim/purge: **≥ 400 g on the spool, one spool for the whole print.**
2. **H2D auto-calibration** with the 0.2 hotend fitted.
3. **Temperature tower** (e.g. 240–260 °C, 5 tiers) with the 0.2 nozzle, score 1–5.
4. **Flow dynamics K** and **flow ratio** (two-pass) — new values, don't reuse 0.4 mm ones.
5. **Dimensional ring** Ø40 × Ø30 bore × 10 mm + 20 mm cube with a Ø3.5 hole: measure 3 heights × 3 angles → hole / contour compensation.
6. **Max volumetric speed** test for PETG on the 0.2 nozzle (drives print time and gate G2).
7. Log in `01_Filament_Calibration/PETG_Calibration_and_Inspection_Log.xlsx` (sheet 1 calibration, sheet 2 inspection). Hand-off to P3 on D3: temp, K, flow ratio, compensations, max volumetric speed. Also keep the 0.4 mm profile values ready (fallback).

### 5.3 P3 — Slicing & printing on the H2D (~6.5 h hands-on + 25–40 h printer)

| Setting | Value | Why |
| :--- | :--- | :--- |
| Nozzle / layer | 0.2 mm / 0.08 mm (fallback 0.4 / 0.12) | small steps in the channels (less roughness) |
| Line width | ≈ 0.22 mm (0.45 on 0.4 mm) | nozzle size |
| Wall loops | **5** (3 on 0.4 mm) | ≥ 1.1 mm of perimeters in the ≥ 1.7 mm skins |
| Infill | 25 % gyroid | wall interior |
| Top/bottom shells | ≥ 0.6 mm | flange and exit face |
| Supports | **none** | flange-down, everything ≤ 40° |
| Brim | 5 mm | long print, no lifting |
| Slice gap closing radius | default (≤ 0.05 mm) — don't raise it | keeps the 16 ports open |
| Seam | aligned, back | clean bore |
| Temps / K / flow / comp | P2 values | — |

1. **Preview = quality gate.** Line Type view, scrub z = 8.7 → 112.2: every layer shows **8 hollow channel rings with perimeters and no support**; at z ≈ 8.7 and ≈ 112.2 the 16 ports are open holes; no floating islands. Screenshot plate, one channel layer, one port layer.
2. **Record slicer time and mass → G2.** If > 34 h on 0.2 mm → re-slice on 0.4 mm / 0.12 mm.
3. **Print:** dry spool, clean plate, start before 10:00 D4, watch the first 30 min, check every ~2 h in lab hours; timelapse on.
4. **Post-process:** remove brim; clear any closed port with a 3.5 mm drill **by hand**; photos (full part, port rings, throat next to the caliper, flat exit face).

### 5.4 P4 — RS-25 research, channel test, metrology, report (~6 h)

**Rao-angle check (D1–D2):** in Huzel & Huang (or Sutton) read θn, θe for ε ≈ 69.5 at 80 % length and compare with 32.28° / 7.31°. Rao's original graphs use γ = 1.23 and Re/Rt axes. Report the values used.

**Channel test (D6 morning):** syringe ≥ 20 ml, coloured water. For each of the 8 inlets: push water → it must exit from the outlet rotated 100.7° (≈ 2 holes further round). Record PASS / PARTIAL / BLOCKED + seconds. Wrap in dry tissue and repeat: a wet patch = porosity leak (channel, position). Try the reverse direction once before declaring BLOCKED. Table: channel 1–8 × (flow, time, leak).

**Metrology:** throat Ø (3 angles), chamber Ø, exit Ø, height, mass. Throat PASS if 30.00 ± 0.20 mm; area error `(D_meas/D_nom)² − 1` ≤ 1.5 %.

**Report structure (≈ 8–9 pages):**

| § | Content | Pages |
| :--- | :--- | :--- |
| 1 | RS-25: milled + electroformed channels; NASA printed GRCop chambers; our question | 0.75 |
| 2 | Gas path & contour: CR 3, Lc 1.40 Dt, RS-25 Rao bell (ε 69.5) cut flat at ε 14.17, Mₑ = 3.18 at ε 5 and 4.32 at the exit (γ 1.4), assumptions, length difference vs. real MCC | 1.0 |
| 3 | DFAM: conformal wall, helical vs. axial channels (+~35 % h, ~3× Δp at β = 45°; milled vs. printed), teardrop, ≤ 45°, rib/skin sizing, manifold as real-engine option | 1.5 |
| 4 | PETG conditioning + 0.2 mm calibration table | 1.5 |
| 5 | Slicing: layers, walls, no-support proof, ports; time & mass; nozzle decision (G2) | 1.5 |
| 6 | Results: dimensions, 8-channel test table, photos | 1.5 |
| 7 | Conclusions | 0.5 |
| A/B | raw data / peer statement | 1.0 |

---

## 6. Targets (sanity values — produce your own numbers)

| Item | Target |
| :--- | :--- |
| Throat / chamber / end-of-MCC / exit Ø | 30.00 / 51.96 / 67.08 / 112.93 mm |
| Throat height / part height | 42.00 / 120.00 mm |
| Wall | 7.5 mm conformal; skins 2.0 / 2.0 mm (≥ 1.7 at teardrop tip) |
| Channels | 8 × Ø3.5 teardrop, β = 25°, twist 100.7°, min rib 10.86 mm |
| Ports | 16 × Ø3.5 at z 8.73 / 112.17, open in slicer and print |
| Mass / time | ≈ 288 g / ≈ 25–40 h (0.2 mm) or ≈ 8–12 h (0.4 mm) — slicer decides |
| Throat measured | 30.00 ± 0.20 mm |
| Channel test | 8 open, no outer leak (a leak = a documented result) |

---

## 7. If something goes wrong

| Problem | Fallback |
| :--- | :--- |
| **Slicer > 34 h on 0.2 mm (G2)** | Same STL on 0.4 mm / 0.12 mm / 3 walls (≈ 8–12 h). Report the roughness vs. time trade-off — it is a real DFAM result. |
| Helical swept cut fails by D3 14:00 | Axial channels like the real RS-25: `nozzle_geometry.py --beta 0 --out out` (same skins). Keep the helix in §3 as "designed". |
| Print fails mid-way | Small version: `nozzle_geometry.py --rt 7.5 --lc 2.0 --zstart 9 --height 60 --out out` (throat Ø15, 60 mm tall, exit Ø47.9, ≈ 77 g, ≈ 3–4 h on 0.4 mm; chamber lengthened to fit the ports — say so). Document the failed print in §6. |
| Printer not free for 36 h | Decide on D1: 0.4 mm nozzle from the start. |
| 0.2 mm nozzle clogs mid-print | Stop, cold pull; if it was early, restart on 0.4 / 0.12 (log it). |
| Channels leak / blocked | Document per channel — that is the DFAM finding. |
| No syringe | Compressed air + soapy water on the outside. |
| Report behind on D6 | Cut §2 to half a page — AM/DFAM stays. |

---

## 8. References to verify before citing

- L3Harris, *RS-25 Engine* spec sheet (area ratio 69:1, chamber pressure 2994 psia).
- Pizzarelli M. et al., *JPC 2012* (Sapienza) — SSME MCC: 390 channels, throat Ø261.75 mm, CR 3, ε 5.
- cryo-rocket.com, *Flow model §5.1 LTMCC geometry / §5.2 nozzle geometry* — SSME chamber length 15.222 in, ε 69.5, Rao bell (secondary source: cite carefully).
- Rao G.V.R., *Approximation of optimum thrust nozzle contours*, ARS Journal 30(6), 1960 — and his 1961 θn/θe graphs (digitised values from github.com/ravi4ram/Bell-Nozzle; check against a textbook).
- Sutton & Biblarz, *Rocket Propulsion Elements*; Huzel & Huang, *Modern Engineering for Design of Liquid-Propellant Rocket Engines*.
- NASA TM 1987 (NTRS 19870007469) — NARloy-Z liner, milled channels, electroformed closeout.
- Copper Development Association, *NASA Relies on Copper for Shuttle Engine* (390 channels, hourglass-shaped chamber).
- Petty D. et al., *Design of a GRCop-42 Regeneratively Cooled TCA*, NTRS 20230002374 (≤ 30° overhangs, CT inspection).
- Gradl P. et al., *GRCop-42 Development and Hot-fire Testing*, AIAA-2019-4228.
- IAC-22 *Integral Channel Nozzles and Heat Exchangers using AM* (LP-DED channels 2.54 mm, 1 mm walls, 30°).

---

## 9. Final checklist

- [ ] Part printed, 16 ports counted, labeled, photographed, kept for the demo
- [ ] 8 channels tested: flow + leak logged
- [ ] Throat/chamber/exit/height measured; area error computed
- [ ] Calibration sheet 1 + inspection sheet 2 with our own numbers
- [ ] SLDPRT/STEP/STL/3MF/Excel/script/figures committed
- [ ] Report: title page with 4 names + IDs, 7 sections + A/B, sources verified, contour assumptions stated
- [ ] Every report number traceable to a repo file
- [ ] Peer statement signed, hours real
- [ ] Everything pushed to `origin/main`
