# Manufacturing of an Aerospace Nozzle

FDM manufacturing, filament calibration and printability of a nozzle with **internal cooling
channels** — project for **Innovative Manufacturing** (1 CFU) · School of Mechanical Engineering,
Tongji University · four-person team · Academic year 2026–2027 · December 2026.

> **Status: blank scaffold.** This repository intentionally contains only the folder structure, the
> empty LaTeX report skeleton (abstract + chapter subdivision) and the team roadmap. All content —
> CAD, calibration workbook, slicing, print data, report text and figures — will be produced by the
> team from scratch.

**Project in one sentence:** print one bench-scale bell nozzle (Ø10 mm sonic throat) with six
internal cooling channels spiralling inside its 5 mm wall, after calibrating the PETG filament,
and prove with a water test whether the channels print open and leak-tight.

> **📋 Team plan:** [ROADMAP.md](ROADMAP.md) — scope, P1–P4 roles, the 7-day schedule, how-to steps,
> sanity targets, fallbacks and the final checklist. **Read it before starting.**

---

## Structure

| Path | Purpose |
| :--- | :--- |
| `01_Filament_Calibration/` | PETG conditioning + 4-step calibration workbook and post-print inspection log |
| `02_CAD_and_Slicing/CAD_SolidWorks/` | Parametric SolidWorks parts (`.SLDPRT`) |
| `02_CAD_and_Slicing/CAD_STEP/` | Neutral STEP exports (`.STEP`) |
| `02_CAD_and_Slicing/Mesh_STL/` | Print-ready tessellated meshes (`.STL`, flange-down orientation) |
| `02_CAD_and_Slicing/BambuStudio_3MF/` | Bambu Studio project and sliced plates (`.3mf`) |
| `03_Project_Report/LaTeX_Source/` | LaTeX report (`main.tex`) + `figures/` |
| `03_Project_Report/Scripts/` | Small scripts for calculations, data plots and report figures |
| `ROADMAP.md` | Team plan: scope, roles, 7-day schedule, how-to, targets, fallbacks, checklist |

Empty folders are kept in git with a `.gitkeep` placeholder and are filled as the work progresses.

## Build the report

```bash
cd 03_Project_Report/LaTeX_Source
latexmk -pdf main.tex     # or: pdflatex main.tex  (run twice so the table of contents fills in)
```

Build products are ignored by git. Before the first build, replace the four `Student N — ID 0000000`
placeholders in `main.tex` and set the report title.
