---
card_id: "ST147"
layer: "L2"
card_type: "structure_card"
title: "Frans 2017：7GHz四相 S/H → 32个875MHz异步 SAR"
paper_id: "TI047"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "TI-ADC整机与交织组织"
source: "tiadc-kb 0.9.0-preview.1"
---

# Frans 2017：7GHz四相 S/H → 32个875MHz异步 SAR

> [!info] 视觉证据
> JSSC 2017 原始 PDF p.4–8，Fig.10–16/19，Table I；来源 TI047 JSSC 2017 Frans 28GSps 8b 32路 TI-SAR。关键架构与测量已经实际查看，不等于全部 SerDes 或晶体管后仿。

## Fig.10/Fig.14 采样层级

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 输入先经 4 路 7GHz S/H，后续四组各8个 875MHz SAR，共32 sub-ADCs；7GHz采样约40% duty，后级采样约3UI，转换约29UI，非重叠避免 charge sharing 和两级采样混样。
- 7GHz前端校准 4条采样相位的 skew；875MHz SAR 每路 gain/offset 用数字补偿；**实验时片外 FPGA 周期性读取缓存、计算 ADC 校准及 equalization/CDR 系数**。

## 子结构

- **TI047 7GHz R2R-RC时偏调节器**（ST247）：Fig.11，R-2R DAC→Vctrl→M1/C1，C1≈60fF/C2≈3pF；PVT模拟 ±3.7ps（含mismatch）和设计目标 <100fs step，非实测。
- **TI047 preamp与StrongArm比较器**（ST248）：Fig.16，preamp 复位、dummy MOS 抑制 kickback，再启动 StrongArm latch；仿真/理论设计目标τ≈4ps。
- **Fig.15，PDF p.5**：单个异步 8b SAR 使用 7b top-plate CDAC / 127 单位、Cu≈0.4fF 和一个 comparator；不是 7bit 整机。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 测量及不可比边界

- **Fig.19 p.7**：CTLE bypassed 的 ADC-only 测量，fin181.5MHz 时 SNDR40.9dB、SFDR49.8dB、ENOB6.5；fin13.999GHz 时31.5/39.1dB、ENOB4.9。
- **ENOB 文字冲突**：p.8 正文写180MHz 6.3bit；p.7 Fig.19+p.8 Table I 都写6.5bit，保留双方证据。
- **Table I p.8**：ADC 280mW including ADC clocks；RX总370、TX140、PLL/clock/bias40，总transceiver 550mW，**排除on-chip configurable DSP**。不能把系统 BER <1e−8 或 550mW 当 ADC-only 指标。
- Fig.12 PVT 及步长是仿真，Fig.19 为芯片实测；未自动生成网表。

## 对照

ST143 仅作为多级采样方案、CDAC/比较器拓扑的技术对比；不画跨论文衍生箭头。

原图来源索引 · TI-ADC 结构关系图.canvas
## 结构导航与原论文（自动索引）

- **原论文**：TI047 JSSC 2017 Frans 28GSps 8b 32路 TI-SAR；**总表**：TI047
- **功能分类**：TI-ADC整机与交织组织、比较器与异步SAR、交织时钟与时偏调节
- **同篇论文其他结构卡**：TI047 7GHz R2R-RC时偏调节器、TI047 preamp与StrongArm比较器
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、56GSps 参数增益采样保持前端、72GSps 层级交织采样前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
