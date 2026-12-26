# Release gates / 发版验收表

This project has one intended base architecture, not two sequential purchases. A public source snapshot or prerelease is useful for review and simulation, but is not a hardware or production release until the following gates pass.

| Gate | Required evidence | Status before physical assembly |
|---|---|---|
| Source identity | Public commit and tag hash, complete source and docs, no unrelated/private/vendor assembly CAD | Public tag/commit verify after publish |
| Firmware native tests | C++ safety and pin assignment regressions, local HTTP simulator and browser checks | PASS: native, HTTP and actual portrait/landscape browser tests |
| ESP32-S3 build | Pinned target compile; recorded toolchain/framework versions and binary hash | BLOCKED: official PlatformIO dependency download timeout |
| Component exactness | Exact seller SKU, board schematic, motor rated/loaded current, servo horn, camera and connector dimensions | HOLD |
| Mechanical fit | Verified placement and orientation for all parts, mounting and drivetrain mesh, cable clearance, steering sweep | PARTIAL: V4 angular-shell cradle, internal steering arch and battery cage exact exported meshes pass stock checks; shortened-shaft envelope sweep clears, but actual horn coupling, fastener/retention, protected pack and final cable bend/storage are HOLD |
| Physical commissioning | Supply rails, ADC, cutoff, driver fault, safe reversal, stopped/timeout behavior, temperature, actual FPV | HOLD |
| Arm expansion | Reach, loop safety, mount stability, actual payload, independent supply and arm firmware | Optional / HOLD |

## Procurement / 采购门禁

Order the final motor and driver only after their actual operating current and mechanical arrangement are compatible. The old seven-piece Buggy parts list is not the selected architecture. The compact M-format direct shaft candidate and support kit are provisional; confirm every required connector, support and servo linkage. The separate `hardware/BOM.csv` is a cost estimate, not a fully confirmed purchase order. Do not equate 6A peak silicon rating with 6A continuous carrier output. No manufacturer assembly-fit or guaranteed top speed is claimed.

The [matched paid BricksRC digital instructions](https://bricksrc.com/products/instructions-motorize-lego-42204-fast-and-furious-toyota-supra-mk4buggy-motor-driving) and [free BuWizz route](https://buwizz.com/download-instructions/) are third-party references with distinct motors, steering components and controllers. Buying paid instructions does not grant permission to republish them. Never include third-party CAD or PDFs in a public release archive. Our own shared code, documentation and original CAD retain their stated licenses.

## Confirm the actual build

- [Commissioning checklist](COMMISSIONING.md) separates electrical checks, mechanical mounting, and the final low-speed test.
- [Actual model review](MODEL-REFERENCE.md) records the source geometry and limitations.
- [Optional arm extension](ARM-EXPANSION.md) remains separate and can only be used while stationary.
- When a failed check is corrected, rerun it against the exact release/installed revision. Mark no hosted CI, physical test or binary as passed merely because host simulation passed.

中文：此次如发布仅限公开源码预发布（含模拟器和工程图），不得称为已打样量产、装车成功或电路实测。所有电机、舵机、摄像头、电池、驱动板和线束都须在真实尺寸及实际型号下完成干涉、供电、故障保护验证。机械臂须验证地面抓取、力矩、重心、卡滞和失联保护；其设计与基础车分开。

CI retry: [public standard workflow](https://github.com/yuanweize/BrickDrive-ESP32/actions/runs/51991616696) completed both jobs as failure before any step was listed; no job log was available. Local vendor toolchain/registry download timeout persists. This is not proof of a firmware source compilation failure, and no binary is available.
