# Final selected design — module wiring

![Bench connection reference](../media/bench-wiring.svg)

One compact M-format high-speed brushed motor candidate, DRV8874 current-regulated PH/EN driver, EMAX ES08MD II digital RC steering servo, Freenove ESP32-S3 WROOM OV2640 N8R8/N16R8, protected 2S battery. This is a toy. Verify actual module schematics and connectors before wiring.

| Rail | Reference connection |
|---|---|
| 2S pack | Factory protected balanced pack, or independently documented per-cell physical cutoff for the selected RC pack; use rated removable connector, accessible master switch and inline fuse selected from actual wiring/load. 8.4V maximum; independent cell protection. |
| VM | Protected pack to DRV8874 supply, common GND, appropriate local ceramic and bulk capacitors according to carrier and TI datasheet. Verify braking overshoot. |
| 5V | Separate regulated 5V 3A UBEC to camera board and servo, common GND. Verify peak servo/camera load, decoupling and no backfeed when USB is connected. |
| Drive | Bridge outputs to verified two motor winding contacts. Do not assume the PF extension wire colors or connect power contacts to outputs. |
| Steering | Standard three-wire servo: regulated 5V, GND, 3.3V PWM signal. Verify input threshold and pin order. No PF four-wire differential signalling. |

| GPIO | Signal |
|---:|---|
|21|DRV8874 EN PWM 15 kHz, LEDC timer 1/channel 2|
|42|DRV8874 PH direction|
|40|nSLEEP, external 10k pull-down|
|39|nFAULT, external 10k pull-up to 3.3V|
|41|RC servo 50 Hz, timer 2/channel 4; 1200–1800 µs candidate|
|1|100k/33k 1% battery ADC divider, 100nF; 8.4V → 2.084V; calibrate|
|2|reserved onboard Freenove LED; leave unconnected, **no current telemetry**|
|4,5,6,7,15,13|Camera SCCB SDA/SCL, VSYNC,HREF,XCLK,PCLK|
|11,9,8,10,12,18,17,16|Camera D0…D7|

Camera LEDC timer0/channel0 reserved; no SD card (GPIO conflicts); leave USB 19/20, UART 43/44, straps 0/3/45/46 and PSRAM 35–37 as required. Use only a compatible camera board whose headers expose the listed GPIO. Match PH/EN PMODE configuration to the exact carrier. A 6A peak rating is **not** a continuous motor rating; tune VREF/current limiting only after checking the exact module and motor, actual wiring, supply and thermal capacity. Start at conservative limits; do not bypass current limit or assume an unknown 5292 clone draws the same current as another. If the selected motor exceeds the module's validated capacity, hold installation rather than using an unsafe configuration. Do not increase to 3S. No sensor feedback for wheel speed/angle; software command is not measured motion.

- [TI DRV8874 datasheet](https://www.ti.com/lit/ds/symlink/drv8874.pdf)
- [Freenove camera pinout](https://docs.freenove.com/projects/fnk0085/en/latest/fnk0085/codes/C/Preface.html)
- [EMAX ES08MD II](https://shop.emaxmodel.com/products/emax-es08md-13g-mini-metal-digital-servo-for-rc-model)
- [LEGO 42204 instructions](https://www.lego.com/en-us/service/building-instructions/42204)
- [BricksRC public parts list](https://bricksrc.com/products/instructions-motorize-lego-42204-fast-and-furious-toyota-supra-mk4buggy-motor-driving)

[Software](../docs/SOFTWARE.md) · [Commissioning](../docs/COMMISSIONING.md)

[Complete harness, connectors and soldering instructions](HARNESS.md) · [Detailed connector and wire BOM](HARNESS-BOM.csv).
