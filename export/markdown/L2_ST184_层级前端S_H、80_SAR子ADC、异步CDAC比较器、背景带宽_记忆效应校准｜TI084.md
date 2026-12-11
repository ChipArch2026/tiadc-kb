---
card_id: "ST184"
layer: "L2"
card_type: "structure_card"
title: "层级前端S/H、80 SAR子ADC、异步CDAC比较器、背景带宽/记忆效应校准｜TI084"
paper_id: "TI084"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "数字校准与失配修正"
source: "tiadc-kb 0.9.0-preview.1"
---

# 层级前端S/H、80 SAR子ADC、异步CDAC比较器、背景带宽/记忆效应校准｜TI084

> [!info] 图源：TI084 ISSCC 2023 Kumar TI-SAR，ISSCC 2023 17.4，Fig.17.4.1–17.4.7。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.17.4.1: Eight front-end S/H channels drive 8 columns, each with ten 300MS/s SAR slices. Distinguish 8 timing-critical S/H clocks from 80 SAR code paths.
- Fig.17.4.2: differential 100Ω input with inductive boosting; pseudo-differential push–pull source follower, signal-side bootstrapped S/H and programmable common-mode bootstrap for bandwidth matching.
- Fig.17.4.3: SAR uses coarse/fine CDAC, double-tail comparator with programmable offset and asynchronous SAR logic; not an all-pipeline ADC.
- Fig.17.4.4–5: bandwidth/phase correction measured and power/noise breakdown. Fourteen-bit digital corrections cover channel offset/gain, memory effect, input nonlinearity and fractional-delay timing distortion.

## 边界与资料入口

- Measured fs24GS/s fin7.24GHz, 0.7Vpp-differential full scale, NSD -147.5dBFS/Hz, 7.2GHz signal bandwidth, area 0.9mm²
- 750mW ADC measured, includes hierarchical sampler, clock/reference and 14b digital calibration (as functional system); reference and clock test source external, not a whole RF receiver
- Fig.17.4.6 power/FoM table includes OTHER published works; do not attribute them to this chip. Clock phase adjustment ~20fs is a design-resolution statement, not direct measured RMS skew.

TI084 ISSCC 2023 Kumar TI-SAR · TI084 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI084 ISSCC 2023 Kumar TI-SAR；**总表**：TI084
- **功能分类**：采样与自举开关、输入缓冲与宽带接口、比较器与异步SAR、CDAC与参考网络、交织时钟与时偏调节、数字校准与失配修正
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、38GSps 低占空比加速自举采样开关、56GSps 参数增益采样保持前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
