# Software release audit — source-only prerelease

| Check | Result |
|---|---|
| Native C++ safety state machine with warnings as errors | PASS: explicit neutral engage, expiry, no automatic rearm, expired packet arriving before the next actuator tick, sequence rejection, reversal ramp, supply and fault gates, timer wrap |
| Native pin checks | PASS: no duplicate GPIO, USB/strap/PSRAM GPIO avoided, independent motor/servo LEDC timers |
| Actual loopback simulator HTTP integration | PASS: origin, arm, drive, anti-replay, timeout, no automatic rearm, slow-client isolation, stop |
| Real headless Chromium 131 portrait 390×844, landscape 844×390 | PASS: simulator notice, generated FPV demo toggle, no horizontal/vertical overflow, safe settings locking, simultaneous independent touches, bounded steering and throttle, release disarm/zero, language, E-STOP, control network loss lease expiry, no page errors |
| JS syntax and generated embedded C++ source | PASS |
| BOM arithmetic, CAD report and GLB header checks | PASS (host checks; not physical assembly proof) |
| Arduino ESP32-S3 target build | NOT VERIFIED: fresh PlatformIO Core 6.2.0 installed; official espressif32 6.10.0 platform package installation timed out at 120 seconds. Previous toolchain/framework attempts timed out or HTTP 403. No binary generated. |
| Hardware and camera latency/FPS | NOT TESTED: all commissioning gates remain off in default config. |
| Optional pickup expansion | DESIGN ONLY: no pickup firmware, settings/UI, interlock or device tests. |

The two screenshots [portrait](preview.webp) and [landscape](preview-landscape.webp) are actual browser captures (2× device pixel ratio) of the loopback simulator. The FPV panel uses an explicitly labeled original generated demo image, not live camera footage. Battery voltage is simulated. Reproduce host checks with `bash tools/check.sh` and the real browser checks with `node tests/browser.cjs` after installing Playwright and Chromium (set CHROMIUM_PATH if required). No release asset should be represented as a verified firmware image or production-ready assembly.
