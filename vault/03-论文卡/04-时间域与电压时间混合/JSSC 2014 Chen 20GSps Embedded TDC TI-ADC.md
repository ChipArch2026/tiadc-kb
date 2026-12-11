---
type: paper
ti_id: TI057
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2014
author: "Vanessa H.-C. Chen; Lawrence Pileggi"
architecture: "8路6b Flash TI-ADC；嵌入式TDC、校准比较器、全局DAC与片上校准处理器"
channels: 8
channel_scope: "8×2.5 GS/s子ADC形成20 GS/s；另设校准通道/比较器"
fs_gss: 20
resolution: 6
process: "32 nm CMOS SOI"
sndr_db: "34.8 dB @低输入频率；30.7 dB @Nyquist；31.7 dB @8.18 GHz校准后"
sfdr_db: "39.4 dB @8.18 GHz校准后（校准前21.5 dB）"
power_mw: 69.5
power_scope: "20 GS/s、校准关闭时；排除I/O与输入时钟buffer。间歇校准额外7.2 mW；按报告功耗相加，激活期间约76.7 mW"

pdf_pages: "2–10"
evidence_level: 核心图文已读（关键图与表已核，不是逐页全文精读）
tags: [paper, ti-adc, literature-review, calibration]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage_time"
primary_category: "比较器与异步SAR"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["比较器与异步SAR", "交织时钟与时偏调节"]
mismatch_focus: ["timing_skew"]
paper_id: TI057
---
# A 69.5 mW 20 GS/s 6b Time-Interleaved ADC With Embedded Time-to-Digital Calibration in 32 nm CMOS SOI

> [!success] 原PDF架构、时偏检测/延时修正、采样前端、实测频谱和功耗表已渲染并目视核对。本文按PDF物理页编号；核心图文级分析不代表全文逐页精读。

## 文献信息

- **TI编号**：TI057
- **作者**：Vanessa H.-C. Chen; Lawrence Pileggi
- **刊物/年份**：JSSC / 2014
- **原PDF**：（PDF物理页2–10；印刷页2892–2900）
- **架构**：8路6b Flash子ADC，每路2.5 GS/s；另设校准比较器/通道、8b低频current-DAC、DLL和片上校准处理器
- **相关入口**：[[JSSC 2014 Chen 20GSps Embedded TDC TI-ADC#TI057|逐篇总表]] · TI-ADC 论文总表：结构与指标 · [[00-从这里开始]]

## 架构、失配与校准工作原理

Fig. 1（PDF p.2）画出8路交织Flash子ADC、相位生成、额外校准ADC、校准DAC和输出合并。每路子ADC以2.5 GS/s运行，整体20 GS/s。采样前端采用分布式T/H，避免要求一个全局T/H同时驱动全部通道。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

作者把校准分成两部分：

1. **动态offset/增益一致性**：利用比较器输入差分对的组合冗余，在不增加大补偿电容的情况下调节比较器阈值；作者称片上算法可处理动态offset、offset与gain相关误差。
2. **采样时偏**：嵌入式TDC在校准模式下用校准DAC产生移动的两电平边沿，寻找各子ADC的采样边沿。Fig. 7–8（PDF p.4）分别展示边沿估计与采样边沿修正。校准延时链为12b（5b粗调、7b细调），细步长100 fs；各通道aligning clock buffer由12个可选单元组合调节。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

样机的校准时钟由片外信号源提供；但论文Fig. 12和Fig. 19描述的校准处理器/校准算法是片上。因此，**外部提供校准时钟不等于数字校准计算在片外**。Fig. 14（PDF p.6）可见bottom-plate T/H与bootstrap switch实现。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 实测结果与功耗边界

| 项目 | 原文数据 | 证据 |
|---|---:|---|
| 采样率/分辨率/工艺 | 20 GS/s；6b；32 nm CMOS SOI | PDF pp.1–2、5 |
| SNDR | 34.8 dB @低输入频率；30.7 dB @Nyquist（4.81 ENOB） | Fig. 23，PDF p.9；摘要p.1 |
| 时偏校准频谱 | fin=8.18 GHz：SNDR 17.9→31.7 dB；SFDR 21.5→39.4 dB | Fig. 22，PDF p.9 |
| 面积与电源 | active area <0.25 mm²；0.9 V | PDF p.9 |
| 功耗 | 69.5 mW（校准关闭）；额外间歇校准7.2 mW | PDF pp.9–10；Table I p.10 |
| FoM | 77.3 fJ/conv-step低频；123.9 fJ/conv-step Nyquist | PDF p.10 |

Fig. 22显示校准前后的8.18 GHz输出频谱，Fig. 23是20 GS/s输入频率扫描；Table I汇总30.7 dB Nyquist SNDR与69.5 mW。论文称校准可在正常转换不中断的情况下以不高于2 Hz的频率重新执行；0–70°C不重新校准时SNDR可退化10 dB。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

功耗口径需分开：69.5 mW是在20 GS/s且校准关闭时的总功耗，排除I/O和输入时钟buffer；其中57.6 mW为8个子ADC，11.9 mW为8相时钟生成。间歇校准另耗7.2 mW（ADCref 3.5、DAC 3.2、校准逻辑0.5 mW）。69.5+7.2=76.7 mW是按原文分项相加得到的校准激活期间估算，并非论文Table I单列的独立测量点。

## 复现路线

1. 在MATLAB建立8相时钟与2.5 GS/s子ADC模型，注入静态gain/offset和动态比较器offset，先观察周期性误差频谱。
2. 用校准DAC产生移动两电平边沿，按Fig. 7–8实现边沿搜索；把100 fs细步长、粗调范围、通道aligning-buffer组合分别建模，再比较校准前后8.18 GHz杂散。
3. 电路级从Fig. 14的bottom-plate T/H和bootstrap开关入手；数字校准功耗要按69.5 mW转换态与间歇额外7.2 mW分别记录。

## 可追溯证据与关系

- 架构：Fig. 1，PDF p.2；TDC检测/修正：Figs. 7–8，PDF p.4；T/H与开关：Fig. 14，PDF p.6。
- 实测：Figs. 22–24，PDF p.9；性能/功耗：Table I，PDF p.10。
- PDF p.11 Ref.[12]明确列出TI066（El-Chammas与Murmann，JSSC 2011）。这是书目引用证据；不能单凭此箭头推断TI057直接继承TI066的电路或校准实现。关系图和双向索引已仅按“引用”更新。
