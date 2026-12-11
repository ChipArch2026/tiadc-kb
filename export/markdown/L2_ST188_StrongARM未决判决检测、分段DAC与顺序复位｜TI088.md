---
card_id: "ST188"
layer: "L2"
card_type: "structure_card"
title: "StrongARM未决判决检测、分段DAC与顺序复位｜TI088"
paper_id: "TI088"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "伯克利_斯坦福_UCLA"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "比较器与异步SAR"
source: "tiadc-kb 0.9.0-preview.1"
---

# StrongARM未决判决检测、分段DAC与顺序复位｜TI088

> [!info] 图源：TI088 ISSCC 2017 Keane 16路 TI-SAR，ISSCC 2017 16.5，Fig.16.5.1–16.5.7。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.16.5.1: 16 slices each500MS/s; 10b binary split DAC (two 5b halves) with ~0.8b redundancy and sequential latch reset suppressing code-dependent VREF current.
- Fig.16.5.2: 4GHz divider/regeneration and per-slice reference distribution; clock jitter and interchannel skew have different error paths.
- Fig.16.5.3–4: StrongARM comparator produces complementary decision latch bits. XNOR detects unresolved decisions; flagged and subsequent bits masked, generating an additional decision level, not conventional repeated comparison or raw digital sorting.
- Fig.16.5.5: observed 4GHz bandwidth and ENOB rolloff; 10^15 error-free samples produce **statistical evidence**, but failure rate <10⁻18 is explicitly extrapolated.

## 边界与资料入口

- Measured fs8GS/s, 4GHz bandwidth; peak SNR56dB at -2dBFS; ENOB8.8 @207MHz and7.8 @3.82GHz; 1015 samples no observed metastability errors, <1e-18 rate extrapolated not directly measured
- Total analog180mW (incl clock/reference/bias) + digital120mW (incl radix converter, on-chip 96kb memory and counters) at0.9/1.1/1.9V; excludes digital I/O power
- Do not report -58dBFS input-referred noise as SNDR. 11.2b refers augmented resolution of the SAR/URD levels, whereas output is truncated to12bits; no silicon measurement of an absolute <1e-18 error event rate.

TI088 ISSCC 2017 Keane 16路 TI-SAR · TI088 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI088 ISSCC 2017 Keane 16路 TI-SAR；**总表**：TI088
- **功能分类**：比较器与异步SAR、CDAC与参考网络、交织时钟与时偏调节
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
