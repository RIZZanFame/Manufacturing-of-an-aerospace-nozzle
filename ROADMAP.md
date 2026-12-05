# Roadmap — Manufacturing of an Aerospace Nozzle

**Innovative Manufacturing (1 CFU) · four-person team · 7 days (5–12 Dec 2026)**

**Deliverables:** ① written report (~8–9 pages, weighted toward AM/printing), ② **one printed bell nozzle with internal cooling channels** as the physical demo, ③ peer contribution statement.

> **Scope in one sentence:** print one small parabolic-bell nozzle (Ø10 mm sonic throat) that has **six internal cooling channels spiralling inside its 5 mm wall**, after calibrating the PETG filament, and **prove with a water test whether the channels print open and leak-tight**.

> **How to use this file:** it is the team's single source of truth for *what* we build, *who* does what, *when* it must be done, and *how*. If a task is not on this page we don't do it — this is 1 CFU ≈ 25 h of work, i.e. **≈ 6 h per person total**.

---

## 0. First 30 minutes (start of D1)

1. `git clone https://github.com/RIZZanFame/Manufacturing-of-an-aerospace-nozzle.git`
2. Each person writes their name next to P1–P4 in §3 below and commits it.
3. Replace the four `Student N — ID 0000000` placeholders in `03_Project_Report/LaTeX_Source/main.tex`.
4. Book the printer slot for **D4 before 10:00** (shared lab printer — this is the biggest risk).
5. 10-minute sync: confirm the scope in §1, the roles, and the two hard gates in §4.

---

## 1. What we build (and what we deliberately skip)

### Why this is an "innovative manufacturing" project

A spiral cooling passage 2.5 mm inside a curved 5 mm wall cannot be made by turning or milling in one piece — only layered manufacturing can create it. That is the **design-for-AM (DFAM) question** we answer with a print: *can FDM/PETG produce an internal cooling passage that is open, dimensionally correct and leak-tight?* (The industrial reference is NASA's laser-powder-bed GRCop-84 chambers, which use the same idea in metal. Cite it only after you check a real NASA report — don't cite from memory.)

### The part: `04_Nozzle_C_Channeled`

| Feature | Value |
| :--- | :--- |
| Gas-path contour | parabolic bell, ε = 4.0 |
| Sonic throat / inlet bore | Ø10.00 mm / Ø30.00 mm |
| Wall | 5.00 mm at the inlet, constant Ø40 mm outer body |
| Mounting flange | Ø54.00 × 4.00 mm, 6 × Ø3.40 holes on Ø46.00 mm PCD |
| Total height | 38.75 mm (24.82 mm to throat-end + 13.93 mm bell) |
| **Cooling channels** | **6 × Ø2.2 mm teardrop, one per 60°** |
| Channel path | offset **2.5 mm** outward from the bore ⇒ **1.4 mm inner skin**, outer skin ≥ 1.4 mm |
| Channel extent | z = 6 → 34 mm (**60° gentle spiral**, slope 49–74° from horizontal ⇒ self-supporting) |
| Ports | **2 per channel, Ø2.2 mm** radial: 6 at z = 6 (bottom), 6 at z = 34 (top, rotated 60°) = **12 ports** |
| Print orientation | flange-down, 3 walls, zero supports |
| Expected print | ≈ 1 h 45 – 2 h, ≈ 12.5–13 g PETG (**read it from the slicer, don't trust this estimate**) |

### Effort split (this is what "printing focus" means)

| Area | Share | Where it shows up |
| :--- | :--- | :--- |
| AM/printing: calibration, DFAM rules, slicing, print, metrology, channel test | ~70 % | §4–§6 of the report |
| Gas-path sizing (1-D isentropic, why Ø10 throat) | ~30 % | §2 of the report, 1 page |

### ❌ Out of scope — do not start these

- Printing a comparison set of plain nozzles for print-time comparison.
- A full-size reference De Laval nozzle (13 h print).
- A vacuum snap adapter, cooling performance measurement, CFD/conjugate heat transfer, metal AM.
- A second print iteration "to make it nicer". One part, one go, test what comes out.
- A leak-proof guarantee: **a leak is a valid result**, not a failure of the project.

### What goes where in this repo

| Path | What we put there | Owner |
| :--- | :--- | :--- |
| `01_Filament_Calibration/` | calibration workbook (`.xlsx`), temperature-tower photos, post-print inspection log | P2 |
| `02_CAD_and_Slicing/CAD_SolidWorks/` | SolidWorks parts (`.SLDPRT`), optional drawings | P1 |
| `02_CAD_and_Slicing/CAD_STEP/` | neutral STEP exports (`.STEP`) | P1 |
| `02_CAD_and_Slicing/Mesh_STL/` | print-ready meshes (`.STL`, flange-down orientation) | P1 |
| `02_CAD_and_Slicing/BambuStudio_3MF/` | Bambu Studio project and sliced plate (`.3mf`) | P3 |
| `03_Project_Report/LaTeX_Source/` | `main.tex` (skeleton already here), `figures/`, final report PDF | P4 + all |
| `03_Project_Report/Scripts/` | small Python/Excel helpers for calculations, plots and report figures | P4 |
| `ROADMAP.md` | this plan | all |

### How we work with git (one writer per file, always push)

- Clone once; then **`git pull --rebase` before you start and `git push` when you stop**. If a push is rejected, `git pull --rebase` again and push.
- Each of us owns a folder/workstream (§3) and commits **only our own files**. Other people's files: comment in the chat/issue, don't edit.
- Small commits with a short prefix: `cad: add bell revolve`, `cal: temperature tower results`, `slicing: 3-wall profile`, `report: §4 draft`, `data: channel test log`.
- Never commit build products: LaTeX aux files, SolidWorks lock files, Bambu Studio temp files — the `.gitignore` already covers them. The compiled report `main.pdf` is ignored too; at submission either `git add -f` it or remove that line from `.gitignore`.
- `main` must always open and build (`latexmk -pdf main.tex`). If you break it, fix it before you sleep.

---

## 2. How it maps to the course program

| Course theme (adjust to the professor's syllabus) | Where we deliver it |
| :--- | :--- |
| FDM process, material conditioning, machine calibration | 4-step PETG calibration + Excel log (P2, report §4) |
| Design for additive manufacturing (DFAM) | the 5 mm wall / 1.4 mm skins / teardrop / self-support study (P1, §3) |
| Slicing strategy and toolpath verification | 3-wall sealing, no-support proof, port breakouts, preview evidence (P3, §5) |
| Metrology and quality control | caliper throat check + area error, channel flow/leak test (P4, §6) |
| Industrial AM applications | NASA GRCop-84 internal cooling channels as the motivation (P4, §1) |

---

## 3. Team of 4 — who owns what

| # | Person | Workstream | Owns | Report section | ≈ h |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **P1** | ____________ | **CAD & channel design** | `04_Nozzle_C_Channeled` `.SLDPRT` → `.STEP` + `.STL` | §3 DFAM | 7.0 |
| **P2** | ____________ | **Filament & calibration** | PETG drying + 4-step calibration + Excel log | §4 Calibration | 5.5 |
| **P3** | ____________ | **Slicing & printing** | `.3mf`, the print, post-processing, photos | §5 Slicing/printing | 6.0 |
| **P4** | ____________ | **Channel test, metrology, report** | flow/leak test, measurements, PDF, peer statement | §1, §2, §6, integration | 6.0 |

**Everybody:** writes their own section draft, joins the daily 10-min sync, signs the peer statement with real hours.

---

## 4. The 7-day plan

The two hard dependencies are: **CAD frozen on D3 18:00** and **print started on D4 before 10:00**.

| Day | P1 — CAD / channels | P2 — Calibration | P3 — Slicing / printing | P4 — Test & report | End-of-day checkpoint |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **D1** Sat 5 | 45-min kickoff (all): confirm scope, book printer for D4. Start the plain bell revolve | Filament check (dry if opened) + printer auto-calibration | Set up Bambu Studio: P2S + PETG profile, find "Close holes", "Walls", support preview | Report skeleton (already in repo) + figures folder; list the NASA/AM references to verify | Roles accepted, printer slot booked, names in this file |
| **D2** Sun 6 | Offset surface + XYZ channel path table; sanity-check 1.4 mm skins | Temperature tower (245–265 °C, 5 tiers) scored 1–5 | Dry-run the plate; write down the settings table | Draft §1 motivation + §2 gas-path theory | Tower results in Excel sheet 1 |
| **D3** Mon 7 | Teardrop swept cut + 12 port holes + 6× circular pattern; export STEP/STL | Flow dynamics K + flow ratio + dimensional cube with Ø10 bore | Slice: verify **no support, channels hollow, ports open, 3 walls**; record time/mass | Draft §3 DFAM (channel rules + section screenshots) | **CAD FROZEN 18:00**; slicing done |
| **D4** Tue 8 | Section screenshots for the report | Hand 5 calibrated numbers to P3; prepare Excel sheet 2 | **Start print before 10:00**, first-layer check at 10 min | Draft §4 calibration | Print started, first layer OK |
| **D5** Wed 9 | Help P4 read the CAD figure | Add calibration results to sheet 2 | Post-process (brim, throat brush, clear ports by hand-drilling only if closed), photos | **Channel water/leak test on all 6 channels**, caliper measurements, log every result | Every channel tested PASS/LEAK; results logged |
| **D6** Thu 10 | §3 final | §4 final | §5 final (settings + preview + time/mass) | §6 results, integrate PDF, references checked | **Full draft PDF 18:00** |
| **D7** Fri 11 | Read the PDF, list errors | Peer statement hours | Check photos match the report | Final PDF + peer statement + `git push` | **Submitted** |
| *D8* Sat 12 | — | — | — | Buffer, only if something broke | — |

*If the briefing arrives on Monday, shift everything +2 days and merge D6/D7.*

---

## 5. How to do each workstream

### 5.1 P1 — CAD: plain bell nozzle first, then the channels (~7 h)

**Step 1 — the base solid (≈1.5 h).** Draw one closed half-section on the Front plane and revolve 360° about the vertical axis. Origin = bottom centre of the flange; r = radius, z = height:

```
(0,0) → (15,0) → (15,6) → (5,23.32) → (5,24.82) → [bell, see below] → (20,38.75) → (20,4) → (27,4) → (27,0) → close
```

- `(15,0) → (15,6)`: Ø30 inlet + 2 mm straight section.
- `(15,6) → (5,23.32)`: 30° convergent (`tan30° · 17.32 = 10`).
- `(5,23.32) → (5,24.82)`: 1.5 mm throat land.
- Bell: `r(x) = 5 + 0.57735·x − 0.015681·x²`, x = 0 at the throat → 13.93; end point `(10, 38.75)`. Use **Equation Driven Curve** (or ~10 points + smooth spline); the exit radius must measure 10.00.
- Flange Ø54×4 at the bottom; outer body constant Ø40 from z = 4 to the top; add 6 × Ø3.4 holes on Ø46 PCD.

**Step 2 — the channel path (≈2 h).** Each channel follows the bore contour at a 2.5 mm offset, spiralling 60° while rising 28 mm:

```python
import math
def r_bore(z):
    if z <= 6:      return 15.0
    if z <= 23.32:  return 15.0 - (10.0/17.32)*(z-6)
    if z <= 24.82:  return 5.0
    x = z - 24.82
    return 5.0 + 0.57735*x - 0.015681*x*x

for z in range(6, 35, 2):           # 15 points, z = 6 … 34
    R = r_bore(z) + 2.5             # channel centreline
    a = math.radians(60.0*(z-6)/28) # 60° spiral
    print(f"{R*math.cos(a):.3f},{R*math.sin(a):.3f},{z}")
```

In SolidWorks: sketch the inner gas-path contour, **Offset Entities 2.5 mm**, revolve as a **surface**; then **Insert → Curve → Curve through XYZ Points** with the script output (or paste the 15 values by hand). The script must produce exactly: `17.500,0.000,6` · `12.309,3.797,14` · `8.155,4.708,20` · `6.278,7.873,30` · `5.739,9.941,34`.

**Step 3 — swept cut (≈2 h).**
1. Plane normal to the curve at its start point (`Reference Geometry → Plane`, point + curve).
2. Sketch the profile: **Ø2.2 circle + a 45° pointed cap**, cap pointing along the local "up" (projection of +Z). If the cap is hard to orient, use a plain Ø2.2 circle and rely on the 49–74° slope; the slicer preview decides.
3. **Swept Cut** along the path — solid profile, follow path. It must cut inside the 5 mm wall without touching the bore.
4. **Ports:** 2 × Ø2.2 radial through-holes per channel — one at z = 6, one at z = 34, from the Ø40 outer surface into the channel (Hole Wizard placed on the outer face is easiest; 1.4 mm and 7.4 mm long).
5. **Circular Pattern:** select the swept cut + both port cuts → **6 instances, 60°, axis = the nozzle axis**.

**Step 4 — checks (≈1.5 h).**
1. Section view at z = 6, 13, 20, 27, 34: inner skin must be **1.40 mm** everywhere, outer skin ≥ 1.4 mm, no channel breaking into the bore or the flange holes.
2. Mass properties: volume ≈ **18.4 cm³** (19.19 − ≈0.83 cm³ removed by 6 channels), height 38.75 mm.
3. Count ports on the outer surface: **6 near the flange + 6 near the exit, offset 60°**.
4. Export `.STEP` + `.STL` (fine, 0.1–0.2 mm) as `04_Nozzle_C_Channeled.*` into `02_CAD_and_Slicing/`; screenshot the section views for §3.

### 5.2 P2 — Filament & calibration (~1.5 h hands-on + ~2 h printer)

Four steps — every one of them protects the 1.4 mm channel skins:

1. **Material:** Bambu PETG Basic. Opened spool → dry 65 °C / 4 h (8 h if stringy). Wet PETG = bubbles and stringing = porous channel walls. Log the drying.
2. **Printer auto-calibration** (15 min): bed mesh 70 °C, input shaping, nozzle offset.
3. **Temp tower:** 245/250/255/260/265 °C, score 1–5 (finish, stringing, layer bond). *Reference:* 255 °C, first layer 260 °C.
4. **Pressure advance K:** manual line test, pass 1 & 2. *Reference:* K = 0.036, retraction 0.8 mm.
5. **Flow ratio:** two-pass from 0.950. *Reference:* 0.9405 — never above ~0.95 (over-extrusion bulges inward).
6. **Dimensional cube** (20 mm, Ø10 through-bore): measure outer X/Y and bore at 3 heights × 3 angles. *Rules:* contour comp = −(outer deviation)/2 ≈ −0.02 mm; hole comp = +(nominal − measured)/2 ≈ +0.04 mm.
7. **Log** it in `01_Filament_Calibration/PETG_Calibration_and_Inspection_Log.xlsx` (create the workbook); sheet 1 = calibration, sheet 2 = post-print inspection. This sheet is §4 of the report.
8. **Hand-off to P3:** nozzle temp, K, flow ratio, hole comp, contour comp — plus "use **3 walls**", which is the sealing margin for the channels.

### 5.3 P3 — Slicing & printing (~2 h hands-on + ~2 h printer)

1. **Plate:** the single channeled nozzle, flange-down, no rotation; one plate, one print.
2. **Process** (start from "0.12 mm High Quality", then):

   | Setting | Value | Why |
   | :--- | :--- | :--- |
   | Layer height | 0.12 mm | surface quality vs. time |
   | Walls | **3** (not 2) | seals the 1.4 mm skins around every channel |
   | Infill | 15 % gyroid | no layer-crossing, quiet tall print |
   | Supports / brim | none / auto | flange-down, everything ≤ 30° |
   | **Close holes** | **0 mm** | otherwise the slicer may fill the 12 × Ø2.2 ports |
   | Wall order | inner/outer | outer bore wall supported by the inner |
   | Outer wall speed / accel | 60 mm/s / 2000 mm/s² | no ringing on the flow surface |
   | Line widths | outer 0.42 / inner 0.45 / first 0.50 mm | sharp contour, dense seams |
   | Seam | aligned + contour scarf 155° | hides the Z-seam on the bore |
   | Resolution / elephant foot | 0.012 / 0.15 mm | smooth circles, no flange flare |
   | X-Y hole / contour comp | P2 values (≈ +0.04 / −0.02) | throat to Ø10.00, ports to size |
   | Filament temp / bed | P2 result (≈ 255 °C / 70 °C) | — |
   | Cooling | 30–60 %, min layer 12 s | PETG needs layer bonding |

3. **Preview = the quality gate (do not skip).** In *Line Type* view, scrub z = 6 → 34: each channel must appear as a **hollow ring of 3 perimeters with NO blue support inside**; at z = 6 and z = 34 the Ø2.2 **ports must be visible as open holes on the Ø40 surface**; no floating islands anywhere. Screenshot the plate, one channel layer, and one port layer for §5. If the slicer puts support inside the channels → change the design (straighter channel / teardrop), don't "print and see".
4. **Save** `02_CAD_and_Slicing/BambuStudio_3MF/04_Nozzle_C_Channeled.3mf` and record slicer time + mass.
5. **Print:** dry spool, clean PEI, start, check first layer at 10 min, then glance every ~30 min.
6. **Post-process (minimal):** remove brim, nylon-brush the throat land only, clear any closed port with a 2 mm drill **by hand** (count them: 12), label the part, photos (full part, both port rings, throat close-up next to the caliper).

### 5.4 P4 — Channel test, metrology, report (~6 h)

**Channel integrity test (core result — do it on D5, dry the part after):**
1. Syringe (≥ 20 ml) + water with a drop of food colouring; a little blue-tack or your thumb seals the port.
2. For each of the 6 bottom ports: push water in → it must exit from the **top port 60° rotated**, as a clear stream, within a few seconds. Record: **PASS / PARTIAL / BLOCKED + seconds**.
3. Wrap the part in dry tissue and repeat: **any wet patch on the outer surface = porosity leak** — record which channel and where.
4. Repeat all 6 channels; if a channel is blocked, try the reverse direction once before declaring BLOCKED.
5. Dry the part, photograph ports and the test setup. One table: channel 1–6 × (flow PASS, time, leak y/n).

**Metrology:** caliper throat Ø (3 angles × 3 heights), exit Ø, flange Ø, height, mass. Throat PASS if 10.00 ± 0.15 mm; area error `ΔA*/A* = (D_meas/D_nom)² − 1` ≤ 1 %. Log in Excel sheet 2.

**Report** — the skeleton is already in `03_Project_Report/LaTeX_Source/main.tex`; fill each section (≈8–9 pages, 11 pt, 25 mm margins, title page with 4 names + IDs):

| § | Content | Figures | Pages |
| :--- | :--- | :--- | :--- |
| 1 | Motivation: why internal cooling channels, why AM-only, NASA parallel, project scope | concept sketch | 0.75 |
| 2 | Gas-path sizing: 1-D isentropic, Ø10 throat at 4 bar, ε = 4 → Mₑ = 2.94; print orientation | area–Mach + section | 1.0 |
| 3 | DFAM: 5 mm wall, teardrop, 2.5 mm offset → 1.4 mm skins, 60° spiral ≥ 49°, 12 ports; DFAM rules table | CAD section screenshots | 1.5 |
| 4 | PETG conditioning + 4-step calibration table | temp tower / calibration photo | 1.5 |
| 5 | Slicing: 3 walls, Close-holes = 0, no-support evidence, ports; time & mass | plate + channel layer + port layer | 1.5 |
| 6 | Results: dimensions, channel test table (6 channels), photos | printed part + test photos | 1.5 |
| 7 | Conclusions: can FDM do it? which DFAM rules were decisive | — | 0.5 |
| A | Raw data: calibration readings, measurements, channel test log | — | 0.75 |
| B | Peer contribution statement | — | 0.25 |

**Peer contribution statement (½ page, signed):**

| Name | Workstream | Tasks actually done | ≈ h | Contribution % |
| :--- | :--- | :--- | :--- | :--- |
| | | | | |
| **Total** | | | **~24.5 h** | **100 %** |

**Submission:** commit the final PDF (or `git add -f` it) + push; keep the printed part for the demo.

---

## 6. Design & process targets (sanity values — produce your own numbers)

| Item | Target |
| :--- | :--- |
| Channel Ø / count / spacing | Ø2.2 mm teardrop × 6, 60° apart |
| Offset from bore / inner skin | 2.5 mm centreline → **1.40 mm** skin (measure in section view) |
| Outer skin | ≥ 1.4 mm (grows to 7–11 mm towards the exit) |
| Channel slope from horizontal | 49–74° (60° spiral over 28 mm) — self-supporting |
| Ports | 12 × Ø2.2 mm, open in the slicer and in the print |
| Nozzle / first-layer temp | 255 °C / 260 °C |
| Pressure advance K / retraction | 0.036 / 0.8 mm |
| Flow ratio | 0.9405 |
| X-Y hole / contour comp | +0.04 / −0.02 mm |
| Walls / fill / layer | 3 / 15 % gyroid / 0.12 mm |
| Print time & mass | read from the slicer (~1 h 45 – 2 h, ~12.5–13 g) |
| Measured throat | 10.00 ± 0.15 mm (area error ≤ 1 %) |
| Channel test | all 6 open, no outer-surface leak (a leak = a result, document it) |

---

## 7. If something goes wrong (decide now, not at 23:00)

| Problem | Fallback |
| :--- | :--- |
| Channel CAD not done by D3 18:00 | **Straight channels:** 6 × Ø2.2 axial holes at r = 17.5, from z = 0 through the top face (Extruded Cut + Circular Pattern, ~15 min). Still internal cooling, prints reliably; report documents the simplification honestly. |
| Swept cut fails / self-intersects | Same straight-channel fallback; keep the spiral in the report as "designed, not manufactured". |
| Print fails (spaghetti / bed adhesion) | Reslice with brim + 50 % first-layer speed + IPA-cleaned plate. If it fails twice, print the plain bell nozzle (base solid, ~80 min) for the demo and document the failed print in §6 — a failed print is evidence, not a defeat. |
| Channels leak in the water test | Document per channel — that is exactly the DFAM finding. Discuss porosity vs. wall loops, flow ratio, teardrop roof, drying. Do not hide it. |
| No syringe available | Compressed air + soapy water on the outer surface (bubble leak test) or air + tissue strip; same logging. |
| Printer unavailable / broken | CAD + slicing + calibration + literature comparison only; state the deviation clearly in §6. |
| Report behind on D6 | Cut §2 to half a page and §5 to one table — the AM/DFAM part must stay. |
| The professor wants a plain-nozzle comparison | Out of scope here; it would need extra plain nozzles modelled + ~4 h of printing. Decide with the professor first, don't do it silently. |

---

## 8. Final checklist (tick before upload)

- [ ] Channeled nozzle printed, ports counted (12), labeled, photographed, kept for the demo
- [ ] All 6 channels tested: flow PASS/FAIL + leak observation logged (water or air)
- [ ] Throat/exit/flange/height measured; area error computed
- [ ] Calibration sheet 1 + print log sheet 2 filled with **our own** numbers
- [ ] SLDPRT/STEP/STL/3MF/Excel/figures committed to this repo
- [ ] Report PDF: title page with 4 names + IDs, 7 sections + appendix A/B, 5–6 figures, references verified
- [ ] Every report number traceable to a file in the repo
- [ ] Peer contribution statement signed by all four, hours real
- [ ] Everything pushed to `origin/main`; package uploaded if the course platform requires it
