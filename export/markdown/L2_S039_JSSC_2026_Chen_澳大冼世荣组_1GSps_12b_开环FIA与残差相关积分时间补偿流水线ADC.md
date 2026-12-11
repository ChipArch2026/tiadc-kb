---
card_id: "S039"
layer: "L2"
card_type: "paper_card"
title: "JSSC 2026 Chen 澳大冼世荣组 1GSps 12b 开环FIA与残差相关积分时间补偿流水线ADC"
paper_id: "S039"
arch_family: "single_channel_building_block"
signal_domain: "voltage_time"
venue_group: "JSSC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# JSSC 2026 Chen 澳大冼世荣组 1GSps 12b 开环FIA与残差相关积分时间补偿流水线ADC

← TH05 时间域路线图 · 论文分类看板

- **英文原题**：*A 12-bit 1-GS/s Single-Channel Pipelined ADC With Open-Loop Floating Inverter Amplifier and Residue-Dependent Integration Time Compensation*
- **作者与团队**：Hongjiang Chen; Yuhang Peng; Liang Qi; Biao Wang; Sai-Weng Sin; Rui P. Martins; Mingqiang Guo（归属分组：`澳大_张明磊_陈知行_诸嫣_冼世荣`）
- **出处与编号**：`IEEE JSSC 2026` · 题录号 `S039` · 全文检索 `doc_id`: `A_12-bit_1-GS-s_Single-Channel_Pipelined_ADC_With_Open-Loop_Floating_Inv`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道、12-bit、采样率 1 GS/s，在输入频率 0.5 GHz条件下测得 SNDR 为 61.3 dB、SFDR 为 75.7 dB，整机功耗为 5.1 mW（complete_lanes），采用 28-nm CMOS 工艺。

补充原文字面记录：The signal-to-noise-and-distortion ratio (SNDR) and spurious-free dynamic range (SFDR) are 61.3 and 75.7 dB with a Nyquist input, respectively, leading to a 171.2-dB Schreier figure-of-merit (FoM) and 5.4-fJ/conversion-step Walden FoM, consuming 5.1 mW from a 1-V power supply at 1 GS/s.

## 电路结构与关键方法

提出残差相关积分时间补偿（RITC）技术，利用时间域子ADC的时间残差在线调节开环浮动反相器放大器（FIA）的积分时间，以缓解RA增益压缩非线性，实现12-bit 1-GS/s高性能低功耗。

## 实现边界与校准口径

28-nm CMOS工艺单通道流水线ADC原型芯片，核心面积/功耗明确给出

## 已核证据范围

基于论文全文与摘要实测指标核验

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 4. (a) One possible ∆t generation method: utilize $V_{\mathrm{res}}$ at the input node of RA. (b) Proposed RITC technique: utilize $T_{*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Principle of (a) $g_{m}$ based scheme and (b) $t_{\mathrm{amp}}$ -based scheme.*
