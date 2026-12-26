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

## Current V3 assembly decision (supersedes earlier mount HOLD details)

The reinforced mixed-attachment cradle corrects the zero-thickness front bore edge by using Ø8 outer / Ø5 inner circular ears (1.5 mm radial material), four 2780 candidate pins and two strap slots. The actual CGAL STL has 1,704 triangles with zero retained-stock or motor mesh crossings after reimport; one connected watertight solid. Four intended pin interfaces and two complete band-loop closure geometry candidates pass static surface checks. See the [printable V3 files](../motor/README.md). Old trial and rear-long-pin alternatives are obsolete. Physical strength, tolerances, pin and strap locking remain unverified.

### Steering and rear power packaging

The proposed proportional servo acts through the original hand-of-God input instead of replacing the front rack. Reversibly omit the removable upper knob/bush/shaft placements 0287–0289, preserve the lower joiner 0107 and the original steering gears/rack. At nominal input X=39.065 mm, Y=0, an inverted EMAX envelope at spline Z=78 mm has zero stock surface crossings (top Z=106 mm); a higher nominal Z=82 mm also clears. A 3L axle reference centered Z=70.8 mm contacts only intended stock 0107 and 0282. Two 3L axle/pins 11214 at [47.065, ±8, 73.8] are possible reversible replacements for upper 43093 pins, with intended stock contacts only. Servo bracket/horn, exact shaft engagement and full steering sweep remain HOLD. Exterior projection is about 15–19 mm above the reference stock overall height depending on selected servo height; do not claim a flush body integration.

Remove only rear decorative NOS display placements 0565–0577 and retain floor 0564. Gens ace GEA4502S60XT3 nominal 43×23×13 mm, 450 mAh battery candidate at [80,0,49] with +X lead envelope [58.5,-11.5,42.5]→[117.5,11.5,55.5] has zero tested retained-stock crossings with relocated UBEC [70,1,65]. Larger 57×30×12 mm, 600 mAh example also has candidate poses; the current compact body is the preferred starting geometry because protection and fasteners need space. No battery selection is released for purchase until actual protection, plug geometry, restraint, venting and removability are confirmed. The RC pack's advertised C-rating does not establish protected system discharge or runtime.

Combined static screen: seven component groups, 21 inter-group pairs, zero retained-stock and pairwise surface crossings. The combined model uses the larger 600 mAh pack envelope and Z84 servo spline (top Z112, 21.4 mm above stock). The 450 mAh stock-available vendor-reference remains preferred for eventual procurement to allow space for separate protection; no second purchase is required. [Combined audit](../motor/combined-layout.json) and [latest results](../motor/fit-review-v3.json).

## Current internal architecture (supersedes roof-steering trial)

[Internal EMAX steering arch, physical coupling study and original gear ratio](../steering/README.md) replaces the roof servo: horizontal between-seat package found by studying the public BuWizz arrangement while retaining our stock differential and lower original steering chain. [Battery cage and side keepers](../battery/README.md) replace the naked battery envelope, and [V4 angular motor cradle](../motor/v4/README.md) supersedes V3. The 13–14mm shortened shaft envelope clears the modeled body and retained stock but does not prove a specific horn-backed adapter; exact horn/spline/fastener and physical end-stop evidence remain required.
