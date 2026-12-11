---
type: paper
paper_id: S041
status: 核心图文已核
created: 2026-12-10
updated: 2026-12-10
venue_group: "TCAS_TMTT_OJSSCS"
venue: "IEEE TCAS-I 2024"
year: 2024
author: "Hongzhi Liang; Yi Shen; Jun Chang; Shubin Liu; Ruixue Ding; Zhangming Zhu"
doi: "10.1109/TCSI.2024.3474681"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
primary_category: "时间域VTC/TDC与时量化"
circuit_modules: ["采样与自举开关", "比较器与异步SAR", "时间域VTC/TDC与时量化"]
mismatch_focus: ["timing_skew"]
calib_mode: "calibration_free_or_uncalibrated"
research_group: "西电_朱樟明_刘术彬_沈易"
architecture: "An 8-bit 5-GS/s single-channel hybrid ADC featuring a lambda/4 transmission line based time-to-digital converter (TDC) utilizing a traveling wave technique and an opposite phase (OP) propagation-based time quantization scheme, along with an improved bootstrapped generator for the input switch."
channels: 1
fs_gss: 5
resolution_bits: 8
process: "28-nm CMOS"
sndr_db: 38.04
power_mw: 19.8
power_scope: "core"
fulltext_doc_id: "An_8-bit_5-GS-s_Single-Channel_Hybrid_ADC_With_a_--4_Transmission_Line_B"
tags: [paper, time-domain-hybrid, tcas_tmtt_ojsscs, ti-pipeline-sar]
---
# TCASI 2024 Liang 朱樟明组 5GSps 8b 四分之一波长传输线时间量化混合ADC

[[TH05-电压时间混合与时间域交织ADC技术路线图|← TH05 时间域路线图]] · [[模拟IC论文管理.base|论文分类看板]]

- **英文原题**：*An 8-bit 5-GS/s Single-Channel Hybrid ADC With a \(\lambda\)/4 Transmission Line Based Time Quantizer*
- **作者与团队**：Hongzhi Liang; Yi Shen; Jun Chang; Shubin Liu; Ruixue Ding; Zhangming Zhu（归属分组：`西电_朱樟明_刘术彬_沈易`）
- **出处与编号**：`IEEE TCAS-I 2024` · 题录号 `S041` · 全文检索 `doc_id`: `An_8-bit_5-GS-s_Single-Channel_Hybrid_ADC_With_a_--4_Transmission_Line_B`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道、8-bit、采样率 5 GS/s，在输入频率 4.4 GHz条件下测得 SNDR 为 38.04 dB，整机功耗为 19.8 mW（core），采用 28-nm CMOS 工艺。

补充原文字面记录：Fabricated in a 28-nm CMOS technology, the prototype ADC core consumes 19.8 mW at 5 GS/s with a 0.9-V supply. It achieves an SNDR of 38.04 dB with a Nyquist input (or 36.41 dB with a 4.4-GHz input), corresponding to a Walden FOM of 60.7 fJ/conv-step.

## 电路结构与关键方法

提出了基于lambda/4传输线（T-Line）与反对称传播（OP）时间量化方案的TDC，突破了传统反相器延迟链的Jitter与PVT限制；同时改进了自举开关以实现快速启动和低跟踪时间。

## 实现边界与校准口径

28-nm CMOS工艺单通道原型芯片，核心面积/边界包含采样开关、VTC、lambda/4传输线TDC及编码器

## 已核证据范围

已完成28nm CMOS原型芯片流片测试，验证了5 GS/s采样率、19.8mW功耗及温度/电源电压鲁棒性。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Lumped-element equivalent circuit and T-Line models.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 3. Vernier TDC architecture with (a) active inverter-based $T_{LSB}$ TDC (b) passive T-Line based $\mathrm{T}_{\mathrm{LSB}}$*
