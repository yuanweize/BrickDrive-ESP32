# Commission the one selected design

This is commissioning of the same assembly, not successive prototypes. Keep wheels lifted for checks, operate only in a clear area away from pedestrians, pets or traffic. Never drive solely from FPV; keep line of sight.

1. Confirm actual motor voltage/current and module schematic, driver mode/sleep/fault/current-rating and exact Freenove camera pinout. Photograph and measure actual chassis, steering travel, gear path, mounting holes and battery removal clearance. Keep all original parts; no drills/glue.
2. With the drive unplugged use a current-limited bench supply and verify polarity, 5V rail, master switch, fuse, ADC calibration across pack range, reset nSLEEP held low and fault response. Do not charge a pack using an unrelated charger.
3. Check servo pulse/neutral with detached linkage, then fit removable mount and verify clearance at both steering stops. Set only calibrated pulse limits, not maximum advertising angle. No sustained stall tests.
4. Before enabling the firmware drive gate, use a separate current-limited test fixture with the wheels unloaded to verify motor/bridge behavior, then under gentle load. Do not bypass the shipped commissioning lock or connect a stalled motor to an unrestricted pack. Verify correct direction, current limiting, transients, reversal and heating against actual motor and driver/module limits. Do not raise limits just because it stops. Check rear axle/differential gear mesh and free rotation.
5. Verify the camera without motor load; check video and control concurrently. Check Wi-Fi interruption, page background/release and stop behavior, physical power disconnect and driver fault; confirm drive cannot automatically re-arm.
6. Only after these checks, enable the local commissioning flags. Start with low speed, then increase within actual measured current/thermal/mechanical limits. Log actual voltage/current, temperature, linkage endpoints, wheel speed and FPV latency/FPS. Software deadlines are not stopping-distance guarantees.
7. For 2S pack use a matching balance charger outside the vehicle, independent cell protection. Never connect LiPo to 5V signal/logic or raise voltage to 3S.

## Performance calculations, not measured claims

43.2mm tire diameter from [42204 inventory](https://v2.bricklink.com/en-us/catalog/set/42204-1/inventory). Speed = wheel RPM × π × 0.0432 × 60 / 1000 km/h. 500 RPM ≈ 4.07 km/h, 1000 RPM ≈ 8.14 km/h. Real wheel RPM depends on installed ratios and load, not motor nameplate alone. With a 1.0Ah battery, 1A average gives nominal 60 min, 2A gives 30 min; useful runtime is lower. QVGA camera snapshots have a browser-side upper bound of 10 fps before capture and network overhead; measured FPS is still unknown. No production or bench result is implied.
