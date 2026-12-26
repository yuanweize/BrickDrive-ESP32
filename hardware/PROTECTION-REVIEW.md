# Two-cell battery protection — component qualification and wiring

**Procurement remains on hold.** The 2S battery itself is not demonstrably protected. Neither a balance plug nor a C-rating proves cell protection. A controller pack-voltage ADC cannot independently detect an imbalanced cell. The selected *packaging candidate* is Gens ace GEA4502S60XT3 (43 × 23 × 13 mm, 450 mAh, XT30); confirm the charge plug, polarity and actual supplier dimensions before ordering. Its official title says non-G-Tech while specifications mention G-Tech-3P: do not infer mating compatibility. [Official pack](https://gensace.de/products/gea4502s60xt3) · [LiPo safety guide](https://gensace.de/pages/lipo-battery-guide).

## Candidate protection component — one architecture, not qualified parts

Preferred small PCB inquiry: Shenzhen AYAA **PCM-Li02S5-027**, explicitly order the **2S Li-ion/LiPo 8.4 V maximum, 5 A continuous** version, 33.5 × 16 × 3 mm. [Manufacturer product data](https://www.ayaatech.com/product/pcm-li02s5-027-smart-bms-pcm-for-li-ion-li-po-lifepo4-battery-pcm-for-1s-2s-2/). Advertised UV option includes 3.0 V but tolerance on website is ambiguous (±0.8 V printed). Request written supplier confirmation of approximately 3.2 V/cell nominal, ±0.1 V or tighter, per-cell sense, reset/hysteresis, current-limit behavior, short protection, continuous 5 A at installed ambient and board pad/net drawing. Do not buy the default 2.5 V version. Price, minimum order, exact protection variant, PCB pad locations and fit not verified. Envelope CAD is independent bounding geometry (not manufacturing artwork), allows 5mm routing clearance each end.

Documented alternate only if preferred supplier cannot meet the requirements: Enepower MIPCM-2SXP5ABMS, 54 × 12 × 3 mm, 5 A published continuous, configurable parameters, NTC and balancing. [Manufacturer](https://www.master-instruments.com.au/products/65155/MIPCM-2SXP5ABMS.html) · [datasheet](https://www.master-instruments.com.au/file/65155/1/Enepower-MIPCM-2SXP5ABMS.pdf). Default UV 2.5 V is unacceptable as normal cutoff; supplier must configure the higher threshold. No verified price. HCX-PCB-2689 (49 × 8 × .8mm) [datasheet](https://www.mrpositive.co.nz/assets/brochures/PCM2SLIPO.pdf) has 3.00±0.058 V per-cell UV but no specified continuous current; do not treat 8–13 A trip as continuous. Rejected for now. Generic 2S HW/HX “5 A” protection boards lack reliable limits and pad diagrams; do not substitute by sales title.

## Power topology and removable connectors

- Battery XT30 to PCM B+ / B− **main current** inputs, matched shrouded polarity verified. Midpoint B1 takes *sense only* from the documented correct mating balance harness. Do not splice the cells or feed motor current through balance wires. PCM P+/P− then appropriately rated inline fuse, master switch and distribution (DRV8874 VM + 5 V buck). Exact B/P pad mapping depends on selected factory unit; no guessed pin labels.
- Common ground downstream of PCM, separate routed motor and logic branches; no parallel ground bypass around protective FETs. ADC measures protected pack output through 100 kΩ/33 kΩ divider; calibrate via meter. Existing firmware 6.6 V total cutoff is an additional software gate, not independent per-cell protection. The independent physical protector must operate with MCU crashed or power disconnected. Do not use any connected USB supply simultaneously until backfeed isolation verified.
- Charge only with battery removed/disconnected from both main and sense harness, compatible reputable *2S balance charger* using the correct connector. Never charge through ESP or buck. Stop if damaged/swollen/hot; use supervised nonflammable charging area. No assumption that protection unit is charger or balancer.
- Nominal conditional power budget: measured independent JV5030 sample stall 1.8 A at 9 V; 3 A 5 V buck at 6.6 V, 85% efficiency would draw 2.67 A => combination 4.47 A, before transient/variant margins. Pololu #4035 current regulation/thermal envelope is separate; 5 A protection board not automatic safe current approval. Actual battery discharge capability, regulator/servo surge and driver settings must be confirmed. Fuse select only after measured branch current and wire ampacity verified; must interrupt a short within wire and connector ratings.
- Native drive motor factory cable approximately 250 mm per [seller](https://www.klemmshop.de/CaDA-JV5030-Klemmbaustein-Pro-M-Motor?lang=eng). Preserve it, alongside removable mating PF pigtail; standard PF brushed core uses central C1/C2 ([reference investigation](https://philohome.com/pf/pf.htm)), clone wire continuity/polarity must be checked, do not connect outer pins by color assumptions. Excess cable must be retained without sharp bends, pinch points or gear/steering interference; CAD centerline length is not cut length nor evidence there is safe storage for 250 mm factory cable.

## Geometry and production status

No final PCM installed. All dimensions include no cable plugs/strains unless separately modeled. Exact board location, pad orientation, wiring routing and thermal/insulation clearances are outstanding gates; enclosure and clips cannot be released for print until actual boards are measured. Keep vendor documents linked; do not redistribute their artwork or CAD without permission.

## 给淘宝/工厂客服的精确询价（可直接复制；未发送）

你好，想购买 AYAA **PCM-Li02S5-027** 这个型号，用在 2S 7.4V/8.4V 航模 LiPo（Gens ace GEA4502S60XT3 450mAh，主接口 XT30，另有平衡接口）。请确认能否提供以下**同一实物版本**，不要发默认单节 2.5V 欠压版本：

1. 两串电芯分别硬件检测欠压，任意一节欠压都可以独立切断放电，不依赖外部 MCU。希望每节约 3.2V 欠压保护、最低阈值不低于 3.1V，请写明实际欠压阈值、误差、延迟、恢复电压及恢复方式；不要只给总电压阈值。
2. 请提供实际板子 B+/B−/BM（电芯中点）和 P+/P− 的接线示意与照片，确认中点平衡线仅用于采样，不承载电机负载电流。是否共口/分口也请写清楚。
3. 需要在实际封闭小车环境中连续 5A 放电，不是只标瞬间 5A；请写明持续电流对应环境温度、MOS 管导通电阻、过流/短路保护阈值和延时，以及温度保护和故障恢复行为。能否提供测试数据或对应规格书？
4. 是否确实是 33.5×16×3mm？请给包含焊锡、引出线、元件最高点及热缩绝缘的实际尺寸、裸板厚度、焊线方向和线径，最好提供尺寸图。计划搭配独立保险丝和机械开关。
5. 单片购买价格、是否有现货、定制欠压参数是否需起订量/额外费用、发货时间？如果不能满足，请直接推荐同样小体积且有明确规格书的版本，不要用无型号通用板替代。

先确认规格，再决定采购。谢谢。
