---
card_id: "ST190"
layer: "L2"
card_type: "structure_card"
title: "Folding-flash辅助SAR、TREF模拟时偏校准和比较器偏置校准｜TI090"
paper_id: "TI090"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "hybrid_fg_bg"
primary_category: "比较器与异步SAR"
source: "tiadc-kb 0.9.0-preview.1"
---

# Folding-flash辅助SAR、TREF模拟时偏校准和比较器偏置校准｜TI090

> [!info] 图源：TI090 ISSCC 2015 Sung TI-SAR，ISSCC 2015 26.4，Fig.26.4.1–26.4.6。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.26.4.1: odd/even 2-way FATI ADC each with a 4b folding-flash and six 10b SAR channels; each SAR uses flash coarse MSB then 7b SAR including 1b redundant correction.
- Fig.26.4.2–3: 80fF designated sampler separate from CDAC; 1b sign and 3b thermometer flash code applied to unary MSB capacitors; dual input-pair/sampler folding-flash comparator reuses latches across six SARs.
- Fig.26.4.4: TREF distributed to flash/SAR channels in dedicated Pcal phase; comparator sign of TREF edge controls sampling delay trim, 160fs step within20.5ps range; charge-pump background offset calibration runs in other calibration phases.
- Fig.26.4.5–6: measured spectra at17/790MHz show the different SNDR/SFDR; 21fJ/conv-step is Nyquist FoM based on full 17.3mW chip.

## 边界与资料入口

- Measured fs1.6GS/s, 1.1V, fin17MHz SNDR57.2/SFDR68; fin790MHz SNDR56.1/SFDR61.2; 0.36mm² active including calibration and TREF; background offset/skew on chip
- 17.3mW measured full ADC at1.1V, F-flash analog 6.1mW + digital11.2mW; includes channel comparator offset calibration and timing reference generator
- 12 is number of SAR sub-channels (two F-flash plus twelve SAR); 2× refers TI flash groups, not two total SARs. 160fs is delay trim step, not measured residual RMS skew.

TI090 ISSCC 2015 Sung TI-SAR · TI090 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI090 ISSCC 2015 Sung TI-SAR；**总表**：TI090
- **功能分类**：比较器与异步SAR、CDAC与参考网络、交织时钟与时偏调节、数字校准与失配修正
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
