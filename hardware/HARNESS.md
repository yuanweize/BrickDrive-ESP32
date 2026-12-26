# BrickDrive 42204 — modular harness and service integration

**Engineering proposal; no physical wire-routing or retention test.** Base drive is the compact M-format CaDA JV5030 candidate, not the earlier Buggy concept. Motor/servo/pack exact SKU, peak current, solder-terminal size, insulation and real mechanical access must be checked before cutting wires or buying fitted parts. Interior battery geometry candidate and elevated steering concept now exist; electrical protection, real servo linkage, fixture/connector exits remain HOLD. Do not mount the optional pickup mechanism or imply its firmware exists.

## Electrical topology (one 2S power source)

```
2S pack (8.4 V max) ─ XT30 ─ fuse (near pack +) ─ independent 2S per-cell cutoff ─ master switch ─ +VBAT distribution
                               pack − ── matching cutoff power return ─────────── common ground star
                                        +VBAT/GND ─ DRV8874 VIN/GND ─ OUT1/OUT2 ─ M motor winding
                                        +VBAT/GND ─ 5 V 3 A buck/UBEC VIN/GND
                                                        5 V/GND ─ disconnect J5 ─ ESP 5V/GND
                                                        5 V/GND ─ servo connector power/GND
                          switched +VBAT ─100k─ GPIO1 ─33k─ GND; 100nF GPIO1-to-GND
ESP GPIO21 ─ EN; GPIO42 ─ PH; GPIO40 ─ SLEEP (10k to GND); GPIO39 ← FAULT (10k to 3.3V)
ESP GPIO41 ─ servo signal (50Hz), all grounds common.
```

- Selected geometry candidate only: Gens ace GEA4502S60XT3 450mAh 7.4V, 43×23×13 mm, 28g, XT30. Vendor lists 60C but does not document a protective BMS; charge connector is described as G-Tech-3P despite the product title Non-G-Tech, verify actual plug and matching charger before buying. Require an independent documented per-cell physical undervoltage cutoff / protection with high-current main path and separate cell sense using a matched non-invasive balance adapter; no discharge load via balance leads. Document safe cutoff thresholds and current rating from actual pack/monitor vendor. A balance plug alone is not protection; total-pack firmware ADC cannot detect one weak cell. No specific verified compact cutoff solution installed yet, so battery procurement remains HOLD. Do not select solely by C-rating. No 3S. Do not solder directly to cells, puncture, compress, charge in car, or alter factory balance lead. Use approved matching chemistry charger outside vehicle. 
- Main fuse candidate 3 A to begin, not a released rating. Final fuse must pass actual normal current including UBEC input while remaining below the weakest wire, connector, switch and battery rating; evaluate time-current curve and surge. Do not raise a fuse merely because it trips. Example at 6.6 V, 5 V/3 A output, 85% efficiency: UBEC input ≈2.67 A **before motor**; combined load can exceed 3 A, so never claim this fuse permits full 3 A output plus motor. Select actual pack/discharge rating and fuse from measured combined load, not advertised peak amperage.
- Keep fuse within 30 mm of pack connector on positive lead as practical; physical power switch rated at least 12 V DC and 5 A continuous for this candidate only if actual system current/fuse is below its rating. Switch disconnects both branches, not just ESP. Battery connector is accessible and keyed; avoid routing wires across moving shaft/gear.
- DRV8874 documented carrier reference: Pololu #4035, 15.24 × 17.78 mm PCB, approximately 2.1 A continuous, 4.4 A default peak regulation when SLEEP=5 V, approximately 2.9 A by proportional relation at 3.3 V. This is a carrier-specific estimate, not guaranteed threshold. A Taobao carrier may differ; require documented MODE/PMODE, EN, PH, nSLEEP, nFAULT, VIN/GND, outputs and adjustable current-limit network, preferably IPROPI. Never assume chip 6 A peak = board continuous rating. Unknown JV5030 peak/continuous current remains HOLD.
- Regulator documented comparison reference: Pololu #3782 D36V28F5, 17.8 × 20.3 × 8.8 mm, nominal 5 V/3.2 A at specified conditions, reverse/over-voltage/current/short protection. Budget UBEC alternative only if documented 5 V continuous at actual peak load and input down to 6.6 V. Verify 5 V rail under combined camera/servo transients; keep enough cooling. No unidentified adjustable buck with no fault specification.
- DRV8874 VM decoupling: one 220–470 µF 16 V low-ESR capacitor near VIN/GND, in addition to the documented carrier's local ceramics; polarity checked. Verify braking overshoot with a scope; use an appropriately selected clamp only if actual transients require it. UBEC output bulk capacitor 220 µF 10 V candidate, confirm regulator stability and peak behavior. Do not use the fuse as stall protection.
- **GPIO2 not connected:** Freenove FNK0085 tutorial uses it for the board LED. Existing constant is only a placeholder; no current telemetry. Use external calibrated measurement during commissioning; future ADC remap needs pin audit. GPIO39–42 have JTAG alternate functions and GPIO38–40 SD conflicts; do not enable external pin-JTAG/SD. Board camera connector/ribbon stays original, no soldering DVP.
- GPIO1 divider 100k/33k 1%, 100nF ceramic to common ground near ADC; 8.4 V → 2.084 V nominal. Calibrate actual ratio. Route separately from PWM/motor wires. SLEEP 10k pull-down physically at carrier, nFAULT external 10k pull-up to 3.3 V only when carrier output is verified open-drain. Do not enable the bridge until PWM/steering/drive/ADC commissioning gates pass.

## Harness and connectors — don't interchange circuits

| ID | Interface | Selected connector/terminals | Conductors and rating |
|---|---|---|---|
| J1 | Pack | factory XT30-style mating lead with recessed energized contacts; verify gender/polarity in hand | 2 × stranded copper 20 AWG, jacket/terminal matched; pack lead stays intact |
| J2 | Motor | Keyed Molex Micro-Fit 3.0 two-circuit wire-to-wire, 43025-0200 receptacle / 43020-0200 plug, 43030/43031 contacts for 20–24 AWG, or documented matching pre-crimped lead | 2 × 20 AWG; OUT1/OUT2; final current rating from exact contact/temp data; no battery connector mating |
| J3 | Driver control | keyed 6-pin JST XH 2.5 mm on small insulated header breakout (not JST PH), pre-crimped pigtails | 6 × 26 AWG: EN/PH/SLEEP/FAULT/3.3V reference/GND; 3.3V reference is pull-up only, not motor supply |
| J4 | Steering | servo-supplied 3-pin 2.54 mm JR-style plug, keyed shroud or labeled keyed adapter, pinout measured | 3 × 22 AWG extension only if necessary; 5 V/GND/signal |
| J5 | Service 5 V disconnect | three-circuit Micro-Fit distinct from J2, one keyed NC spare | 2 × 22 AWG to ESP board only; GND / +5V / NC; no USB and UBEC together unless isolation proven |
| J6 | Charging | exact factory pack balance/main connectors matching approved charger | no DIY splice, charge outside vehicle |

Molex 43030-0001/43031-0001 are 20–24 AWG tin terminals; verify insulation outer diameter ≤1.85 mm and exact housing mating. Buy pre-crimped assemblies if no appropriate crimper. Do not use solid-core wires or loose Dupont jumpers on a moving car. JST XH is wire-to-board; do not pretend two female housings mate. Secure the header adapter separately and cover exposed solder contacts. Verify servo wire order against vendor, never colors alone. Use heat-shrink and key/labelling at both ends; do not mate energized connectors. 

## Service access and assembly

1. Keep battery disconnected, motor unplugged. Use only a **data-capable USB cable** directly to the Freenove UART USB connector (CH343 port; verify exact board markings); native USB/OTG is different. No permanent external USB cable port until actual connector orientation measured. No charging through ESP USB. BOOT/RESET must remain finger/tool accessible; use board manual. 
2. Open J5 and remove/switched-off pack before plugging USB; USB alone powers the ESP for coding. Never connect UBEC 5 V and USB VBUS simultaneously without verified isolation. Servo rail must not receive USB power. Motor power disconnected during USB service; no movement possible.
3. Tin module pads and stranded conductors individually per module guidance, use correct tip temperature and duration. Solder only removable harness pigtails to verified carrier terminals. Inspect for bridges/cold joints; individually sleeve exposed conductors. Crimp contacts with correct open-barrel tool, pull-test at specified force and inspect conductor/insulation wings. Do not solder crimp contacts to compensate for unsuitable crimper. 
4. Form all wires onto **removable external strain-relief saddles**, not the PCB connector. Keep minimum radius ≥5× actual jacket diameter initially, no sharp turns/gear contact; leave 15–25 mm service loop each end as space permits. Route motor pair twisted together on one side, logic/ADC away from motor/PWM/buck inductor; cross at right angle only where needed. No wire under wheel, suspension articulation, pinched body seam, antenna keepout or camera flex ribbon. Use soft sleeving, rounded clips, reusable ties, not glued cable into stock LEGO.
5. Check full steering and wheel rotation, shell fit, access to switch/fuse/pack release, cable slack on full movement, insulation from solder and cooling airflow. Leave camera lens unobstructed, antenna away from copper, battery and motor. Print holder coupons first and test with actual module and USB plug; no exact final vehicle fit claimed.
6. Verify continuity and absence of shorts before power. DMM check 5 V polarity, ADC divider, motor outputs isolated from static pack supply, nSLEEP low on reset, 3.3 V fault pull-up. Then follow existing commissioning gate and record peak/stall/thermal measurements on current-limited bench. No prolonged stall.

## Current nominal routing

Coordinate convention from mechanical study: front −X, +Z upward, front axle X≈−80.935, rear axle X≈79.065. MCU center [-32,0,75], driver [10,1,59], buck [60,1,59], motor output [-38.935,0,21.799]. The original route diagram uses provisional connector exit points; these are not confirmed solder pad centers. Interior battery candidate center [80,0,49], lead +X, connector allowance end X=117.5; upper steering axis [39.065,0,80] and top body z106. Fuse, independent cutoff and switch placement/route remain unresolved, so pack-feed lengths are only tentative service planning, not final connector-to-connector lengths. Mock string routes on actual car and adjust. See [harness-routes.csv](../mechanical/electronics/harness-routes.csv) and original 3D route source. Full saddle holders collide with stock; use slim edge-clip trial only after anchor validation. 30/30 localized clip locations had zero stock surface crossings in static reference; not installed hardware.

## Primary references (link only, no vendor assets copied)

- Gens ace exact battery and LiPo safety: https://gensace.de/products/gea4502s60xt3 ; https://gensace.de/pages/lipo-battery-guide
- Freenove exact board family and GPIO2 LED: https://store.freenove.com/products/fnk0085 ; https://docs.freenove.com/projects/fnk0085/en/latest/fnk0085/codes/C/1_LED.html
- Freenove interface/pinout: https://docs.freenove.com/projects/fnk0085/en/latest/fnk0085/codes/C/Preface.html ; vendor documentation CC BY-NC-SA 3.0, not included.
- DRV8874 TI: https://www.ti.com/product/DRV8874 ; Pololu carrier https://www.pololu.com/product/4035
- 5 V regulator reference: https://www.pololu.com/product/3782
- Molex Micro-Fit specifications: https://www.molex.com/en-us/products/part-detail/430300001 ; https://www.molex.com/en-us/products/part-detail/430310001 ; https://www.molex.com/en-us/products/part-detail/430250200 ; https://www.molex.com/en-us/products/part-detail/430200200
- JST XH: https://www.jst.com/products/crimp-style-connectors-wire-to-board-type/xh-connector/

## Latest internal protection and wiring update

The independent [2S protection qualification](PROTECTION-REVIEW.md) replaces the earlier assumption of an already protected pack. Preferred candidate is the 450mAh Gens ace exact reference + documented independent 2S PCM matching the per-cell threshold; supplier confirmation is required. Native 250mm PF motor lead is kept, or custom shortened wire only after physical mock-up and explicit decision. [Refined routing results and negative outlet tests](../mechanical/electronics/refined/README.md) distinguish individual centerline fit from actual flat cable and connector installation. Internal servo design reduces the projection of the earlier roof candidate; revalidate actual wires against final mounting geometry.
