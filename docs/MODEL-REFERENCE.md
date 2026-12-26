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
