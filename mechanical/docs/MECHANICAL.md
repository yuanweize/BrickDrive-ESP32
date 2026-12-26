# Mechanical retrofit — 42204

The current candidate is a compact high-speed M-format motor in the former fake-engine bay. Earlier Buggy/L packaging studies are historical, not assembly drawings. See [actual reference-model audit](../../docs/MODEL-REFERENCE.md) and [installation sequence](../../docs/INSTALLATION.md).

## Why other conversions fit

The publicly demonstrated BricksRC Buggy and BuWizz micro-motor routes rebuild the inside of the chassis using different power and control hardware. They are not drop-in substitutions. We retain the original rails, steering, rear differential and longitudinal driveline, replacing decorative piston mechanisms with a smaller motor.

## Reversible drivetrain candidate

- M-format shell proxy: 48 × 23.6 × 23.2 mm, equivalent nominal format to CaDA JV5030 (48 × 24 × 24 mm), not exact clone CAD.
- Remove 17 engine-only reference placements: crank axle 3737 (0147), 6 × cam 4368 (0150–0155), 6 × piston 4369 (0231–0236), guide 40490 (0230), support stack 22961/32014/43093 (0137–0139). Keep chassis frame 39794, 2391 crossbeams, stock steering and joiner 26287 (0148). Numbers are reference CAD placement IDs, not official instruction step numbers.
- 112 of 116 sampled M positions had zero retained-stock triangle surface crossings. Selected motor face X=-38.935, Y=0, Z=21.799 mm; joiner face X=-28.935. A nominal 24 mm 3L axle across a 10 mm gap gives 7 mm insertion per side. Actual cross-section, alignment, retention and loaded gear rotation need physical confirmation.
- Original trial cradle: two 53×6×7 mm rails, 5 mm bores at X=-88.935/-40.935, Z=13.8 mm, Y=±16.5 mm; two 6×33×2.5 mm lower slats and risers. Zero mesh surface crossings with retained stock or motor shell in the selected pose. Front bore probes clear; rear stock 2L pins occupy mounting points, and the proposed 6558 longer-pin replacement failed the mesh test (motor and adjacent stock-part interference). Do not buy it for this location.
- No glue, cuts or drilling. Keep original elements to restore the stock engine. Turn the assembled drivetrain by hand before applying power. Verify supports, pin retention, body and shaft clearance with actual hardware.

## Remaining integration

The EMAX servo and original larger 2S battery do not clear retained stock in the sampled trials. Do not purchase until measured mount/linkage and a compact pack with adequate protected discharge capability are confirmed. Camera, driver and regulator have jointly collision-free *reference* placements, but proper optics, connectors, wiring, heat, insulation, bracket retention and simultaneous fit with the motor and battery remain open. See [procurement](../../hardware/PROCUREMENT.zh-CN.md), [arm expansion](../../docs/ARM-EXPANSION.md), and [release gates](../../docs/RELEASE-GATES.md).

The earlier CAD files and generic printable coupons have not been verified against the real vehicle; do not use them as a production mounting drawing.
