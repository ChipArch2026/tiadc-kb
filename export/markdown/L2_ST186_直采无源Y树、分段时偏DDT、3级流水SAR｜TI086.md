---
card_id: "ST186"
layer: "L2"
card_type: "structure_card"
title: "直采无源Y树、分段时偏DDT、3级流水SAR｜TI086"
paper_id: "TI086"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# 直采无源Y树、分段时偏DDT、3级流水SAR｜TI086

> [!info] 图源：TI086 ISSCC 2019 Ramkaj TI-Pipeline-SAR，ISSCC 2019 3.3，Fig.3.3.1–3.3.6。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.3.3.1: passive direct input/clock intertwined Y-tree enables 8×625MS/s dynamic pipeline-SAR subADCs and mitigates analog mismatch without a static front-end input buffer.
- Fig.3.3.2: 5GHz master clock phase division and local segmented digital-to-delay tuner (6b binary+3b unary); estimated clock-jitter extraction ≈11fs in the timing circuit, not measured stand-alone total input jitter.
- Fig.3.3.3: each subADC comprises asynchronous 4b+4b+6b stages and two residue amplifiers; offset/gain digital correction and analog clock-edge skew trim are separate.
- Fig.3.3.4–5: measured spectra at 600MHz and 2.4GHz; Nyquist spectrum at 2.4GHz SNDR58.5/SFDR65.4dB, distortion partly due to external balun; power measured at 1V.

## 边界与资料入口

- Measured 5GS/s, 600MHz and 2.4GHz input spectra; peak ENOB≈9.4b, 65k on-chip samples; 1V supply; BW >6GHz
- 158.6mW measured ADC at1V, includes clock/calibration blocks, excludes output buffers (paper explicitly says total power excludes only output buffers)
- ISSCC 2019 digest (candidate) is one design; do not count JSSC later extension as separate chip without verifying. SNDR62.4dB is mean peak across five samples, not the same input spectrum as 61.3dB.

TI086 ISSCC 2019 Ramkaj TI-Pipeline-SAR · TI086 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI086 ISSCC 2019 Ramkaj TI-Pipeline-SAR；**总表**：TI086
- **功能分类**：采样与自举开关、交织时钟与时偏调节、流水线、残差与噪声整形、数字校准与失配修正
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、38GSps 低占空比加速自举采样开关、56GSps 参数增益采样保持前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
