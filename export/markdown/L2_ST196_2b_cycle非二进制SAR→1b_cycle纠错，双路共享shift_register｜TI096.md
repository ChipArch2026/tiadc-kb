---
card_id: "ST196"
layer: "L2"
card_type: "structure_card"
title: "2b/cycle非二进制SAR→1b/cycle纠错，双路共享shift register｜TI096"
paper_id: "TI096"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "比较器与异步SAR"
source: "tiadc-kb 0.9.0-preview.1"
---

# 2b/cycle非二进制SAR→1b/cycle纠错，双路共享shift register｜TI096

> [!info] 图源：TI096 ISSCC 2013 Hong 2路 TI-SAR，ISSCC 2013 26.5，Fig.26.5.1–26.5.6。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.26.5.1–2: SIG-DAC + REF-DAC and 3 comparator parallel coarse decisions, 2bits/cycle; two comparator/REF-DAC retired in reconfigured 1b/cycle correction phase.
- Fig.26.5.3: nonbinary threshold weights decomposed into binary adders; no conventional 9b radix-2 DAC mapping assumed.
- Fig.26.5.4: two ADCs share physically folded shift-register to reduce relative clock routing/skew without a tunable digital delay engine.
- Fig.26.5.5: measured 900MS/s low-fin and Nyquist SNDR curves; comparator offsets corrected in foreground, not continuous LMS.

## 边界与资料入口

- Measured 900MS/s under1.2V after foreground comparator calibration, 5MHz input SNDR53.7dB (8.6ENOB), near Nyquist SNDR>51.2dB; 0.038mm²; per-DAC cap700fF
- 10.8mW measured ADC 2-channel including SAR/shift register/clock at1.2V, off-chip measurement and unspecified test support excluded
- This is 9-bit physical SAR achieving 8.6ENOB, not a 10-bit raw converter. The reconfiguration is part of every conversion, not reconfiguration of the physical ADC between sample-rate modes.

TI096 ISSCC 2013 Hong 2路 TI-SAR · TI096 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI096 ISSCC 2013 Hong 2路 TI-SAR；**总表**：TI096
- **功能分类**：比较器与异步SAR、CDAC与参考网络、交织时钟与时偏调节
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
