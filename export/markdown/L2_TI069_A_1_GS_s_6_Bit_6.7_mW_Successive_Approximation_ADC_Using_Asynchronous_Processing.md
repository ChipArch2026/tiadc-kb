---
card_id: "TI069"
layer: "L2"
card_type: "paper_card"
title: "A 1 GS/s 6 Bit 6.7 mW Successive Approximation ADC Using Asynchronous Processing"
paper_id: "TI069"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "比较器与异步SAR"
source: "tiadc-kb 0.9.0-preview.1"
---

# A 1 GS/s 6 Bit 6.7 mW Successive Approximation ADC Using Asynchronous Processing

> [!info] 原图核验证据级别
> 核心图文已读；不是全部页面逐晶体管精读，也未在Cadence复现。原 PDF p.2/3/7/8 Fig.2–5及Fig.14–20。1GS/s peak SNDR31.5dB；bit-weight/offset digital calibration、两路clock skew correction分别标注；测量曲线含单路和整体两种模式。

## 架构与关键结构
two-way 500MS/s×2 semi-closed loop asynchronous SAR + metastability-aware error correction。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Async SAR comparator decision 变量延迟；metastability detection/SA extension 属设计校错逻辑而非简单固定bit-cycle。尚无RTL及transistor级复现。

## 测量、功耗和条件
原 PDF p.2/3/7/8 Fig.2–5及Fig.14–20。1GS/s peak SNDR31.5dB；bit-weight/offset digital calibration、两路clock skew correction分别标注；测量曲线含单路和整体两种模式。

6.7mW total ADC at 1GS/s=analog1.51 + digital4.05 + clock1.16mW（四舍五入）；active area0.11mm²；不包括测试仪器。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 复现与关系
TI-SAR结构 069 2010 已核对核心图文 · TI069
