# Mechanical retrofit — 42204 compatibility study

**Status: packaging concept / no physical fit test.** This is an independently authored engineering study for LEGO Technic set 42204 (Toyota Supra MK4), not the set's official CAD or a reproduced modification manual. The 300 × 130 × 80 mm external envelope comes from LEGO's approximate published model dimensions. Internal chassis positions and 192 mm wheelbase in the visualization are placeholders. Do not order a custom mount or print production parts solely from this model.

## Selected mechanical route

Use one high-speed Buggy-class brushed motor, an EMAX ES08MD II three-wire digital servo, Freenove ESP32-S3 WROOM OV2640 camera board (N16R8/N8R8), DRV8874 driver, 2S 1000mAh protected pack and 5V 3A regulator. No proprietary hub. The [BricksRC single Buggy motor plan for 42204](https://bricksrc.com/products/instructions-motorize-lego-42204-fast-and-furious-toyota-supra-mk4buggy-motor-driving) publicly lists seven extra Technic elements:

| Element | Quantity |
|---|---:|
| 18677 | 1 |
| 44294 | 1 |
| 32126 | 1 |
| 60483 | 1 |
| 94925 reinforced 16T gear | 1 |
| 61184 | 2 |

The public list is for a Buggy motor and PF-style servo, not the EMAX servo. Additional horn linkage, reversible adapter and fasteners are required and their exact geometry/quantity remain measurement-dependent. Paid step-by-step geometry was not obtained. The original L-motor and BuWizz micro-motor routes are different; do not combine their parts.

| Component | CAD nominal body / clearance envelope (mm) | Basis |
|---|---:|---|
| Buggy motor | 86 × 44 × 40 | Conservative reference dimension from [BuWizz product listing](https://buwizz.com/shop/2xbuwizz-motor/), ambiguous product/package extent; measure selected clone including cable, both outputs and mounting ears |
| EMAX ES08MD II | 23 × 11.5 × 24 | [EMAX model](https://shop.emaxmodel.com/products/emax-es08md-13g-mini-metal-digital-servo-for-rc-model), corroborated by [technical drawing distributor](https://ibtservices.nl/verticals/drone-components-fpv/servo-motors/emax-es08md-ii/); ears, shaft and horn extra |
| Protected 2S 1000 mAh pack | 70 × 28 × 20 | design clearance target only; buy after confirming pack, charge/balance lead and actual usable space |
| Freenove ESP32-S3 camera | 18 × 65 × 30 | conservative upright clearance model, front windshield position; exact PCB/ribbon/lens geometry unmeasured, [FNK0085 official](https://store.freenove.com/products/fnk0085) |
| DRV8874 carrier | 22 × 20 × 10 | clearance target; [Pololu carrier](https://www.pololu.com/product/4035/specs) actual bare PCB 15.24 × 17.78 mm, alternative boards may vary |
| 5V 3A regulator | 30 × 22 × 10 | placeholder for matching regulator including airflow & termination; vendor-specific dimensions |

These envelopes are not production mechanical drawings. This compact packaging cannot prove driver current capacity or motor speed; validate actual stall/free-run current, load temperatures and gearing with selected module. A Buggy motor can exceed carrier limits. No sustained full-throttle claim.

## Step-by-step reversible installation study

1. Photograph the unmodified model from underneath, with ruler; then open hood, doors and rear hatch and measure steering knob shaft, steering rack position and accessible mounting holes. Photograph both axles and verify the rear differential is installed and unobstructed. Retain all original fasteners.
2. Detach trim only through the documented pin/axle joints. Preserve front rack, steering hubs, steering geometry and the rear differential, and preserve the original exterior/engine if the available driveshaft route permits. Keep the original gear train intact until the correct MOC-specific mounting route is established.
3. Identify an accessible input shaft to the rear drivetrain. Establish whether the Buggy-motor output needs a parallel transfer pair or a bevel stage; **16T spur gears alone do not turn an axis 90°**. Use the designer's matched mechanical layout or measure independently; never force gears onto unsupported shafts. Clamp the original and new axle supports with Technic beams. Rotate manually through at least ten turns before any electrical power; check backlash, freely turning wheels, and no mesh binding at full body assembly.
4. Identify the steering input shaft from the original hand knob. Center front wheels and mark rack center. Remove or decouple the manual knob from motorized input as appropriate. Fit EMAX servo via the original slotted trial coupon (48 × 32 × 4 mm) or a pinned Technic beam cage. Its 24.5 × 12.5 mm opening is a clearance trial for 23 × 11.5 mm body; 6 × 3.2 mm ear slots provide adjustment, not confirmed screw spacing. Use the actual supplied horn and independently measured ball/horn linkage to original steering rack or input. Do not equate horn rotation with PF axle output. Fit an axle-supported link where appropriate. Do not hard-lock the linkage at its end stops; set software limits from the actual linkage travel. Use stock holes and removable pins. A direct servo axis is NOT necessarily aligned with the rack.
5. Measure low central/seat-adjacent or rear spare space before buying a battery. Use a protected 2S pack and insulated removable holder, keep it clear of gears and accessible for charging outside the vehicle. If needed, remove decorative NOS bottles only via reversible joints, but the available volume is currently unknown. Leave cable bend room and keep all wires clear of wheels, steering and gears.
6. Install the camera board in an insulated removable carrier near the windshield, facing forward and aligned with actual unobstructed field of view. Leave ribbon bend radius, USB and ventilation clearance; antenna remote from high-current wires. Secure power/servo wiring to frame with slack for steering, isolate from gear paths and retain connectors. Printed fit pieces are not heat shields. The orange forward direction mark and coloured wire paths in CAD are illustrative only. The provided generic strap tray (64 × 40 mm) is a first printable fit coupon, not a required extra for the minimal MOC. It has a nominal 8 mm pitch, 4.8 mm holes, two cable-tie slots; it is not dimensionally validated, cannot retain a battery without independent straps, and has no guarantee of pin friction or mechanical strength. Print a small coupon first, test real pin clearance and adjust the script. Avoid drilling, cutting, glue, and metal shafts unless truly necessary.
7. Test with wheels raised, low PWM, current limit, and manual stop accessible. Confirm both motor directions, servo neutral, endpoints, fault behavior, no wiring contact, and loss-of-link shutdown. Walk-speed test on clear indoor flooring first; do not assume speed/torque from an unloaded rpm. Examine warm components and gear/pin fatigue. Then test pack retention and inspect again.

## Needed measurements before final CAD

| Measurement | Datum / method |
|---|---|
| Wheelbase | center-to-center front/rear axles |
| Both axle heights | flat surface to axle center |
| Gearbox space | longitudinal × width × height, mm |
| Rear drive input axis | X/Y/Z relative to rear axle center, axis direction, shaft length, existing gears/reduction |
| Steering rack / hand knob shaft | axis and position relative to front axle center; central and both end travel positions |
| Candidate pin rows | exact 8 mm grid coordinates relative to axle center |
| Under-seat and trunk cavities | usable width/height/length with roof/hatch fully installed |
| Actual motor and battery size | dimensions including leads, connector, wire bend radius |
| Motor free current / stall protection | bench current-limited power; follow electrical commissioning plan |

## CAD files

- `packaging-concept.blend`: 3D original frame and envelopes, labelled objects in Outliner. Generic wheelbase and internal layout; edit `generate.py` or Blender objects with real dimensions.
- `exploded-concept.blend`: same component envelopes lifted above frame, not exact mating instructions.
- `packaging-concept.glb`: selectable 3D preview, metre-scaled geometry.
- `servo-fit-coupon-mm.stl`: original adjustable 8mm-grid trial plate for servo body/ears, not confirmed linkage or exact mount.
- `strap-tray-mm.stl`: original watertight perforated trial fixture in millimetres. Nominal hole clearance subject to print-test.
- `geometry-report.json`: measured export parameters, mesh verification; distinguishes model concept from car fit.
- `media/assembly-preview.webp`, `media/exploded-preview.webp`: actual renders of the authored Blender model, with explanatory labels. The raw PNGs can be regenerated locally.

Run `blender -b --python cad/generate.py` from the project root to regenerate, then `python cad/label_renders.py` (Pillow required) to render the annotated cards. The illustrative gear silhouette is visualization only (not involute engineering models or printable replacement gears). Buy actual molded parts.

## Source and rights

- [LEGO official 42204 overview](https://www.lego.com/en-us/product/fast-and-furious-toyota-supra-mk4-42204): set number, approximate overall size.
- [Official assembly instructions](https://www.lego.com/en-us/service/building-instructions/42204): retrieve privately from publisher.
- [BricksRC single Buggy route](https://bricksrc.com/products/instructions-motorize-lego-42204-fast-and-furious-toyota-supra-mk4buggy-motor-driving): public additional-parts list; paid instructions not redistributed.
- EMAX, Freenove, Pololu and BuWizz sources linked in dimension table; no vendor CAD copied.
- [BuWizz independent build instructions](https://buwizz.com/building_instructions/BuWizz_motorized_42204_Fast_and_Furious_Toyota_Supra_MK4.pdf): linked only; not included.
- [BrickLink 42204 inventory](https://v2.bricklink.com/en-us/catalog/set/42204-1/inventory): tire diameter and existing differential reference.
- [LDraw license policy](https://library.ldraw.org/documentation/policies-and-procedures/parts-library-policies-and-faq): part licenses vary; an exact assembled file was not found with independently verified permission. To obtain an exact private model, build the set in Studio from the publisher's manual or acquire a model from its author after checking allowed use. Do not publish assembled third-party models or proprietary manuals without authorization.

All included geometry is independently generated; no third-party mesh, official drawing, commercial MOC, logos, packaging graphics or user photos included. Names are used for compatibility identification only. Not endorsed by LEGO, Toyota, BricksRC or BuWizz.

### Private reference-model leads (not redistribution licenses)

The public index at <https://mocs.app/sets> lists set 42204 with an IO-file entry. This study does not copy or redistribute it: licensing of the assembled file was not established. A lawful privately obtained Studio file or your own measured rebuild can be imported into Blender locally to replace this reference envelope; the public repository should retain only original adapter geometry unless the assembled model's license explicitly permits republication. The official LEGO build guide remains the primary source for identifying the original assemblies.

Exact 42204 Studio reference: https://mocs.app/set/42204-fast-and-furious-toyota-supra-mk4 — source and checks: [model reference](../../docs/MODEL-REFERENCE.md).
