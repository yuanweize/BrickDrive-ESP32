# Firmware and control interface

**Single final engineering design: Freenove ESP32-S3 WROOM camera N8R8/N16R8 + OV2640, one brushed Buggy drive motor, DRV8874 PH/EN bridge, standard RC servo.** The firmware is deliberately locked until calibration and steering commissioning. No physical car test or measured frame rate is claimed.

## Build and preview

- PlatformIO Espressif32 6.10.0, Arduino 2.x, generic S3 DevKitC board profile configured for QIO flash, OPI PSRAM and conservative 8 MB common flash layout. The 16 MB variant uses the same layout. Run `pio run -d firmware`; USB serial/upload `pio run -d firmware -t upload`. This target build awaits successful Arduino framework download; no prebuilt binary supplied.
- `python3 tools/simulator.py` then visit `http://127.0.0.1:8080`. It binds loopback and has no hardware adapter. `python3 tests/simulator.py` runs actual HTTP tests. `g++ -std=c++17 -Wall -Wextra -Werror -I firmware/include tests/safety.cpp -o /tmp/brickdrive-safety && /tmp/brickdrive-safety` runs the safety state machine; replace safety.cpp and executable basename with pins.cpp/pins to check collisions. `node tests/browser.cjs` requires Playwright + Chromium; set CHROMIUM_PATH if needed. `node --check web/app.js` checks syntax. `tools/embed.py` embeds the controller in ESP flash.
- Browser on `http://192.168.4.1` is not a trusted HTTPS origin; full offline/PWA installation is not guaranteed. Browser shortcut works. Simulator manifest/service worker cache shell only, not hardware API or camera. No BLE or WAN control.

## Pin assignment and electrical behavior

| GPIO | Signal |
|--|--|
| 21 | DRV8874 EN PWM 15 kHz, LEDC timer 1/channel 2 |
| 42 | DRV8874 PH direction |
| 40 | DRV8874 nSLEEP, external pull-down mandatory |
| 39 | DRV8874 nFAULT, 3.3 V pull-up |
| 41 | RC servo 50 Hz, LEDC timer 2/channel 4 |
| 1 | pack ADC 100k/33k divider + 100nF |
| 2 | reserved for optional IPROPI; no current measurement implemented |
| 4,5,6,7,15,13 | camera SCCB SDA/SCL, VSYNC,HREF,XCLK,PCLK |
| 11,9,8,10,12,18,17,16 | camera D0..D7 respectively |

Camera uses LEDC timer0/channel0; SD unavailable (conflicts); USB GPIO19/20, straps 0/3/45/46, and OPI PSRAM GPIO35..37 excluded. Vendor pinout must match the specific board. Driver must expose PH/EN mode selection and fault/sleep/current-limit terminals; set PH/EN per exact carrier schematic. DRV8874 headline 6A peak is not continuous current rating. Adjust VREF/current limit with documented module sensing and actual motor measurements, including stall and thermal testing. Current cannot be inferred from PWM. Use external physical switch, fuse, protected 2S battery (8.4V max), approved balance charger, 5V 3A UBEC for logic and servo, common ground and carefully rated harness/connector. Never feed pack voltage into ESP 5V pin or servo.

## Commissioning

1. Copy firmware/include/config.example.h to config.local.h (ignored). Set unique WPA2 password or random per boot via USB UART. AP serves only one station. Keep power stage disconnected during initial checks.
2. Calibrate ADC scale 4030 candidate via DMM at multiple pack voltages. Low guard 6600mV loaded; high guard 8500mV. Raw plus filtered check, physical protection remains required. Uncalibrated battery displays —.
3. Steering servo starts at candidate 1200–1800 µs, center 1500 µs; validate horn/linkage direction, current, mechanical clearance, endpoints and neutral with wheels raised and current-limited power supply. Set battery and steering commissioning flags only after these checks; keep BRICKDRIVE_DRIVE_VALIDATED=0 until drive checks pass. Full steering command maps continuously to pulse width, not actual angle. On disarm the motor sleeps and verified servo returns to commanded center. The physical switch disconnects servo supply too. 
4. Validate motor rotation/direction, current and safe reversal independently. Control uses an independent high-priority 10ms actuator task and ESP task watchdog. At timeout/disarm or fault, nSLEEP low and PWM zero. nFAULT latched until restart. External nSLEEP pull-down guards reset; no independent external watchdog in prototype. 200ms timeout is software target, not measured stopping distance.

## Local FPV

OV2640 JPEG QVGA uses a PSRAM framebuffer. A separate low-priority capture/HTTP task serves `http://192.168.4.1:81/frame` and never runs motor control. One requested frame at a time; the UI waits ~105ms after completion, with a design target around 8–12 fps only if capture and Wi-Fi throughput permit (not measured). There is no audio; the camera toggle is client-side and stops fetching when hidden. The primary control server listens on port 80. The camera's separate service cannot block the actuator task; shared Wi-Fi congestion may still delay control and cause fail-safe stop. Camera disabled/unavailable is explicit. AP-local only, no WAN or remote endpoint; do not drive beyond sight or expose camera to others without permission.

## Protocol

GET /api/status JSON: mode,armed,ready,fault,throttle,steer,battery_mv,camera. POST /api/session generates random token and disarms prior session. POST /api/control form token,seq,arm,held,engage,throttle,steer; monotonic seq, -100..100. Same-origin validation, no CORS, AP mode only. Neutral engage=1 explicit arm; later heartbeats cannot rearm after timeout. Touch release/blur/background/STOP disarms. Client sends ~50ms heartbeats one in flight. Firmware checks freshness at 10ms, stops at 200ms; power and fault check independent of browser. Reversal ramps through zero. No encoders: command percentages are not measured speed or angle. Camera simulator displays generated demo graphic, not real imagery. 

## Sources and dependencies

- Vendor camera pinout: https://docs.freenove.com/projects/fnk0082/en/latest/fnk0082/codes/C/Preface.html#cam-pin
- Espressif camera driver: https://github.com/espressif/esp32-camera (Apache-2.0)
- PlatformIO Espressif32: https://github.com/platformio/platform-espressif32/tree/v6.10.0 (Apache-2.0)
- Arduino-ESP32: https://github.com/espressif/arduino-esp32 (LGPL-2.1, bundled WiFi/WebServer/camera driver)
- TI DRV8874: https://www.ti.com/lit/ds/symlink/drv8874.pdf
- Python simulator uses standard library; optional Playwright Apache-2.0. No third-party model/media assets bundled.

## 中文说明

最终单一方案：Freenove ESP32-S3 摄像头开发板＋OV2640，单 Buggy 有刷驱动电机＋DRV8874，独立标准 RC 转向舵机，2S 保护电池＋5V 3A UBEC。手机连接汽车热点后访问 192.168.4.1，无需路由器或云服务器。双指触摸控制、油门限幅、紧急停止、断线200ms停车、FPV本地预览。摄像头独立任务/端口，低优先级，实机帧率待测。默认固件调试锁定；需实测电压、舵机端点及电机电流后方可开启。实际车速、转向角度没有传感器反馈，不作虚假显示。普通 HTTP 不是完整可信 HTTPS PWA；浏览器添加主屏幕快捷方式即可。模拟画面不是实际拍摄的画面。
