---
card_id: "ST194"
layer: "L2"
card_type: "structure_card"
title: "双路流水SAR低功耗动态残差积分器/参考建立优化｜TI094"
paper_id: "TI094"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# 双路流水SAR低功耗动态残差积分器/参考建立优化｜TI094

> [!info] 图源：TI094 JSSC 2014 Goes 2路 TI-Pipeline-SAR，JSSC 2014 12，Fig.JSSC Fig.1–2 architecture and residue timing; original JSSC p.1–2 + later measured results。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- JSSC p.2 Fig.1 shows 2-way SAR pipeline with coarse SAR, integrator-based residue amplification and fine SAR (each channel interleaved half-rate).
- JSSC p.2 Fig.2 residue timing: interleaving staggers first-stage SAR and integration so current is only used where needed.
- Abstract/background calibration and integrator noise filtering reduce power compared with closed-loop RA; DAC switching and finite reference settling are deliberately exploited.
- JSSC extension of ISSCC 2014 11.4 (same chip). Use JSSC note for full equations and measured conditions; don't double-count DIGEST.

## 边界与资料入口

- JSSC original abstract: measured fs80MS/s with 11 ENOB /68dB SNDR at low input frequency; power1.5mW incl onchip reference, low-fin FoMW9.1fJ, FoMS172.2dB
- 1.5mW measured ADC with on-chip reference generator, no external components required; actual test equipment power excluded; same silicon as ISSCC 2014 11.4, not a separate ADC
- 68dB is SNDR at low fin, not a guarantee at Nyquist. '11 ENOB' is system result not literal raw bit count of each pipeline stage.

TI094 JSSC 2014 Goes 2路 TI-Pipeline-SAR · TI094 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI094 JSSC 2014 Goes 2路 TI-Pipeline-SAR；**总表**：TI094
- **功能分类**：流水线、残差与噪声整形、CDAC与参考网络、数字校准与失配修正
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 018 2026 核心图文、TI-SAR结构 022 2025 已核对核心图文、TI-SAR结构 025 2025 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
