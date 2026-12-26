# BrickDrive ESP32

**A camera-equipped, proportional wireless retrofit for Technic model cars.** Designed around the 810-piece 42204 Toyota Supra MK4, one high-speed drive motor, ESP32-S3 with local FPV and a digital steering servo. No proprietary control hub or cloud account.

[中文](README.zh-CN.md) · [Hardware](hardware/WIRING.md) · [BOM](hardware/BOM.zh-CN.md) · [Software](docs/SOFTWARE.md) · [Mechanical](mechanical/docs/MECHANICAL.md)

![MIT](https://img.shields.io/badge/license-MIT-36a269) ![ESP32-S3](https://img.shields.io/badge/MCU-ESP32--S3-orange) ![FPV](https://img.shields.io/badge/FPV-local%20Wi--Fi-2d97bc)

**Exact set reference:** [42204 Studio model (download)](https://mocs.app/set/42204-fast-and-furious-toyota-supra-mk4) · [Interactive 3D assembly](https://brickreseller.com/sets/42204/3d). The set geometry is a separate third-party reference, not bundled or covered by our MIT license.

## Mechanical assembly & modular wiring

![V4 motor cradle with photo-derived CaDA JV5030 reference](docs/media/motor-v4-assembly.webp)

![V4 original cradle exploded view](docs/media/motor-v4-exploded.webp)

The current images use the independent photo-derived CaDA JV5030 exterior with the exact original V4 cradle, not the earlier rounded LDraw proxy. [Printable V4 CAD and tolerance evidence](mechanical/motor/v4/README.md) · [Internal steering mount](mechanical/steering/README.md). Historical LDraw reference attribution remains [available](docs/media/LDRAW-58120-ATTRIBUTION.md).

![Modular bench harness assembly illustration](docs/media/README-bench-harness.webp)

![Original dimensioned printable electronics fit coupons](docs/media/README-electronics-fit-coupons.webp)

![Photo-derived independently modeled components at relative scale](docs/media/component-library.webp)

<p align="center"><img src="docs/media/servo-detail.webp" width="48%" alt="EMAX servo detail"><img src="docs/media/camera-detail.webp" width="48%" alt="Freenove camera board detail"></p>

[Editable component models and sources](mechanical/components/README.md).

[Harness, connectors and soldering](hardware/HARNESS.md) · [Original holders and 3D wiring models](mechanical/electronics/README.md) · [Fit calibration and print check](mechanical/print/README.md). These are engineering assemblies and reference renders, not photographs of a completed physical retrofit.

## Drivetrain and steering architecture

![Measured drivetrain and steering schematic](media/driveline-map.svg)

The stock rear differential, longitudinal drive and original front steering are retained. The servo actuates the original steering input mechanically; the diagram is a functional schematic, not a simultaneous packaging test.

## Single selected configuration

| Feature | Design |
|---|---|
| Drive | Compact high-speed M Pro format (JV5030 candidate), DRV8874 regulated bridge; purchase pending fit |
| Steering | Internal EMAX ES08MD II digital RC servo; original lower rack preserved; horn coupling pending |
| Controller | Freenove ESP32-S3 WROOM camera N8R8/N16R8 + OV2640 |
| FPV | Local JPEG camera preview, separate low-priority capture service |
| Power | Protected 2S battery, physical switch/fuse, 5V 3A UBEC |
| Interface | Touch control in mobile browser; direct local WPA2 Wi-Fi; Chinese/English |
| Safety | Neutral arm, touch dead-man, stale sequence rejection, 200ms timeout target, fault and voltage protection |
| Budget | CNY 196–360 earlier baseline; updated protection/connector quote pending |

![Control architecture](media/control-architecture.svg)

## Optional pickup expansion

Reserve a detachable four-servo gripper module, with a separate power rail and stationary-only pickup mode. The same S3 controller can use a planned I²C expansion header. See [mechanical and electrical expansion plan](docs/ARM-EXPANSION.md). This is an optional future accessory, not implemented base firmware.

## Preview the actual control interface

```sh
python3 tools/simulator.py
```

Open `http://127.0.0.1:8080`. The real browser UI includes a clearly identified synthetic camera demo frame and does not access motors. On hardware connect directly to the car's private Wi-Fi and visit `http://192.168.4.1`; no router, internet or subscription needed. Full PWA installation is not guaranteed over plain HTTP.

<p align="center"><img src="docs/preview-landscape.webp" width="900" alt="Actual landscape cockpit simulator screenshot"><img src="docs/preview.webp" width="300" alt="Actual portrait cockpit simulator screenshot"></p>

## Firmware & mechanical design

```sh
pio run -d firmware
```

Use the exact module variants and follow the [wiring](hardware/WIRING.md) and [commissioning](docs/COMMISSIONING.md) guides. The default firmware commissioning lock prevents motor operation. Real motor current, steering endpoints, thermal load and camera latency require measurement.

- Historical envelope study: editable [Blender assembly](mechanical/cad/packaging-concept.blend), [exploded view](mechanical/cad/exploded-concept.blend) and [GLB](mechanical/cad/packaging-concept.glb)
- [Strap tray STL](mechanical/cad/strap-tray-mm.stl), [servo fit coupon STL](mechanical/cad/servo-fit-coupon-mm.stl), [parametric generator](mechanical/cad/generate.py), [geometry report](mechanical/cad/geometry-report.json)
- [Mechanical measurements & install](mechanical/docs/MECHANICAL.md), [procurement table](hardware/BOM.csv), [protocol and software](docs/SOFTWARE.md)

The included original CAD is only an independent component packaging study; it is not the 42204 car. Private import resolved 810 part placements and a 160 mm wheelbase. True mesh checks rejected a drop-in Buggy motor; the compact M-format front driveline candidate has zero stock surface crossings after the identified fake-engine group is omitted in CAD. V4 expanded angular-motor cradle, four anchor probes and two strap paths pass static checks. Horizontal servo between the seats preserves the lower steering chain and removes roof protrusion. Actual horn coupling, connector clearance, battery protection and retention remain gated. Use the linked Studio assembly for detailed set geometry. See [model reference and procurement review](docs/MODEL-REFERENCE.md). The old seven-part Buggy list is historical, not the current shopping list. The candidate direct 3L shaft and cradle must be verified before buying.

## Verification

[Step-by-step installation and measurement guide](docs/INSTALLATION.md) · [Release gates and assembly readiness](docs/RELEASE-GATES.md). The design is a source-preview configuration until target build, exact component selection, mechanical fit and physical commissioning pass.

Native safety and pin checks, loopback HTTP integration, JavaScript syntax, actual mobile Chromium UI and CAD geometry checks passed. The S3 target build is **not verified** because the Arduino framework package mirror was unavailable. No hardware binary or physical test results supplied. See [software verification](docs/software-validation.md) and [engineering record](docs/ENGINEERING-RECORD.md). Run `bash tools/check.sh` for repeatable host checks. Manual CI workflow provided, not claimed green.

## Acknowledgments & licensing

Independent hobby engineering, not affiliated with LEGO, Toyota, BricksRC, BuWizz, Espressif or Texas Instruments. Original independently authored source, models and docs are [MIT licensed](LICENSE). LDraw reference render attributions and third-party rights are separate. Third-party dependencies retain their own licenses. Sources in [mechanical guide](mechanical/docs/MECHANICAL.md) and [hardware guide](hardware/WIRING.md). No proprietary CAD, paid instructions or product photographs redistributed.

Current printable drive mount: [V4 original CAD and STL](mechanical/motor/v4/README.md) · [Steering arch](mechanical/steering/README.md) · [Battery cage](mechanical/battery/README.md).
