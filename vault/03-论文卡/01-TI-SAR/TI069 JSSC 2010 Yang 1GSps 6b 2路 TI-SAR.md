---
sndr_db: 31.5
review_stage: "verified_selected_original_pdf_architecture_and_measured_figures"
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2010
author: "Jing Yang; Thura Lin Naing; Robert W. Brodersen"

pdf_page: "原 PDF p.2/3/7/8 Fig.2–5及Fig.14–20。1GS/s peak SNDR31.5dB；bit-weight/offset digital calibration、两路clock skew correction分别标注；测量曲线含单路和整体两种模式。"
architecture: "two-way TI asynchronous SAR"
fs_gss: 1
resolution_bits: 6
channels: 2
power_mw: 6.7
process: "65 nm CMOS"
power_scope: "6.7mW total ADC at 1GS/s=analog1.51 + digital4.05 + clock1.16mW（四舍五入）；active area0.11mm²；不包括测试仪器。"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 069 2010 核心图文文献卡", "TI-SAR 069 2010 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["比较器与异步SAR"]
mismatch_focus: ["timing_skew", "offset_mismatch"]
paper_id: TI069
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
[[TI-SAR结构 069 2010 已核对核心图文]] · [[TI069 JSSC 2010 Yang 1GSps 6b 2路 TI-SAR#TI069|TI069]]
