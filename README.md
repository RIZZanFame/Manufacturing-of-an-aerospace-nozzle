# Manufacturing of an Aerospace Nozzle

[![Course](https://img.shields.io/badge/course-Innovative%20Manufacturing%20%C2%B7%201%20CFU-1f6feb)](ROADMAP.md)
[![Schedule](https://img.shields.io/badge/schedule-5%E2%80%9312%20December%202026-blue)](ROADMAP.md#4-the-7-day-plan)
[![Toolchain](https://img.shields.io/badge/toolchain-SolidWorks%20%C2%B7%20Bambu%20Studio%20%C2%B7%20LaTeX-e16737)](#reproducing-the-report)
[![last commit](https://img.shields.io/github/last-commit/RIZZanFame/Manufacturing-of-an-aerospace-nozzle?logo=github)](https://github.com/RIZZanFame/Manufacturing-of-an-aerospace-nozzle/commits/main)

**FDM manufacturing, filament calibration and printability of a nozzle with internal cooling
channels.**

Course project for Innovative Manufacturing (1 CFU) · School of Mechanical Engineering, Tongji
University · four-person team · academic year 2026–2027 · December 2026.

> **Status, 5 December 2026.** The repository holds the project plan, the folder structure and
> the LaTeX report skeleton. CAD models, calibration data, slicing files and the report itself
> are produced during the project window (5–12 December 2026) and are added as each work package
> is completed.

---

## Abstract

Coolant channels that follow the contour of a nozzle wall are a classic case for additive
manufacturing: conventional manufacturing needs multi-piece construction or special processes to
produce them, whereas a layer-based process builds the passage and the part together. This
project transfers the idea to a bench-scale polymer component and asks whether fused deposition
modelling (FDM) in PETG can produce an internal cooling passage that is open, dimensionally
accurate and leak-tight. After calibrating the filament, the team prints a scaled replica of the
RS-25 main combustion chamber and the first part of its bell, with eight helical cooling channels
embedded in a conformal wall, inspects the printed dimensions and runs a water
flow-and-leak test on every channel. A channel that prints closed or leaks is reported as a result
in its own right, because the purpose of the work is to establish which design rules for additive
manufacturing decide the outcome.

## Background

Liquid-rocket-engine combustion chambers operate at high heat flux and rely on a copper-alloy
liner with a series of integral coolant channels. NASA manufactures GRCop-84 and GRCop-42
chambers of this kind by laser-based additive manufacturing and has hot-fired them [1]; the design
and process chain of such chambers is reviewed in [2], and the student team DARE at TU Delft has
applied the same principle to an engine printed in Inconel 718 with 84 cooling channels in the
chamber wall [3]. The spiral layout has a thermal rationale of its own: a local hot streak in the
gas stream crosses many channels instead of overheating a single axial one [4], and
spiral-channel regenerative cooling is increasingly applied in liquid rocket engines [5]. The
present project reproduces this class of internal feature at bench scale, in polymer, with a
desktop material-extrusion process, the process family defined in ISO/ASTM 52900 [6] that this
repository refers to by the established abbreviation FDM. The design follows the practice of
design for additive manufacturing (DFAM) [7]: features are sized to the capabilities of the print
process rather than to the limits of a cutting tool.

## Objectives and deliverables

The project answers one question: *can FDM in PETG produce an internal cooling passage that is
open, dimensionally accurate and leak-tight?* It produces three deliverables.

| # | Deliverable | Stored in |
| :--- | :--- | :--- |
| 1 | Written report, about 8–9 pages, weighted towards additive manufacturing and printing | `03_Project_Report/LaTeX_Source/` |
| 2 | One printed RS-25-style thrust chamber with internal helical cooling channels, kept as the physical demonstration | `02_CAD_and_Slicing/` |
| 3 | Peer contribution statement with the hours actually worked, signed by all four members | Appendix B of the report |

## Scope

**In scope**

- filament conditioning and four-step process calibration;
- parametric CAD of the nozzle and its internal channels;
- slicing strategy and toolpath verification;
- print, dimensional inspection and channel flow and leak testing.

**Out of scope**

- cooling performance measurement and computational fluid dynamics;
- metal additive manufacturing and a full-size reference nozzle;
- comparison prints of plain nozzles and a second print iteration.

## Part and process

The geometry follows the proportions of the NASA RS-25 main combustion chamber (contraction ratio 3,
chamber length 1.40 throat diameters, area ratio 5 at the end of the chamber) and continues along
the engine's Rao bell to a flat exit. All values come from `03_Project_Report/Scripts/nozzle_geometry.py`;
sources and assumptions are listed in [ROADMAP.md](ROADMAP.md#1-what-we-build). Final values are
confirmed when the CAD is frozen.

| Item | Specification |
| :--- | :--- |
| Gas path | RS-25-proportioned chamber (Ø51.96 mm, contraction ratio 3) → throat Ø30.00 mm → 80 % Rao bell of the full engine (ε 69.5) cut flat at Ø112.93 mm (ε 14.17); one-dimensional isentropic relations [8] |
| Cooling channels | Eight Ø3.5 mm teardrop channels, constant 25° helix, 100.7° twist, with sixteen radial ports |
| Structure | Conformal 7.5 mm wall (2.0 mm skins), height 120 mm, flange Ø87 × 6 mm, ≈ 288 g |
| Material | PETG |
| Build orientation | Flange on the build plate, no supports |
| Slicing (planned) | Bambu Lab H2D, 0.2 mm nozzle, 0.08 mm layers, five walls, 25 % gyroid infill (0.4 mm / 0.12 mm fallback) |

## Method

Four work packages run in parallel over seven days and converge on a single print and a single
test.

| WP | Work package | Main outputs | Owner |
| :--- | :--- | :--- | :--- |
| 1 | Filament conditioning and calibration | Drying record, temperature tower, pressure-advance and flow-ratio calibration, dimensional test cube, process parameters handed over to slicing | P2 |
| 2 | CAD and channel design | Parametric SolidWorks model, STEP and STL exports, section checks of the wall around each channel | P1 |
| 3 | Slicing and printing | Bambu Studio project and sliced plate, toolpath verification, printed part, photographs | P3 |
| 4 | Channel test, metrology and reporting | Flow and leak test on all eight channels, dimensional inspection, report, peer contribution statement | P4 |

## Team

| Role | Name | Workstream | Report sections |
| :--- | :--- | :--- | :--- |
| P1 | Gigi | CAD and channel design | §3 |
| P2 | Fede | Filament and calibration | §4 |
| P3 | Matte | Slicing and printing | §5 |
| P4 | Anita | Channel test, metrology, report | §1, §2, §6, integration |

All four members draft their own sections, attend the daily ten-minute sync and sign the peer
contribution statement with the hours they actually worked.

## Repository structure

| Path | Content |
| :--- | :--- |
| `01_Filament_Calibration/` | PETG conditioning record, four-step calibration workbook, post-print inspection log |
| `02_CAD_and_Slicing/CAD_SolidWorks/` | Parametric SolidWorks parts (`.SLDPRT`) |
| `02_CAD_and_Slicing/CAD_STEP/` | Neutral STEP exports (`.STEP`) |
| `02_CAD_and_Slicing/Mesh_STL/` | Print-ready meshes (`.STL`, flange-down orientation) |
| `02_CAD_and_Slicing/BambuStudio_3MF/` | Bambu Studio project and sliced plates (`.3mf`) |
| `03_Project_Report/LaTeX_Source/` | Report source (`main.tex`) and `figures/` |
| `03_Project_Report/Scripts/` | Scripts for calculations, data plots and report figures |
| `ROADMAP.md` | Project plan: scope, roles, schedule, work instructions, targets, fallbacks, checklist |

Empty folders are versioned through a `.gitkeep` placeholder until their contents are produced.

## Reproducing the report

The report is compiled with pdfLaTeX. The build was last checked with TeX Live 2026 (pdfTeX
1.40.29, latexmk 4.88).

```bash
cd 03_Project_Report/LaTeX_Source
latexmk -pdf main.tex     # or: pdflatex main.tex, run twice so the table of contents fills in
```

Build products, including the compiled `main.pdf`, are ignored by git. Before the first build,
replace the four `Student N --- ID 0000000` placeholders in `main.tex`. Before submission, either
add the compiled report with `git add -f` or remove the `main.pdf` rule from `.gitignore`.

## Project plan and workflow

[ROADMAP.md](ROADMAP.md) is the single source of truth for scope, roles, the seven-day schedule,
work instructions, design and process targets, fallbacks and the final checklist.

- Each member owns one folder or workstream and commits only their own files.
- Run `git pull --rebase` before starting work and `git push` when stopping; if a push is
  rejected, repeat the pull and push again.
- Commit messages carry a short prefix: `cad:`, `cal:`, `slicing:`, `report:`, `data:`.
- `main` must always build.

## References

[1] P. R. Gradl, C. Protz, D. L. Ellis and S. Greene, "Progress in additively manufactured
copper-alloy GRCop-84, GRCop-42, and bimetallic combustion chambers for liquid rocket engines," in
*Proc. 70th Int. Astronautical Congress (IAC)*, Washington, DC, USA, 21–25 Oct. 2019. NASA NTRS
20190033381. [Online]. Available: <https://ntrs.nasa.gov/citations/20190033381>

[2] F. Kerstens, A. Cervone and P. Gradl, "End to end process evaluation for additively
manufactured liquid rocket engine thrust chambers," *Acta Astronautica*, vol. 182, pp. 454–465,
2021, doi: 10.1016/j.actaastro.2021.02.034.

[3] Delft Aerospace Rocket Engineering, "Project Sparrow," TU Delft. [Online]. Available:
<https://dare.tudelft.nl/projects/sparrow> (accessed Dec. 5, 2026).

[4] R. A. Hewitt, "Nozzle with spiral internal cooling channels," U.S. Patent 6,802,179 B2,
Oct. 12, 2004.

[5] J. Lv, G. Du, P. Jin and R. Li, "Heat transfer analysis and structural optimization for spiral
channel regenerative cooling thrust chamber," *International Journal of Aerospace Engineering*,
vol. 2023, Art. no. 8628107, 2023, doi: 10.1155/2023/8628107.

[6] ISO/ASTM 52900:2021, *Additive manufacturing — General principles — Fundamentals and
vocabulary*. Geneva, Switzerland: International Organization for Standardization, 2021.

[7] I. Gibson, D. Rosen, B. Stucker and M. Khorasani, *Additive Manufacturing Technologies*, 3rd
ed. Cham, Switzerland: Springer, 2021, doi: 10.1007/978-3-030-56127-7.

[8] G. P. Sutton and O. Biblarz, *Rocket Propulsion Elements*, 9th ed. Hoboken, NJ, USA: Wiley,
2017.
