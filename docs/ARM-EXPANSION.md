# Optional light-object pickup module / 可拆卸轻物抓取扩展

One controller, two mutually exclusive operating modes: **DRIVE** and **PICK**. The RC/FPV car remains the base configuration. The arm is a future detachable accessory, not a second car or an extra compulsory purchase. This document defines a reserved interface and commissioning plan; no physical gripper or feedback sensors have been tested. Arm firmware, UI and interlocks are not implemented.

## Forward folding mechanical concept

The prior short roof concept is superseded by a front chassis-supported arm. Use a removable 8 mm Technic-grid crossmember connected to both rails, not the decorative fascia, roof or wing. Stock geometry shows eight fascia/fastener part envelopes obstruct the candidate support path; their temporary omission in the private render is not approval to remove them. A reversible load-bearing mount remains **HOLD**.

| Geometry | Study value |
|---|---:|
| Shoulder–elbow / elbow–wrist | 50 / 56 mm |
| Shoulder axis / front of vehicle | X −166 / −148.81 mm |
| Gripper target | X −223 mm, Z 9 mm |
| Reach in front of nose at target | 74.2 mm |
| Base yaw range | ±32° |
| Studied stow | shoulder 78°, elbow −145° |

Four positional servo channels: base yaw, shoulder pitch, elbow pitch, gripper. The jaw is a low-force toy-object gripper, no active wrist-pitch joint. The mathematical inverse kinematic example can be reproduced with `python3 tools/arm_workspace.py`. It never controls hardware.

243 discrete moving-arm poses had zero stock-car envelope overlap in the sampled test, minimum ground clearance only 1.5 mm; corrected folded gripper-to-platform sampled clearance 9.864 mm. 982 filtered low-height poses spanned roughly X −262 to −161mm and Y ±51mm. This is a conservative discrete envelope study, not solid/continuous collision proof or guaranteed workspace. Servo housings, link interference, cable bend, physical ground variation and hard stops still need testing.

The calculated arm mass is 77.6g using assumed masses. A 30g object and 300g front-heavy car (CG X−35mm) leaves only 3.35mm static front-tip margin. Actual mass and center of gravity must be measured after installing powertrain and battery. Begin with unloaded low-force movement, then at most a 10g toy object until stability and mechanical support are established. The 10–30g payload is a planning target, not a guarantee. Never drive while manipulating. Keep arm stowed/removed for normal driving, provide passive stop/support and rounded soft pads.

## Electrical interface reservation

For the currently documented Freenove ESP32-S3 WROOM camera board only, reserve an optional 6-pin logic header, separate from the existing motor/servo/camera pins. Candidate mapping:

| Header | ESP32-S3 | Function |
|---|---|---|
| 1 | GND | Common reference |
| 2 | 3.3V | I²C logic only, not servo power |
| 3 | GPIO14 | SDA |
| 4 | GPIO47 | SCL |
| 5 | GPIO38 | Active-low output enable (OE), default HIGH via verified external pull-up |
| 6 | Reserved / keyed | Do not connect before final mechanism review |

GPIO14 and GPIO47 are available in the documented breakout, but exact board variant and pin access must be checked. GPIO38 is also connected to the microSD interface: **no SD card installed, no SD peripheral initialization**, verify board pull networks and OE state at reset. GPIO48 is intentionally avoided because the onboard RGB LED uses it. GPIO35–37 remain PSRAM, native USB19/20, UART43/44, and straps0/3/45/46 are unchanged. Existing GPIO39/40 also remain exclusively in the vehicle motor interface, with SD disabled.

Use a PCA9685 breakout (3.3V VCC and 3.3V pullups, address 0x40 unless verified otherwise, 50 Hz) for four expansion servos; channels 0–3 yaw, shoulder, elbow, gripper. No board with an unavoidable OE pull-down: check cold-reset, reset, cable-unplug state before connecting the arm. Fit a separate, switched/fused 5V supply sized from **simultaneous measured servo peak currents**; a 3–5 A BEC is only an initial sizing candidate. Do not feed the servo rail from MCU 3.3V, or back-feed USB. Use a removable rated power connector, correct polarity, common ground and appropriate decoupling. A physical dead-man / cutoff is required. Existing drive + steering 5V regulator remains independent; ensure total protected pack rating covers combined loads. The accessory is not hot-pluggable.

## Control state model (future implementation)

The existing drive firmware is unchanged. Extending it must keep the original independent actuator watchdog and neutral explicit arming. Default arm outputs disabled, no auto motion or auto-rearm.

| State | Traction | Arm |
|---|---|---|
| Drive mode | Only neutral-armed and dead-man-held | Mechanically stowed; accessory OE disabled |
| Pick mode | Hardware driver nSLEEP low, commanded neutral; operator verifies stationary | Explicit arm-enable, bounded joint movement |
| Fault, disconnect, page hidden, power loss | Disabled | Disable output and cut accessory power safely; do not assume braking/holding; passive stow/support |

In the future mobile controller, keep FPV, give a separate Pick page with low-speed joint controls, bounded commands, gripper open/close, explicit arm-enable and STOP. Do not infer joint position from PWM. For repeatable closed-loop pickup, add measured joint position, object sensing/limits as a separate task; no autonomous grasping is claimed. Command timeout, stuck network, drive/arm mutual exclusion, power-start transient, loss of holding torque and trapping risks must be checked. The base firmware has no arm-control endpoint yet.

## Parts for future purchase (not in base BOM)

- Small positional 4.8–6V servo ×4 (e.g. TowerPro MG90S metal gear, manufacturer 13.4 g each), not continuous-rotation types. Actual torque/current and signal thresholds must be checked for every clone.
- PCA9685 servo controller with exposed OE; 3.3V I²C bus; 50Hz servo mode.
- Rated 5V arm BEC, fuse, removable power/logic harness and a physical cutoff.
- Original lightweight printable links, gripper, removable chassis crossmember, screws/soft pads and passive stow/support. Do not order generic full-size 4-axis metal arm kits for a 300 mm car.

The arm base, linkage and motor placement remain design studies until actual stock geometry, supports and selected motor are checked.

## Sources
- [TowerPro MG90S](https://towerpro.com.tw/product/mg90s-3/) (mass and ratings)
- [NXP PCA9685](https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf) (output enable and bus)
- [Adafruit PCA9685 pinouts](https://learn.adafruit.com/16-channel-pwm-servo-driver/pinouts) (logic/power separation)
- [Freenove GPIO and camera reference](https://docs.freenove.com/projects/fnk0082/en/latest/fnk0082/codes/C/Preface.html)
- [Actual 42204 digital geometry analysis](MODEL-REFERENCE.md)

## 中文摘要

只预留一套扩展接口，现有遥控车无需增加第二块主控。可拆卸机械臂推荐底座旋转、肩、肘、夹爪四个小舵机，通过 PCA9685 扩展，独立 5V 舵机供电。目标仅为抓取 10–30 克小积木等轻物，车辆停稳才允许抓取；重心、安装、夹持、供电以及失联保护需实机验证。现阶段只准备架构及预留，不购买、不默认为已实现。具体引脚见上表。

## Editable study model

[Original arm-only Blender concept](../mechanical/arm/original-arm-study.blend) and [model scope](../mechanical/arm/original-arm-study.json). The 21-mesh-object scene is independent of the third-party car and component geometry. It illustrates the detachable base, links, pivot housings and rounded gripping fingers; it is not dimensionally finalized, a printable linkage kit, or a tested robotic arm.
