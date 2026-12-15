# RS-25 nozzle with blue cooling channels

Open [RS25_H2D.3mf](RS25_H2D.3mf) to edit the colours or slice again. [RS25_H2D.gcode.3mf](RS25_H2D.gcode.3mf) contains the plate exported from Bambu Studio 02.09.02.62 for the H2D with two standard 0.4 mm nozzles and a textured PEI plate.

| Filament | H2D nozzle | Material and use | Estimated mass |
| --- | --- | --- | ---: |
| 1 | Left | Bambu PETG Translucent, clear body and flange | 284.19 g |
| 2 | Right | Bambu PETG HF, dark blue channel walls and ports | 38.32 g |

Studio estimates **28 h 36 min** and **322.51 g** including the prime tower. Check the actual spools and nozzle types against the [filament grouping](screenshots/02_extruders.png) before printing. The pale body colour in Studio represents clear filament.

The [original STL](../../Mesh_STL/05_RS25_Chamber_Helical.STL) sits flange down. The project uses the 0.12 mm Fine preset with a 0.20 mm first layer, three wall loops, 100% infill and no supports. Solid infill avoids a visible sparse lattice behind the channels. The maximum paint depth is set to 0.9 mm. Blue follows the internal surfaces of all eight passages out to the ports. The central bore and six flange holes retain the body colour.

![Single layer through the bell with eight blue rings](screenshots/05_channel_walls.png)

The exported toolpaths contain eight separated groups of blue extrusion around the nozzle on each of layers 54–954 out of 999. In Preview, use the single-layer toggle and inspect [layer 323 at the throat](screenshots/06_throat.png) and [layer 746 in the bell](screenshots/04_bell.png). The ghosted geometry shows the rest of the model. Actual visibility through the printed PETG, flow and leak tightness still need a physical test.

[Prepare view](screenshots/01_prepare.png) · [Helical channels during slicing](screenshots/03_slicing.png) · [Studio estimate](screenshots/07_summary.png)
