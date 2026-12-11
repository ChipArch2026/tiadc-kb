---
review_stage: "verified_selected_original_pdf_architecture_and_measured_figures"
power_mw: 1.6
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2012
author: "Pieter J. A. Harpe; Ben Büsze; Kathleen Philips; Harmke de Groot"

pdf_page: "原 PDF p.2/4/7/8，Fig.1/7、Fig.17–22/Table II；1GS/s 1V 时 ENOB4.8b，0.5GS/s 0.75V时 ENOB4.7b；Fig.19 493MHz 偏置校准前后。"
architecture: "16-channel TI asynchronous SAR"
fs_gss: 1
resolution_bits: 5
channels: 16
process: "90 nm CMOS"
power_scope: "独立模式：0.5GS/s@0.75V 0.47mW，1GS/s@1V 1.6mW；0.11mm² including decoupling capacitors；不混搭两模式。"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 062 2012 核心图文文献卡", "TI-SAR 062 2012 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["比较器与异步SAR"]
mismatch_focus: ["offset_mismatch"]
paper_id: TI062
---
# A 0.47–1.6 mW 5-bit 0.5–1 GS/s Time-Interleaved SAR ADC for Low-Power UWB Radios

> [!info] 原图核验证据级别
> 核心图文已读；不是全部页面逐晶体管精读，也未在Cadence复现。原 PDF p.2/4/7/8，Fig.1/7、Fig.17–22/Table II；1GS/s 1V 时 ENOB4.8b，0.5GS/s 0.75V时 ENOB4.7b；Fig.19 493MHz 偏置校准前后。

## 架构与关键结构
16-channel asynchronous SAR with 400aF unit capacitor、self-reset comparator 和 distributed clock divider。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

主要是 offset calibration 非通用LMS时偏环。Fig.22固定1V扫fs，不能当0.75V；两种 FoM分别36/57 fJ/step。

## 测量、功耗和条件
原 PDF p.2/4/7/8，Fig.1/7、Fig.17–22/Table II；1GS/s 1V 时 ENOB4.8b，0.5GS/s 0.75V时 ENOB4.7b；Fig.19 493MHz 偏置校准前后。

独立模式：0.5GS/s@0.75V 0.47mW，1GS/s@1V 1.6mW；0.11mm² including decoupling capacitors；不混搭两模式。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 复现与关系
[[TI-SAR结构 062 2012 已核对核心图文]] · [[TI062 JSSC 2012 Harpe 1GSps 5b 16路 TI-SAR#TI062|TI062]]
