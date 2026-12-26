# BrickDrive ESP32

**无线电控、比例转向、车载实时画面的机械组模型车改装项目。** 适配目标 42204 丰田 Supra MK4（810 颗粒），一个高速电机、一块 ESP32-S3 摄像头板、独立数字舵机，无需昂贵专用控制盒。

[English](README.md) · [淘宝采购](hardware/BOM.zh-CN.md) · [硬件接线](hardware/WIRING.md) · [软件](docs/SOFTWARE.md) · [机械装配](mechanical/docs/MECHANICAL.zh-CN.md)

![MIT](https://img.shields.io/badge/license-MIT-36a269) ![ESP32-S3](https://img.shields.io/badge/MCU-ESP32--S3-orange) ![FPV](https://img.shields.io/badge/FPV-local%20Wi--Fi-2d97bc)

**原车型参考：** [42204 Studio 完整模型下载](https://mocs.app/set/42204-fast-and-furious-toyota-supra-mk4) · [在线交互式三维装配](https://brickreseller.com/sets/42204/3d)。车型几何为独立第三方资料，不包含在本仓库 MIT 授权中。

## 动力装配、爆炸图与模块化线束

![V3 加强型支架与真实 LDraw M 马达参考模型](docs/media/README-v3-motor-mount.webp)

![V3 支架爆炸分解](docs/media/README-v3-motor-exploded.webp)

图中使用实际 LDraw 58120 马达参考几何，原创 V3 支架已经过导出网格复核。CaDA 候选实物尺寸仍须确认。[可打印 V3 CAD/STL、分析记录和孔位](mechanical/motor/README.md) · [模型来源署名](docs/media/LDRAW-58120-ATTRIBUTION.md)。

![模块化接线与插头装配示意](docs/media/README-bench-harness.webp)

![Original dimensioned printable electronics fit coupons](docs/media/README-electronics-fit-coupons.webp)

[接线、接头与焊接](hardware/HARNESS.md) · [支架及3D线束](mechanical/electronics/README.md) · [打印校准](mechanical/print/README.md) · [完整装配核对](docs/BUILD-MATRIX.zh-CN.md)。以上是工程模型与接线示意，不是完成实物后的照片。

## 原车后驱与转向保留

![基于测量数据的传动与转向示意图](media/driveline-map.svg)

保留原车后桥差速器、纵向传动和前轮转向机构，通过可拆式适配器驱动原转向输入。此图是功能示意，不是全套组件同时装配验收。

## 唯一选定方案

| 功能 | 设计 |
|---|---|
| 后驱 | 单高速紧凑 M Pro（JV5030 候选）、DRV8874 限流驱动；装配采购待确认 |
| 转向 | EMAX ES08MD II 金属齿数字舵机，连续角度指令 |
| 主控 | Freenove ESP32-S3 WROOM N8R8/N16R8 + OV2640 |
| 摄像头 | 本地 FPV，独立低优先级采集任务 |
| 供电 | 2S 保护电池、保险丝、总开关、5V 3A UBEC |
| 手机 | 直连私有 Wi-Fi，双语触屏控制，无云服务 |
| 安全 | 手动解锁、松手停止、拒绝旧指令、200ms 失联保护目标 |
| 成本 | 早期预算 **¥196–360**；新增保护及实际接头价格待核算 |

![电控架构](media/control-architecture.svg)

## 可拆卸抓取模块

预留四舵机机械臂与夹爪扩展，独立供电、停车后抓取。仍使用同一 S3 主控，规划 I²C 扩展接口，不增加基础版重复采购。[机械、电控及安全方案](docs/ARM-EXPANSION.md)；未来选配，当前固件尚未实现机械臂控制。

## 手机操控

```sh
python3 tools/simulator.py
```

浏览器打开 `http://127.0.0.1:8080` 即可体验真实控制界面的模拟版本。示例摄像画面为生成图，不是实物视频。实际汽车热点直连后访问 `http://192.168.4.1`，无需家用路由器或互联网。在普通 HTTP 下不保证完整 PWA 安装能力。

<p align="center"><img src="docs/preview-landscape.webp" width="900" alt="真实横屏控制台模拟器截图"><img src="docs/preview.webp" width="300" alt="真实竖屏控制台模拟器截图"></p>

## 固件、装配、采购

```sh
pio run -d firmware
```

先阅读[接线](hardware/WIRING.md)和[调试指南](docs/COMMISSIONING.md)。实际电机规格、驱动持续电流、转向限位和电池尺寸必须确认。固件默认调试锁定。

- 历史包络研究：[Blender 装配](mechanical/cad/packaging-concept.blend)、[爆炸图](mechanical/cad/exploded-concept.blend)、[GLB 三维](mechanical/cad/packaging-concept.glb)
- [束带托架](mechanical/cad/strap-tray-mm.stl)、[舵机试装板](mechanical/cad/servo-fit-coupon-mm.stl)、[参数化生成器](mechanical/cad/generate.py)
- [机械装配与支架](mechanical/docs/MECHANICAL.zh-CN.md)、[淘宝采购参考](hardware/BOM.zh-CN.md)、[源码及协议](docs/SOFTWARE.md)

本仓库内原创三维文件只是电控组件布局研究，不是 42204 原车。已导入 810 个零件，数字模型轴距 160 mm。真实网格检测显示原车不支持大 Buggy 直接装入；更紧凑的 M Pro 前置方案已找到零表面相交候选，V3导出支架、四孔销及两条绑带均通过静态检查，舵机固定、电池保护、真实线束及实物装配继续待核验。详细几何请使用上述 Studio 模型，参见[模型来源与采购复核](docs/MODEL-REFERENCE.md)。原七件 Buggy 清单已不作为采购依据；当前根据实际轴长与支架确认通用零件。独立三线舵机仍需测量连杆与支架。保留原始零件，尽量不剪、不钻、不胶粘。

## 验证

[分步安装与测量指南](docs/INSTALLATION.zh-CN.md) · [发版门禁与装配验收表](docs/RELEASE-GATES.md)：当前仅为源码及工程设计，未通过实际安装、电流和实机验收前不标为可直接组装或量产。

本地 C++ 控制安全、GPIO 冲突检查、HTTP 模拟器、JavaScript、实际 Chromium 手机界面及 CAD 几何检查通过；S3 固件目标编译受 Arduino 依赖下载阻塞，未生成可刷写二进制。实物安装与性能尚待测试。[软件验证记录](docs/software-validation.md) · [工程记录](docs/ENGINEERING-RECORD.md)。

## 许可

独立原创代码、模型和文档采用 [MIT](LICENSE)；LDraw参考渲染及第三方权利另行注明。独立个人工程，与 LEGO/Toyota/BricksRC/BuWizz 及相关厂家无关联。第三方工具维持各自许可证，公开参考已注明出处，不转载原厂 CAD 或付费说明。

当前可打印动力支架：[V3 CAD/STL](mechanical/motor/README.md)。
