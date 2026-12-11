---
card_id: "ST177"
layer: "L2"
card_type: "structure_card"
title: "TI077｜双 I/Q、每路六交织 SAR + DONE 提前结束 + duty-cycled preamp"
paper_id: "TI077"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "伯克利_斯坦福_UCLA"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "比较器与异步SAR"
source: "tiadc-kb 0.9.0-preview.1"
---

# TI077｜双 I/Q、每路六交织 SAR + DONE 提前结束 + duty-cycled preamp

> [!info] 原图证据
> JSSC 2007 Ginsburg & Chandrakasan，原 PDF 第5–10页。已直接分析 Fig.6–12 架构/逻辑/比较器和 Fig.15–18/Table I 测量，属于核心图文已读而非全电路网表复现。与标题不同，原芯片含 **I/Q 两套 ADC，每套 6-way TI、500 MS/s、5-bit**。

## Fig.6–8：架构与位循环

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 一个 six-lane time-interleaved ADC 的 global clock / sampling、独立 CDAC 和 comparator；两套 I/Q ADC 共享系统时钟。各 lane 的 START token 与依序分配保证采样节拍。
- Fig.8 显示比较器判决完成时的 **DONE 信号**可触发下一位；metastability 时保留 CLK 后备路径。它不是固定 5 个同长 bit-cycle；不能将仿真加速幅度直接标成硅片速度提升。

## Fig.9–12：寄存器与双级前置放大器

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- Fig.9–11 的定制 shift register / switch-drive register 降低位周期中通用 DFF 的开销。
- Fig.12 两级 comparator preamp 在采样和比较期间分阶段开启，减少静态电流，最后接 regenerative latch。
- Fig.13 preamp 增益/相位是**仿真**。定制逻辑相较标准单元 SAR 的速度/功耗优势是作者仿真对照，不是同片实测切换。

## Fig.15–18/Table I：完整测量边界

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **500 MS/s，每颗 ADC**：Table I 的 800 mVpp-diff 输入，SNDR(DC)20.2 dB、SFDR24 dB；analog 0.97mW@1.2V + digital 6.5mW@1.8V = **7.47mW/ADC**。
- 同一芯片 **125 MS/s** 的数字供电改为 1.4V，此时 SNDR(DC)25.4dB、SFDR39dB、单颗 ADC 1.67mW。不同速率、供电，不得合并排名。
- 论文摘要的 **7.8mW/ADC** 与 Table I 分项之和7.47mW、正文约7.45mW之间存在数值口径差异；均保留原出处。**两套 I/Q 合计约14.9mW**，不能误写成整对 I/Q 仅7.8mW。

## 结构复现边界

目前没有根据 Fig.11/12 完整重建寄生或执行 Spectre。后续研究要分别测 DONE 路径极限延迟、comparator reset、preamp duty-cycle 的峰值动态功耗，以及低VDD模式和高fs模式间供电差异。与其它异步 SAR 仅做技术对照，未证实直接继承。

TI077 JSSC 2007 Ginsburg 500MSps 5b TI-SAR · TI077 · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：TI077 JSSC 2007 Ginsburg 500MSps 5b TI-SAR；**总表**：TI077
- **功能分类**：比较器与异步SAR、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
