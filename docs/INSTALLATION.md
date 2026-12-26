# Installation and measurement sequence / 分步改装与验收

**Engineering assembly guide, not an already verified build manual.** Keep all original parts and perform the steps in the given order; a blocked mechanical or electrical step must be resolved before procurement or operation. The CAD geometry is based on the separately downloadable 42204 reference. Its actual parts, motor clone, electronics and battery must be matched to the physical model.

## 1. Establish the base chassis

1. Photograph the completed car from the bottom, front under hood, rear hatch and both sides, with a scale in frame.
2. Open the hood or remove removable body panels using the [official 42204 instructions](https://www.lego.com/en-us/service/building-instructions/42204) in reverse order. Sort removed pieces in a tray.
3. Identify the stock offset steering and longitudinal crank/prop shaft. Digital-reference rear differential center X≈79.065mm; driveshaft adjacent gear X≈63.065mm, longitudinal offset 16mm. Preserve the differential, rack and load-bearing rails unless a verified alternative support replaces them. Do not drill original parts.
4. Before powering any mechanism, rotate the rear wheels by hand and measure free movement. Record clearance with wheels at full left/right lock.

## 2. Motor location (procurement hold)

The raw 5292 geometry does not drop into the intact stock car. Rebuild around the retained transmission or choose a compact motor and verified support. A free existing builder route starts from the bare chassis, not from an assembled car. The [matched Buggy conversion](https://bricksrc.com/products/instructions-motorize-lego-42204-fast-and-furious-toyota-supra-mk4buggy-motor-driving) uses modified geometry and a different control box; the PDF is optional, not needed to purchase generic gears.

Do not order the final motor merely from no-load speed. First check exact outer housing, output axis, mounting-pin coordinates, exit direction of its cable, voltage and loaded / peak current. Obtain seller confirmation and actual dimensions. Verify motor and support, gear/shaft mating, drive path, full body and wheel clearances. Use ordinary Technic pins and removable mounts; no glue, drilling or cut chassis beams. CAD examples with collisions are HOLD.

See the [current M-format motor placement, removed engine elements, cradle and 3L coupling dimensions](../mechanical/docs/MECHANICAL.md). Use those dimensions instead of the historical rear motor envelope.

## 3. Steering & component mounts

- Match the actual digital steering servo body, ear center spacing, horn spline, neutral angle and linkage length. The included 8mm-grid servo coupon is a fit sample, not the finished vehicle bracket. Verify screw thread diameter/length according to the actual servo and avoid screws in stock LEGO plastic. Use removable bolts, washers, locking nuts if the selected printed mount allows them; never substitute an unknown screw into electronics.
- Fit a low and removable battery tray with insulation and a strap, allowing access to balance connector, power switch and fuse. Actual selected battery body, wire bend radius and connector dimensions must be checked together, not individually.
- Fit the camera ribbon/lens facing forward behind a clear area; use nonconductive removable support with clearance and strain relief. Test lens view before closing cover. Keep antenna clear of metal, motor wiring and the battery. Driver needs cooling airflow; separate regulator power lead from antenna where practical.
- Install PCB mounts only on verified original chassis pin locations. Use insulating standoffs, appropriate screw lengths that cannot contact components, and reversible pin mounting. Any threaded insert belongs to an original new bracket, not stock bricks.
- Check every module together, not independently. Check cable routes and connector removal in the final assembled volume.

## 4. Bench wire before connecting the battery

![Bench connection reference](../media/bench-wiring.svg)

Read [the exact candidate pin mapping](../hardware/WIRING.md). Use a current-limited source first, no motor or servo attached; verify polarity, 5V, ADC, sleep low at reset, fault protection and correct ground. Only then connect unloaded motor and servo under current limit, verify direction and calibrated steering limits. Match driver mode/pin labels and motor winding leads. Do not infer wiring by color. Apply strain relief and prevent motor leads from entering the gear mesh. No LiPo charging inside the car and no 5V/USB backfeed.

## 5. Software and mobile controller

- Local simulator: `python3 tools/simulator.py`, browser at `http://127.0.0.1:8080`.
- On the physical board use the pinned project configuration only after a successful ESP32-S3 build. Connect directly to the car's local Wi-Fi network; set a unique local password. Default commissioning gates remain locked.
- Begin with 30% throttle limit and reduced steering range. Confirm neutral, wheel direction and stop behavior before driving in a clear area. Use horizontal or vertical UI as preferred. Keep line of sight; FPV alone does not provide guaranteed control. Physical disconnect and independent voltage/current protections remain essential.
- Read [software validation](software-validation.md). Local simulator tests cannot prove actual mechanical or electrical behavior.

## 6. Optional front-mounted pickup module

Use the [front folding arm reach study](ARM-EXPANSION.md). It requires a removable chassis-supported front mount and measured tip stability. Do not use the fascia or roof as sole attachment. Keep the arm disconnected for ordinary driving. The pickup firmware is not implemented; reserve the expansion connector now only if building an accessory later.

## 7. Physical acceptance log (blank until actually observed)

| Measurement | Recorded value |
|---|---|
| Exact motor & driver model / loaded current | HOLD |
| Motor mount & shaft center / gear mesh | HOLD |
| Steering endpoints / binding clearance | HOLD |
| Camera field of view & physical clearance | HOLD |
| Battery size, wire clearance, fuse & switch | HOLD |
| Motor/servo/PCB simultaneous clearance | HOLD |
| Cold reset / disconnect / physical emergency stop | HOLD |
| Current, temperature, actual speed and runtime | HOLD |
| Optional arm mass, center of gravity, reach, support and interlock | HOLD |

Do not treat this list as an accomplished result until filled with real measurements and evidence.

