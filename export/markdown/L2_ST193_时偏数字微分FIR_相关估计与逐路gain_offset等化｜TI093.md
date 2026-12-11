---
card_id: "ST193"
layer: "L2"
card_type: "structure_card"
title: "时偏数字微分FIR/相关估计与逐路gain/offset等化｜TI093"
paper_id: "TI093"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "数字校准与失配修正"
source: "tiadc-kb 0.9.0-preview.1"
---

# 时偏数字微分FIR/相关估计与逐路gain/offset等化｜TI093

> [!info] 图源：TI093 ISSCC 2014 Dortz 12路 TI-SAR，ISSCC 2014 22.5，Fig.22.5.1–22.5.7。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.22.5.1: 12 independent 9b SAR (135MS/s) then digital equalization; only one shared calibration logic, no analog clock-skew feedback stated.
- Fig.22.5.2: custom lateral comb-style CDAC bottom-plate sampling with transmission gates and small reference path; comparator SAR decision clocking in each lane.
- Fig.22.5.3: each channel error ≈skew×signal derivative; derivative-based LMS estimate via digital differentiating FIR, skew effect subtracted digitally; calibration accuracy limited above 750MHz.
- Fig.22.5.4–5: measured low-fin SNDR51dB versus 48dB at750MHz and spur suppression. 'Spurs below −70dBFS' is NOT SFDR70dB; full-scale SFDR >62dBFS.

## 边界与资料入口

- Measured 1.62GS/s 0–750MHz, 1Vpp differential, 1.1V digital/core, input buffer1.7V; interleaving mismatch spurs below −70dBFS up to750MHz; INL/THD and QAM16 at600MHz separately plotted
- 93mW measured includes 12 SAR lanes, buffer, references and **continuous on-chip digital calibration**, latter accounts ~53% total power; 0.83mm², ~40% area digital
- Published band limit for derivative FIR 750MHz (<fs/2=810MHz); do not claim high-frequency timing calibration unchanged at entire Nyquist. On-chip digital consumes >half total power, unlike papers using external skew estimation.

TI093 ISSCC 2014 Dortz 12路 TI-SAR · TI093 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI093 ISSCC 2014 Dortz 12路 TI-SAR；**总表**：TI093
- **功能分类**：数字校准与失配修正、交织时钟与时偏调节、CDAC与参考网络
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：7与8路拆分交织及数字时偏修正、HPF辅助斜率检测与随机参考ADC时偏校准、TI-SAR结构 016 2026 核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
