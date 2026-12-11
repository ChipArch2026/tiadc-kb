---
card_id: "ST191"
layer: "L2"
card_type: "structure_card"
title: "多位每周期SAR、冗余硬件退役/双REF-DAC｜TI091"
paper_id: "TI091"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "比较器与异步SAR"
source: "tiadc-kb 0.9.0-preview.1"
---

# 多位每周期SAR、冗余硬件退役/双REF-DAC｜TI091

> [!info] 图源：TI091 ISSCC 2015 Hong 4路 TI-SAR，ISSCC 2015 26.7，Fig.26.7.1–26.7.6。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.26.7.1: single-channel 2.6b/cycle 10b ADC has one signal DAC, two REF-DACs and five comparators; redundant decision boundaries support multistep retirement.
- Fig.26.7.2–3: unused REF-DAC/comparator retired after coarser decision phases to reduce energy while keeping enough redundancy; source reports ±12 and ±2 LSB correction windows.
- Fig.26.7.4 DAC switching energy is a design comparison (173.6CV²) with prior art, not a directly measured mW figure.
- Fig.26.7.5–6 measured spectra and SFDR/SNDR vs fin; off-chip comparator offset foreground calibration distinct from a continuously running skew LMS.

## 边界与资料入口

- Measured 1.7GS/s@1.2V; SNDR >55.3dB for 1MHz low-frequency input, >51.2dB near Nyquist, comparator offset calibrated foreground; skew RMS <570fs estimated from measurement, 0.057mm² ADC core
- 15.4mW measured complete TI-SAR core at1.7GS/s/1.2V; 173.6CV² SIG/REF-DAC switching energy is a design/operation model not measured chip power
- Avoid assuming every decision is exactly 2.6bit of information. Skew<570fs is estimated, not a measured local time register.

TI091 ISSCC 2015 Hong 4路 TI-SAR · TI091 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI091 ISSCC 2015 Hong 4路 TI-SAR；**总表**：TI091
- **功能分类**：比较器与异步SAR、CDAC与参考网络、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
