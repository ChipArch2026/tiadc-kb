---
review_stage: "verified_selected_original_pdf_architecture_and_measured_figures"
channels: 2
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2013
author: "Si-Seng Wong; U-Fat Chio; Yan Zhu; Sai-Weng Sin; Seng-Pan U; Rui Paulo Martins"

pdf_page: "原PDF p.2/3/5/8，Fig.2/3 架构逻辑、Fig.11–14/Table I 实测；170MS/s fin1.31512MHz peak SNDR54.6dB，Nyquist SNDR53.2dB。"
architecture: "shared binary-search front-end + two TI SAR back-end channels"
fs_gss: 0.17
resolution_bits: 10
sndr_db: 54.6
power_mw: 2.3
process: "65 nm CMOS"
power_scope: "2.3mW includes reference ladder0.2 + analog/T-H/DAC/comparator0.57 + digital clock/logic/decoder1.52mW；未量化外部驱动功耗。"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 060 2013 核心图文文献卡", "TI-SAR 060 2013 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
circuit_modules: ["比较器与异步SAR"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI060
---
# A 2.3 mW 10-bit 170 MS/s Two-Step Binary-Search Assisted Time-Interleaved SAR ADC

> [!info] 原图核验证据级别
> 核心图文已读；不是全部页面逐晶体管精读，也未在Cadence复现。原PDF p.2/3/5/8，Fig.2/3 架构逻辑、Fig.11–14/Table I 实测；170MS/s fin1.31512MHz peak SNDR54.6dB，Nyquist SNDR53.2dB。

## 架构与关键结构
共享 binary-search coarse stage + 两路6b TI-SAR fine stages；全动态异步控制，无静态 residue amplifier。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Binary-search front-end 共享 coarse quantization，较小后端SAR通过时间交织提升总体速度；Fig.12/13测不同频率与输入幅度，不能把peak55dB与Nyquist一并称同条件。

## 测量、功耗和条件
原PDF p.2/3/5/8，Fig.2/3 架构逻辑、Fig.11–14/Table I 实测；170MS/s fin1.31512MHz peak SNDR54.6dB，Nyquist SNDR53.2dB。

2.3mW includes reference ladder0.2 + analog/T-H/DAC/comparator0.57 + digital clock/logic/decoder1.52mW；未量化外部驱动功耗。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 复现与关系
[[TI-SAR结构 060 2013 已核对核心图文]] · [[TI060 JSSC 2013 Wong 170MSps 10b 2路 TI-SAR#TI060|TI060]]
