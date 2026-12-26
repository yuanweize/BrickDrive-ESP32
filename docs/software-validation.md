# Software verification — final S3 design

| Check | Result |
|---|---|
| Native C++ safety state machine (`-Wall -Wextra -Werror`) | PASS: explicit neutral arm, timeout lock, no automatic rearm, reversal ramp, supply and driver faults, sequence rejection and timer wrap |
| Native pin assignment | PASS: no duplicate GPIO, reserved USB/strap/PSRAM GPIO avoided, camera/motor/servo LEDC timers distinct |
| Loopback simulator HTTP integration | PASS: origin, arm, drive, anti-replay, timeout, no automatic rearm, stop |
| Actual Chromium 131 browser, 390×844 mobile viewport | PASS: simulator notice, generated FPV demo toggle, explicit arm, bounded 30% throttle, pointer release stop, language switch, E-STOP, no horizontal overflow or page errors |
| JS syntax / embedded C++ header generation | PASS |
| ESP32-S3 Arduino target firmware | NOT VERIFIED: Arduino framework download blocked by repeated timeout and HTTP 403 responses from package mirrors; no target binary generated. |
| Physical hardware | NOT TESTED: commissioning lock mandatory; actual motor/servo current, polarity, ADC calibration, stopping distance, thermal performance, camera latency/FPS unmeasured. |

`docs/preview.webp` is a real screenshot of running simulator interface, including an original SVG demo camera frame. It is not a physical-car capture or CAD render. Reproduce tests using [SOFTWARE.md](SOFTWARE.md).

**2026-12-26 recheck:** integrated native safety/GPIO and loopback HTTP checks passed. Exact Arduino 2.0.17 official source confirms the reviewed camera configuration members and WebServer/LEDC calls. New target build attempts were blocked before compilation by S3 Xtensa and Arduino package downloads timing out or returning HTTP 403. No binary exists.
