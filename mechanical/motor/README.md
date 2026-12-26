# Mixed-anchor drive cradle — reinforced V3

This original removable motor mount is designed for the measured M-format reference position in the former fake-engine cavity. It preserves stock rear differential and longitudinal drivetrain. The V1/V2 and old rail-only cradle are historical: a zero-wall bore tangency and exported triangulation defects were found and corrected.

| Asset | Purpose |
|---|---|
| [CGAL STL, mm](original-mixed-cradle-v3-cgal.stl) | Preferred trial print mesh; exact exported mesh retested against model |
| [OpenSCAD source](original-mixed-cradle-v3.scad) | Parametric dimensions and hole diameters |
| [Blender exact CGAL mesh](original-mixed-cradle-v3-cgal.blend) | Editable mesh from the same CGAL STL; parametric source in OpenSCAD |
| [Static mesh results](mixed-mount-v3.json) · [exported-solid recheck](cgal-v3-stock-fit.json) | Reproducible numeric audit, no third-party stock meshes |

54.5×47.7×14.4 mm, one connected positively oriented watertight solid; topology checked independently. The front tubular ears have outer Ø8 mm and nominal inner Ø5 mm (1.5 mm radial wall) instead of a hole tangent to a rail end. Two horizontal and two vertical 2780 pin candidates contact only intended reference frame/bore geometry; two 4 mm strap loops with closure head have zero sampled mesh surface crossings. Use the actual pin fit gauge and actual motor body/strap geometry before production. Strength, print tolerances, vibration, pin insertion/locking and cable outlet still need physical testing. The V3 physical mount is not certified.

Rebuild: `openscad --export-format binstl -o original-mixed-cradle-v3-cgal.stl original-mixed-cradle-v3.scad`. Use [STL validator](../tools/validate_stl.py) and [fit gauge](../print/README.md). The reference mesh is not included.
