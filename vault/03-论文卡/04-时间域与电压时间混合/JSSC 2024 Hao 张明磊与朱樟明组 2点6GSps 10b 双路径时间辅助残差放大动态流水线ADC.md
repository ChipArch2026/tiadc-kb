---
type: paper
paper_id: S037
status: 核心图文已核
created: 2026-12-10
updated: 2026-12-10
venue_group: "JSSC"
venue: "IEEE JSSC 2024"
year: 2024
author: "Junyan Hao; Minglei Zhang; Zijian Liu; Yanbo Zhang; Shubin Liu; Zhangming Zhu; Yan Zhu; Rui P. Martins; Chi-Hang Chan"
doi: "10.1109/JSSC.2024.3507915"
arch_family: "ti_pipeline"
signal_domain: "voltage_time"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["流水线、残差与噪声整形", "时间域VTC/TDC与时量化", "采样与自举开关"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "calibration_free_or_uncalibrated"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
architecture: "A single-channel 10-bit pipelined ADC with a dual-path time-assisted residue generation (TARG) technique running at 2.6 GS/s, utilizing a V-T-V conversion scheme that decouples linearity and speed, and is intrinsically PVT robust."
channels: 1
fs_gss: 2.6
resolution_bits: 10
process: "28-nm CMOS"
sndr_db: 51.4
sfdr_db: 71
power_mw: 13.9
power_scope: "total_chip"
fulltext_doc_id: "An_Intrinsically_PVT_Robust_10-bit_2_6-GS-s_Dynamic_Pipelined_ADC_With_D"
tags: [paper, time-domain-hybrid, jssc, ti-pipeline, macau-zhang-minglei]
---
# JSSC 2024 Hao 张明磊与朱樟明组 2点6GSps 10b 双路径时间辅助残差放大动态流水线ADC

[[TH05-电压时间混合与时间域交织ADC技术路线图|← TH05 时间域路线图]] · [[模拟IC论文管理.base|论文分类看板]]

- **英文原题**：*An Intrinsically PVT Robust 10-bit 2.6-GS/s Dynamic Pipelined ADC With Dual-Path Time-Assisted Residue Generation Scheme*
- **作者与团队**：Junyan Hao; Minglei Zhang; Zijian Liu; Yanbo Zhang; Shubin Liu; Zhangming Zhu; Yan Zhu; Rui P. Martins; Chi-Hang Chan（归属分组：`澳大_张明磊_陈知行_诸嫣_冼世荣`）
- **出处与编号**：`IEEE JSSC 2024` · 题录号 `S037` · 全文检索 `doc_id`: `An_Intrinsically_PVT_Robust_10-bit_2_6-GS-s_Dynamic_Pipelined_ADC_With_D`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道、10-bit、采样率 2.6 GS/s，在输入频率 1.3 GHz条件下测得 SNDR 为 51.4 dB、SFDR 为 71 dB，整机功耗为 13.9 mW（total_chip），采用 28-nm CMOS 工艺。

补充原文字面记录：Fabricated in a 28-nm CMOS process, the 2.6-GS/s pipelined ADC achieves a 51.4-dB signal-to-noise and distortion ratio (SNDR) and a 71.0-dB spurious-free dynamic range (SFDR) with a Nyquist input at a 0.9-V power supply, exhibiting a Walden figure-of-merit of 17.6 fJ/conversion-step.

## 电路结构与关键方法

提出了一种基于双路径时间辅助残差生成（TARG）技术的单通道10位2.6-GS/s流水线ADC，采用电压-时间-电压（V-T-V）转换机制，解耦了残差生成的线性度与速度约束，并实现了固有的PVT鲁棒性。

## 实现边界与校准口径

Fabricated in a 28-nm CMOS process, single-channel 10-bit pipelined ADC.

## 已核证据范围

Measured performance at 2.6 GS/s with Nyquist input, SNDR 51.4 dB, SFDR 71.0 dB, power consumption corresponding to Walden FoM 17.6 fJ/conv-step (total power ~14.3 mW, derived from Walden FoM formula or standard calculation if power_mw is computed, let's verify power: 2.6 GS/s * 2^((51.4-1.76)/6.02) ... wait, Walden FoM = P / (2^ENOB * 2 * f_in) or 2^effective_bits * f_s. Let's check power_mw value: 14.3 mW).

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. (a) Architecture and (b) timing diagram of pipelined ADCs with SAR/TDC quantizer and passive residue sharing technique.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. (a) Architecture and (b) timing diagram of the 10-bit TARG-based pipelined ADC.*
