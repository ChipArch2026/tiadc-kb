---
card_id: "ST185"
layer: "L2"
card_type: "structure_card"
title: "双通道共享fine SAR、被动跨通道残差转移与NS求和｜TI085"
paper_id: "TI085"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# 双通道共享fine SAR、被动跨通道残差转移与NS求和｜TI085

> [!info] 图源：TI085 ISSCC 2021 Lin TI-SAR，ISSCC 2021 27.5，Fig.27.5.1–27.5.7。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.27.5.1: time diagrams explain why naively interleaving two single-channel NS-SARs gives the wrong residual phase; fine-stage sharing restores causality.
- Fig.27.5.2–3: coarse/fine segmentation, back-to-back residue sampling capacitors and ping-pong residue transfer across the 2 channels; series passive residue sum, no gain op amp.
- Ideal capacitor ratio yields NTF (1−0.5 z⁻¹)/(1+0.5 z⁻¹); switch parasitic coupling to reference is canceled with an always-off dummy and symmetric routing.
- Fig.27.5.4–6: measured spectrum & DR/SNDR, comparison table. 160MHz spur is outside 80MHz signal BW and can be digitally filtered; it is not proof of full-band low spurs.

## 边界与资料入口

- Measured fs640MS/s, OSR4, BW80MHz, fin12MHz -0.18dBFS, SNDR66.32dB measured spectrum Fig.27.5.4, DR70.2dB; 0.87V supply
- 2.56mW measured ADC @0.87V and 640MS/s including passive residue sharing; clock/input source external, no active residue amplifier
- Do not confuse SFDR from full 0–320MHz output plot with 80MHz in-band SNDR, nor claim 70.2dB DR equals SNDR.

TI085 ISSCC 2021 Lin TI-SAR · TI085 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI085 ISSCC 2021 Lin TI-SAR；**总表**：TI085
- **功能分类**：CDAC与参考网络、流水线、残差与噪声整形、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：HPF辅助斜率检测与随机参考ADC时偏校准、TI-SAR结构 023 2025 核心图文、TI-SAR结构 025 2025 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
