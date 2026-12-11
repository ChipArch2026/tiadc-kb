---
type: paper
ti_id: TI066
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2011
author: "Manar El-Chammas; Boris Murmann"
architecture: "8路5b Flash TI-ADC；背景统计时偏检测；片上延时修正、片外数字后端"
channels: 8
channel_scope: "8路交织Flash子ADC；12 GS/s总采样率"
fs_gss: 12
resolution: 5
process: "TSMC 65 nm GP"
sndr_db: "27.5 dB @10 MHz；25.1 dB @6 GHz Nyquist；8 GHz校准增益约12 dB"
sfdr_db: "校准后8 GHz频谱由约−31 dBc三次谐波限制；校准skew杂散降低10–30 dB"
power_mw: 81
power_scope: "不含数字backend、I/O cells和输入clock buffer"

pdf_pages: "2, 4, 8–9"
evidence_level: 核心图文已读（关键图与表已核，不是逐页全文精读）
tags: [paper, ti-adc, literature-review, calibration]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
calib_mode: "background"
research_group: "伯克利_斯坦福_UCLA"
circuit_modules: ["比较器与异步SAR", "交织时钟与时偏调节"]
mismatch_focus: ["timing_skew"]
paper_id: TI066
---
# A 12-GS/s 81-mW 5-bit Time-Interleaved Flash ADC With Background Timing Skew Calibration

> [!success] 原PDF系统图、背景skew校准和实测频谱/表格已渲染并目视核对。本文按PDF物理页编号；核心图文级分析不代表逐页全文精读。

## 文献信息

- **TI编号**：TI066
- **作者**：Manar El-Chammas; Boris Murmann
- **刊物/年份**：JSSC / 2011
- **原PDF**：（PDF物理页2、4、8–9；印刷页839、841、845–846）
- **架构**：8路5b Flash子ADC，总采样率12 GS/s；校准比较器提供时间参考，各通道延时线完成采样修正
- **相关入口**：[[JSSC 2011 El-Chammas 12GSps Flash TI-ADC#TI066|逐篇总表]] · TI-ADC 论文总表：结构与指标 · [[00-从这里开始]]

## 结构与时偏校准

Fig. 1（PDF p.2，印刷p.839）显示8路Flash子ADC、各路采样延时调节与校准控制；数字backend在图中标为片外。Fig. 8（PDF p.4）说明双路算法示意使用辅助ADC；在N=8实现中，论文采用一个额外校准比较器以及逐路delay line，校准比较器循环形成各子ADC的理想采样时刻参考。数字端依据输入统计量估计通道时间误差，硬件再调节片上各通道delay line。不要把“片上延时控制”误写为“完整数字估计链片上”。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 实测收敛、频谱与条件

| 项目 | 原文数据 | 证据 |
|---|---:|---|
| 工艺/面积/电源 | TSMC 65 nm GP；0.44 mm²；1.1 V | Table I，PDF p.9 |
| 标称分辨率/速率 | 5b；12 GS/s | Table I，PDF p.9 |
| SNDR | 27.5 dB @10 MHz；25.1 dB @6 GHz Nyquist | Table I与Fig. 30，PDF p.9 |
| 输入范围/输入电容 | 590 mV full-scale；1.1 pF | Table I，PDF p.9 |
| 功耗 | 81 mW；不含数字backend、I/O cells、输入clock buffer | Table I及正文，PDF p.9 |
| FoM | 0.35 pJ/conv-step低频；0.46 pJ/conv-step Nyquist | PDF p.9 |

在8 GHz输入、12 GS/s下，使用50万样本/校准周期时，SNDR由约12 dB升到约24 dB，约20周期、160 ms收敛；改用5万样本约16 ms，但各周期SNDR波动超过3 dB（Fig. 25–27，PDF p.8）。校准后8 GHz频谱中skew杂散下降10–30 dB，SFDR由三次谐波约−31 dBc限制（Fig. 29，PDF p.8）。Fig. 30显示高输入频率下相对未校准约12 dB改善；低频处skew影响小。PDF p.9计算残余skew约0.4 ps，jitter约0.6 ps rms为估计值。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 复现路线

1. 构建8路、1.5 GS/s等效的Flash采样模型（12 GS/s总速率÷8；该每路数值是算术换算），分别注入静态offset、gain与周期skew。
2. 用输入统计量和校准比较器建立时偏估计，再在每路采样时钟delay line上做独立校正；比较50万与5万样本/周期对收敛时间和噪声的影响。
3. 对照10 MHz、6 GHz、8 GHz三种输入，分别记录Nyquist规格、超Nyquist校准演示和输入扫频结果。复现数字后端需要自行实现，原型的81 mW不包括该片外后端。

## 可追溯证据与关系

- 架构与片外backend标注：Fig. 1，PDF p.2；辅助比较器/校准时钟：Fig. 8，PDF p.4。
- 收敛与校准前后频谱：Figs. 25–29，PDF p.8；输入频率扫描与性能表：Fig. 30、Table I，PDF p.9。
- TI009 的PDF p.12 Ref.[8]和TI057的PDF p.11 Ref.[12]均在References中列出本论文；两条目前只表示书目引用，未据此添加技术继承关系。
