# V4 reinforced cradle for angular M-format motor

V3 fit was established against the rounded LDraw PF M reference, not the angular CaDA motor. An independent conservative 48×24×24mm rectangular-shell test exposed minor interference with the original bottom slats. V4 fixes this without moving the output axis or changing the stock rear drivetrain.

- Source: [OpenSCAD](motor-cradle-v4.scad); [CGAL STL, mm](motor-cradle-v4-mm.stl); [Blender exact mesh](motor-cradle-v4.blend); [topology](v4-topology.json); [static fit with pins and strap paths](v4-final-fit.json).
- Original four pins and Ø8/Ø5 reinforcement ears retained. Lower slats 1.3mm while preserving overlap with uprights; move strap slots to Y±13.3mm and extend through inner rail edge to avoid pinching the band.
- Finished print envelope 54.5×47.7×15.7mm. Global origin for normalized STL (-92.935, -28.2, 6.2) mm. Output face remains X=-38.935, axis Y=0, Z=21.799mm.
- Full CGAL reimport: angular conservative 48.5×25×25mm body (0.5mm width/height tolerance each side) with same face datum, new cradle and retained stock had zero surface crossings. Four pin candidates still have no unwanted stock or motor shell crossings. Two explicit 4mm band loops including closure head have zero stock, expanded-shell and cradle surface crossings. Lowest candidate band Z=5.2mm above the model ground plane. One watertight connected print solid.
- The larger envelope is deliberately conservative, not exact manufacturer CAD. Actual motor shaft, cable outlet, real strap dimensions and printer tolerance need confirmation; do not infer physical retention or durability from static CAD. V3 is historical for round M-format reference; use V4 for current angular-shell trial.

Use a 3L nominal drive axle only after checking actual engagement and alignment. Preserve the 250mm factory motor cable; use a matched PF adapter pigtail and verify C1/C2 winding contacts with meter, outer power contacts isolated. Do not cut the motor's factory harness to force a fit.

Rear-edge final routing alternative: +1.5mm along X changes nominal output face to −37.435mm, gap to retained joiner 8.5mm and symmetric 3L engagement 7.75mm. Full expanded body still statically clears both stock and V4. The straight flat-ribbon sweep at this shift clears previously obstructing 0134 beam; original 0mm shift did not. Actual bend radius, 250mm slack storage and both socket depths remain unverified. See [specific wire/shift results](../../electronics/refined/README.md). Never shift beyond +1.5mm based on this study (+2mm collides with stock crossbeam0140).
