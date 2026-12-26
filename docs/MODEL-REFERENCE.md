# 42204 reference model and procurement review

The external [MOCS.APP 42204 listing](https://mocs.app/set/42204-fast-and-furious-toyota-supra-mk4) offers a downloadable Studio .io. The file from the listing was retrieved on 2026-12-26 and ZIP integrity checked. SHA-256:
```
8c9a89aadb0392275d2ee76965f307a6a55dcdf5f75d13afc196a2d163c96e63
```

It contains model.ldr, model2.ldr, modelv2.ldr, custom components and a thumbnail; Studio metadata reports 808 parts, while the actual recursive physical placements count 810. The source thumbnail matches the original set's orange car, wheel arches, lights and rear wing, but decals are not fully represented. This is a third-party digital assembly, not an authorized official or physically measured CAD source. The original source is not redistributed because a redistribution license has not been established. Obtain it from the listing; compare the exact downloaded revision to your own physical set. The model's geometry is for personal engineering reference; [official LEGO building instructions](https://www.lego.com/en-us/service/building-instructions/42204) remain the assembly reference. [Official product](https://www.lego.com/en-us/product/fast-and-furious-toyota-supra-mk4-42204) gives nominal assembled dimensions 300×130×80 mm.

## Why we use S3
- ESP32-C3 is a good minimal controller on its own (single-core 160MHz, 400KB SRAM). ESP32-S3 offers dual-core 240MHz, 512KB SRAM plus optional PSRAM and parallel camera support. The selected Freenove board includes 8MB PSRAM and a camera interface, so no additional camera processor is needed.
- The [Espressif camera driver](https://github.com/espressif/esp32-camera) supports S3; C3 is not a supported target in this DVP implementation. [Chip comparison](https://docs.espressif.com/projects/esp-techpedia/en/latest/esp-friends/get-started/board-selection.html).
- [Freenove pinout and manual](https://docs.freenove.com/projects/fnk0082/en/latest/fnk0082/codes/C/Preface.html). Confirm the exact purchased camera module. A smaller S3 camera board exists but has different pin assignments and must not silently replace the documented module.

## Motor and driver
Independent [original 9V motor measurements](https://www.philohome.com/motors/motorcomp.htm) show original 5292 no-load 1240/1700 RPM depending on output, original PF L around 390RPM; original 5292 stall current 3.2A at 9V. Third-party clones are not guaranteed equivalent.
The [Pololu DRV8874 carrier](https://www.pololu.com/product/4035) has 2.1A continuous capability in its open-air tests; the silicon's 6A peak is not continuous. The default 4.4A current limit corresponds to 5V SLEEP supply on that carrier and is reduced proportionally with 3.3V. Other boards may differ. Purchase only after obtaining exact motor current/voltage and actual driver current/thermal rating. If measured motor continuous current exceeds driver capability, choose one appropriately rated higher-current module before buying the final parts; do not buy both. A [DRV8263H carrier](https://www.pololu.com/product/5238) is documented at 3.5A continuous, but is substantially more expensive and needs reviewed pinout/current limit, not a drop-in substitution. No motor or physical run has been verified.

The standard digital three-wire EMAX servo allows continuously variable command pulses rather than PF discrete positions; the linkage needs fitting and endpoint calibration. It is not a wheel-angle sensor.

## Digital geometry import results

A private Blender reconstruction of the downloaded assembly used the embedded Studio polygons and 28 supplemental official LDraw primitive definitions (CC BY 4.0, credited in private attribution). All 810 recursively placed parts rendered, 168 mesh/color combinations, zero unresolved recursive references. The assembly's own redistribution terms are not verified; no assembly/render/derived file is included here. Decorative stickers are not fully represented.

| Measured from the third-party CAD | Value |
|---|---:|
| Length / width / height, including protrusions | 297.624 / 135.753 / 90.599 mm |
| Axle centre separation | 160 mm |
| Front / rear wheel centre track | 104 / 96 mm |
| Front / rear CAD tire diameter | 43.6 / 43.2 mm |

A conservative part-envelope scan of the still-stock chassis found at least 41 overlapping part bounding boxes for the tested rear Buggy-motor placements, 7 for the candidate 2S battery and 3 for the steering servo. A camera-board envelope at the upper windshield area cleared tested part bounding boxes but the line of sight, attachment and wiring are not established. These are bounding-box results, not exact solid collisions. A motor mount/drivetrain rearrangement is necessary, rather than simply placing a motor in a nonexistent empty bay. Use the matched [BricksRC single Buggy route](https://bricksrc.com/products/instructions-motorize-lego-42204-fast-and-furious-toyota-supra-mk4buggy-motor-driving) or develop an independently measured drivetrain layout before finalizing parts. No claim is made that the seven additional Technic parts suffice for the standard RC servo and camera mounting.

The firmware compilation retry again stopped at official PlatformIO S3 Xtensa/Arduino dependency downloads (timeout/403). Review of the exact official Arduino 2.0.17 camera, WebServer and LEDC interfaces confirms the intended API/pin-timer assignments, not a successful target build. Local native and HTTP checks passed again.

## Detailed component geometry recheck

The second private render replaces simple packages with identifiable components. LDraw's [complete 42908 Buggy motor](https://library.ldraw.org/parts/8500) was imported from the official ZIP (Guy Vivan et al., CC BY 2.0/4.0 with recorded authors and source). Its reference extent is **86.8×44×39.2 mm**; no missing LDraw dependencies. [Pololu's DRV887x STEP](https://www.pololu.com/product/4035/resources) was privately imported (15.24×17.78×6.708 mm in the mesh). The steering servo, camera PCB, battery and regulator use detailed independent visual reference models, not manufacturer CAD or exact purchased variants. Their housing, connectors, wiring and mounting details are provisional.

A conservative detailed-envelope recheck again found the candidate motor placement overlaps 41 stock part bounding boxes; servo 19, camera 8, driver 2, regulator 3 and battery 19. These are bounding-box overlaps, including wires, not exact solid collision counts or an installation plan. The exploded view shows separated parts, not a successful installed assembly. The current base design and purchasing gate remain unchanged. The separate [arm extension concept](ARM-EXPANSION.md) is not part of the base car.

### Matched instructions availability recheck

On 2026-12-26 the storefront product page said €8 for the exact single-Buggy digital instructions; its public Shopify product metadata returned `available: true`, `requires_shipping: false`, and price 800 minor units. The displayed search result mixed a generic “sold out” string with an add-to-cart button. Treat checkout availability and amount as subject to change. Author's [indoor driving video](https://www.youtube.com/watch?v=_i1O3CZ6SWc) and [outdoor driving video](https://www.youtube.com/watch?v=LvR4ZFNImoU) demonstrate that a separate conversion exists; neither proves our precise motor/servo/controller assembly works. No seller instructions are publicly redistributed by this repo.

## Latest retained-stock mesh review (supersedes earlier envelope results)

The imported reference contains 810 objects and 1,728,266 triangles. The stock Buggy 5292 motor mesh was checked across six orientations and 3,528 coarse candidates; 108 narrow-phase tests found no clear retained-stock placement (best intersects 12 stock parts). Compact L trials likewise found no fully clear placement, including the first fake-engine removal study. The M-format longitudinal front-drive study removes 17 decorative engine elements, preserving the original drivetrain and steering; 112/116 positions contain zero stock surface crossings. The selected trial cradle has zero stock and motor surface crossings. See [mechanical guide](../mechanical/docs/MECHANICAL.md) for coordinates, part locations and shaft limitations. A surface-crossing test alone does not establish solid containment, moving clearances or manufacturing tolerances.

The independent camera/driver/regulator search yielded 14,392 mutually AABB-separated triples. The selected joint reference positions (mm) are camera [-32,0,75], driver [10,1,59], regulator [60,1,59]; each had zero stock triangle crossings, with minimum sampled stock spacing 4.0646 mm and pairwise axial gap 26.505 mm. Six of nine camera sight rays, including the central ray, were unobstructed. Exact connectors and mounting remain unverified.

Public conversions use different internal structures and controllers. We reviewed the free [BuWizz instructions](https://buwizz.com/download-instructions/) and public BricksRC materials as references only; no paid instructions purchased or replicated. Independent [9V motor measurements](https://otterama.com/2023/shrimp/img/20230618_notes_on_wiring/20230618_Brickelectronic_TechCheck3_en.pdf#page=18) report test-sample M Pro 1340 RPM, 1.8 A stall, L Pro 1186 RPM, 2 A stall; they are not ratings for every clone, actual vehicle performance or 2S operating current.

The front two 2780 pin probes contact intended bore geometry only. The rear proposed 6558 longer side pins failed due to stock and motor interference. A second battery sweep (36 narrow-phase evaluations each for 55×28×15 mm generic, 57×30×12 mm 600 mAh and 58×32×20 mm 850 mAh reference bodies including lead allowance) had no fully clear positions within the evaluated geometry. A smaller cell alone is not a fit solution; redesign battery mounting and steering before accepting a final procurement list.

Alternative vertical attachment probes did not find four clear anchors: two sampled upper tabs on the same side were clear, while their opposing tabs or pins intersected retained components. No final structural mount is approved. The standalone original cradle is provided for iteration, not production printing.

Machine-readable [fit audit results](../mechanical/motor/fit-review.json) record the actual sampled counts, selected coordinates and rejected alternatives. Only numeric results and original cradle geometry are published, not the third-party assembly.

## Reinforced V3 and retained steering update

The earlier rear fastening rejection is superseded by a reinforced V3 mixed four-anchor arrangement. An independent OpenSCAD regeneration exposed a zero-wall bore tangent in V1 despite a watertight-looking mesh. V3 introduces round reinforcement ears; the CGAL export is independently manifold, and the actual exported mesh was re-imported and passed stock/motor surface-crossing checks. See [V3 print files and evidence](../mechanical/motor/README.md). The steering and compact rear-battery reference coordinates and retained elements are described in [mechanical design](../mechanical/docs/MECHANICAL.md).

A separate original [stock-aware route explorer](../mechanical/tools/route_search.py) evaluated six nominal wire centerlines on a 3 mm grid using retained-stock, motor and V3 cradle surface distances, plus component envelopes. All six have sampled-clear centerline candidates; motor nominal port-to-grid join fails clearance, and near-driver motor/logic bundles are only 3.35 mm apart (sum of radii 4.0 mm). Common 5V/ground nominal branch start also needs real connector breakout. These are exploratory individually screened paths, not a simultaneous route or complete in-car harness. [Numeric output](../mechanical/electronics/actual-stock-route-screen.json). Exact component ports, solid containment, mounting, cable retention, movement and actual cable length still require separate validation.

The combined static candidate also includes seven groups (motor, V3 cradle, nominal EMAX envelope, camera board, driver, relocated regulator and larger 600 mAh battery envelope). All seven groups had zero retained-stock triangle surface crossings, and all 21 inter-group pairs had zero triangle surface crossings. Steering axle is modeled separately at intended mating surfaces. The combined pose's servo spline is Z84/top Z112 mm (21.4 mm above the original reference silhouette), battery 600 mAh candidate at [76,0,49]. The [actual group audit](../mechanical/motor/combined-layout.json) and [full sanitized results](../mechanical/motor/fit-review-v3.json) preserve the distinction between vendor mesh, component proxy and actual finished assembly. 450 mAh remains the procurement reference due to availability and extra protection space; the 600 mAh geometry is a tested size alternative, not a second purchased build. The official example 600 mAh SKU [00312935](https://betafpv.com/products/600mah-2s-lipo-battery-2pcs) is currently sold out on that manufacturer page. Actual SKU protection, retention and connectors still need confirmation.
