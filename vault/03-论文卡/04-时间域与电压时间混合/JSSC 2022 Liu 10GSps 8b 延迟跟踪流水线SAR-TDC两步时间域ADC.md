---
type: paper
paper_id: S035
status: 核心图文已核
created: 2026-12-10
updated: 2026-12-10
venue_group: "JSSC"
venue: "IEEE JSSC 2022"
year: 2022
author: "Juzheng Liu; Mohsen Hassanpourghadi; Mike Shuo-Wei Chen"
doi: "10.1109/JSSC.2022.3196924"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
primary_category: "时间域VTC/TDC与时量化"
circuit_modules: ["TI-ADC整机与交织组织", "比较器与异步SAR", "CDAC与参考网络", "流水线、残差与噪声整形", "时间域VTC/TDC与时量化"]
mismatch_focus: ["timing_skew", "none_or_single_channel"]
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
architecture: "This paper presents an 8-bit time-domain ADC achieving 10-GS/s conversion speed with only two time-interleaved (TI) channels. It employs a two-step architecture consisting of a 3-bit Flash coarse TDC and a 5-bit fine SAR TDC with delay-tracking pipelining. Selective delay tuning (SDT) cells are used for high-efficiency reference time generation, and a common-mode ramp generation scheme improves VTC linearity."
channels: 2
fs_gss: 10
resolution_bits: 8
process: "14-nm FinFET CMOS"
sndr_db: 37.2
sfdr_db: 50.6
power_scope: "unknown"
fulltext_doc_id: "A_10-GS-s_8-bit_2850--m2_Two-Step_Time-Domain_ADC_With_Speed_and_Efficie"
tags: [paper, time-domain-hybrid, jssc, ti-pipeline-sar]
---
# JSSC 2022 Liu 10GSps 8b 延迟跟踪流水线SAR-TDC两步时间域ADC

[[TH05-电压时间混合与时间域交织ADC技术路线图|← TH05 时间域路线图]] · [[模拟IC论文管理.base|论文分类看板]]

- **英文原题**：*A 10-GS/s 8-bit 2850-μm2 Two-Step Time-Domain ADC With Speed and Efficiency Enhanced by the Delay-Tracking Pipelined-SAR TDC*
- **作者与团队**：Juzheng Liu; Mohsen Hassanpourghadi; Mike Shuo-Wei Chen（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE JSSC 2022` · 题录号 `S035` · 全文检索 `doc_id`: `A_10-GS-s_8-bit_2850--m2_Two-Step_Time-Domain_ADC_With_Speed_and_Efficie`

## 核心指标与测试条件

整机实测指标核验锚点：2 通道、8-bit、采样率 10 GS/s，在输入频率 4.99 GHz条件下测得 SNDR 为 37.2 dB、SFDR 为 50.6 dB，采用 14-nm FinFET CMOS 工艺。

补充原文字面记录：Fabricated in the 14-nm FinFet CMOS technology, this ADC achieves a 37.2-dB signal-to-noise and distortion ratio (SNDR) and a 50.6-dB spurious-free dynamic range (SFDR) at the Nyquist input frequency, leading to a 24.8-fJ/conv-step Walden figure of merit with an active area of only 2850 µm² at a sampling rate of 10 GS/s.

## 电路结构与关键方法

采用双通道时间交织（TI）架构，单通道通过两步式时间量化实现高吞吐率：第一步为3-bit Flash粗TDC，第二步为采用延迟追踪流水线技术（delay-tracking pipelining）的5-bit SAR细TDC；利用选择性延迟调谐（SDT）单元生成高效率、小变化的二进制参考时间，并采用共模斜坡生成方案提高VTC线性度。

## 实现边界与校准口径

包含VTC、Flash粗TDC、SAR细TDC及交织逻辑整片芯片测量，面积2850 μm²，工艺14-nm FinFET CMOS。

## 已核证据范围

经原文测量结果章节核验，在14nm FinFET工艺下实现了10 GS/s采样率、37.2 dB SNDR（Nyquist）、50.6 dB SFDR、24.8 fJ/conv-step Walden FoM及2850 μm²核心面积。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Existing fine resolution TDC architecture comparison. (a) Vernier TDC. (b) SAR TDC.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. Accumulated jitter comparison between different TDC architectures (normalized to single-inverter jitter).*
