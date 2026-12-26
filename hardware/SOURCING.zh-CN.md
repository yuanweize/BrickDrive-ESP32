# 国内采购核对记录（2026-12-26）

这不是下单单据。需先明确最终一套设计中的实际商品变体、部件尺寸、电气规格和运输条件。不因低价擅自换成不兼容的版本。

| 项目 | 可核对的信息 | 状态 |
|---|---|---|
| CaDA JV5030 M Pro | [产品规格线索](https://www.klemmshop.de/CaDA-JV5030-Klemmbaustein-Pro-M-Motor?lang=eng)，M 型约 48 × 24 × 24 mm；比旧大马达有显著装配优势 | 淘宝具体同型号、输出轴和线出口未确认；不要把新 JV5073 或无标贴兼容款当成已验收同型号 |
| EMAX ES08MD II | [国内第三方商品索引](https://www.taouq.com/id-7mwp6QDh4t53Xaed7OunzJTMtV-ejZ00KFzoZ9N9W7Ha/) 显示约 ¥54.5 券后；[原厂型号](https://shop.emaxmodel.com/products/emax-es08md-13g-mini-metal-digital-servo-for-rc-model) | 优惠、真伪、具体变体须在淘宝结算前核对；暂不下单 |
| S3 + OV2640 | [国内第三方商品索引](https://www.taouq.com/id-064aOaRt7t8bVwAG44T00Ps2t6-mOZQQNu7mA4b2Z2HY/) 显示带相机开发板约 ¥27；[Freenove FNK0085](https://store.freenove.com/products/fnk0085) 为源代码参考板 | 索引不能证明针脚、镜头或板型完全相同；注意 ¥10 左右常为不含相机/不同板型的起售价 |
| 驱动及稳压 | [DRV8874 原厂芯片](https://www.ti.com/product/DRV8874)、[可核验参考载板](https://www.pololu.com/product/4035)；[5V 参考稳压模块](https://www.pololu.com/product/3782) | 国内兼容模块按接线模式、电流限制、散热和实际尺寸选定；不能仅按“6A”字样采购 |
| 插销、十字轴、线材、接头 | [线束零件表](HARNESS-BOM.csv) 与 [主清单](BOM.csv) | 确认可重复拆装以及实际连接端子的规格再选购；预算包含常见线材，不代表品牌端子实际成交价 |

现有 ¥196–360 只是早期预算范围，不是确认订单总价；新加入的独立电池保护、真实连接器或打印件成本需随着实物选型核算。电子件报价来自第三方索引而非淘宝当前结算页，不作为锁价依据。

电池内置候选：厂商 [GEA4502S60XT3](https://gensace.de/products/gea4502s60xt3)，标称 450mAh / 7.4V / 43×23×13mm / 28g / XT30，德国官方页面 €10.99（不含运费）。不是淘宝成交价；厂商页面充电连接器标为 G-Tech-3P，不应未经核对就按普通 JST-XH 购买。没有文件证明电池内含逐节过放保护或 BMS；必须配独立的有文档的逐节保护和匹配平衡充电器，安装空间、线材与保护电路都纳入门禁。暂不购买。

2026-12-26 复核：德国 [Klemmshop 原 JV5030/JVC5030](https://www.klemmshop.de/CaDA-JV5030-Klemmbaustein-Pro-M-Motor?lang=eng) 显示 €7.00、有现货，GTIN 4260636474033，25cm原厂线缆、角形外壳；只作型号参考，不代表中国成交价。新 V4 支架按 48×24×24mm 角形壳体代理外形，增加了额外装配净空，不能把它当成已经实测原厂克隆样品。原厂线不剪断，用可拆 PF 转接线。 [PF 电气实测资料](https://philohome.com/pf/pf.htm) 为标准两根中心 C1/C2 有刷马达线的依据；CaDA 实物接线必须通过断电通断测量确认。
