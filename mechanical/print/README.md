# Printable dimensional calibration

## Fit gauge (original, millimetres)

[Editable OpenSCAD](fit-gauge.scad) · [STL](fit-gauge-mm.stl)

Print this 72 × 30 × 7 mm gauge before committing to a full-size mount. It contains five round Technic-style pin bores (4.6 / 4.8 / 5.0 / 5.2 / 5.4 mm) and five screw-clearance samples (2.1 / 2.3 / 2.6 / 2.8 / 3.2 mm), with recessed diameter labels. It is an independent calibration coupon, not a component of the car.

1. Slice at 100% scale in millimetres, base flat. Start with PETG and a 0.2 mm layer, at least four perimeters. Use the same material, print orientation and profile intended for the actual mount.
2. Test an original friction pin in each bore; select the smallest one that assembles without whitening/cracking or excessive force and retains the pin under a light manual pull. Actual joint geometry may differ; a round gauge is not proof of friction-pin locking.
3. Test the actual selected M2/M2.5/M3 screw in its clearance sample. Use the screw's actual length and assembly stack: no screw should enter an electronic component, battery or stock plastic unintendedly.
4. Caliper the hole and outer envelope, record CAD diameter, measured diameter and insertion direction. Use the actual measured difference in the mount CAD before printing; a horizontal tunnel can print differently from a vertical bore.
5. For chassis fixtures, check fit without power, then retention, flex, heat and repeated handling with the selected stock/model hardware. No structural load rating is claimed.

The STL is single connected, watertight and positively oriented; topology does not establish material strength or fit. Rebuild with `openscad --export-format binstl -o fit-gauge-mm.stl fit-gauge.scad` and inspect with `python3 ../tools/validate_stl.py fit-gauge-mm.stl`.

## 中文

这张校准件可以一次测试五种销孔和五种螺丝孔，不用先把整套支架打印出来才发现孔太紧。用与正式件一样的打印材料、方向、层高；实测销钉插拔和螺丝净空，再回填实际支架CAD。它不能替代车架承载及真实连接强度验证。

A successful mesh export is insufficient: bores tangent to a mount's external edge leave zero wall thickness even when floating-point topology appears watertight. Check physical wall thickness around all fastening holes and stress directions before using a trial mount. A longer pin or a larger nominal hole is not a substitute for adequate material.
