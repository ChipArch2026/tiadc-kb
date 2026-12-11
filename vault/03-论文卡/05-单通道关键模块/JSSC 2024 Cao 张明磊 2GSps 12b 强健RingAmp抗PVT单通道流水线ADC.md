---
type: paper
paper_id: S038
status: 核心图文已核
created: 2026-12-10
updated: 2026-12-10
venue_group: "JSSC"
venue: "IEEE JSSC 2024"
year: 2024
author: "Yuefeng Cao; Minglei Zhang; Yan Zhu; Rui P. Martins; Chi-Hang Chan"
doi: "10.1109/JSSC.2024.3408468"
arch_family: "single_channel_building_block"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["采样与自举开关", "比较器与异步SAR", "流水线、残差与噪声整形", "时间域VTC/TDC与时量化", "数字校准与失配修正"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "foreground"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
architecture: "A single-channel 12-bit 2-GS/s pipelined ADC employing a sturdy RingAmp (SRingAmp) with intra-stage and inter-stage compensatory coordination to achieve PVT robustness, along with a time-domain sub-quantizer featuring common-mode shifting (CMS) and partial power-down (PD) for the VTC and TDC."
channels: 1
fs_gss: 2
resolution_bits: 12
process: "28-nm CMOS"
sndr_db: 60.4
sfdr_db: 75.8
power_mw: 27
power_scope: "total_chip"
fulltext_doc_id: "A_Single-Channel_12-b_2-GS-s_PVT-Robust_Pipelined_ADC_With_Sturdy_Ring_A"
tags: [paper, time-domain-hybrid, jssc, single-channel-building-block, macau-zhang-minglei]
---
# JSSC 2024 Cao 张明磊 2GSps 12b 强健RingAmp抗PVT单通道流水线ADC

[[TH05-电压时间混合与时间域交织ADC技术路线图|← TH05 时间域路线图]] · [[模拟IC论文管理.base|论文分类看板]]

- **英文原题**：*A Single-Channel 12-b 2-GS/s PVT-Robust Pipelined ADC With Sturdy Ring Amplifier and Time-Domain Quantizer*
- **作者与团队**：Yuefeng Cao; Minglei Zhang; Yan Zhu; Rui P. Martins; Chi-Hang Chan（归属分组：`澳大_张明磊_陈知行_诸嫣_冼世荣`）
- **出处与编号**：`IEEE JSSC 2024` · 题录号 `S038` · 全文检索 `doc_id`: `A_Single-Channel_12-b_2-GS-s_PVT-Robust_Pipelined_ADC_With_Sturdy_Ring_A`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道、12-bit、采样率 2 GS/s，在输入频率 1 GHz条件下测得 SNDR 为 60.4 dB、SFDR 为 75.8 dB，整机功耗为 27 mW（total_chip），采用 28-nm CMOS 工艺。

补充原文字面记录：A single-channel 12-bit pipelined ADC achieves 2 GS/s in 28-nm CMOS with measured 60.4-dB SNDR and 75.8-dB SFDR at a Nyquist input, consuming 27 mW from a 1.0-V supply and yielding a Schreier figure of merit (FoM) of 166.1 dB.

## 电路结构与关键方法

提出了一种鲁棒的环形放大器（SRingAmp），通过级内和级间补偿协调稳定增益、GBW、PM和瞬态响应，避免了复杂的PVT敏感性和背景校准；同时在时间域子量化器中采用了共模移位（CMS）方案和VTC/TDC部分断电（PD）操作，实现了高能效与高线性度。

## 实现边界与校准口径

单通道12位2 GS/s流水线ADC，采用28 nm CMOS工艺，面积与功耗均包含完整核心。

## 已核证据范围

已通过测试芯片实测验证（28 nm CMOS，2 GS/s，60.4 dB SNDR，75.8 dB SFDR，27 mW）。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 3. (a) Proposed SRingAmp and (b) its Bode plot.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 5. Simulated circuit.*
