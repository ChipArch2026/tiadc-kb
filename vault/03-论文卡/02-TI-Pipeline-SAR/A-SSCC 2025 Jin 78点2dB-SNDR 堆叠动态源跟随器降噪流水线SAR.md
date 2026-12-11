---
type: paper
paper_id: S033
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2025"
year: 2025
author: "Menghe Jin; Kyuik Cho; Kyojin Choo"
doi: ""
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["流水线、残差与噪声整形", "CDAC与参考网络"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
architecture: "A five-stage pipelined-SAR ADC employing noise-reducing Stacked Dynamic Source-Follower Amplifiers (DySFAs) with positive feedback and current reuse."
channels: 1
fs_gss: 0.012
resolution_bits: 15
process: "180 nm CMOS"
sndr_db: 78.2
sfdr_db: 90
power_mw: 0.82
power_scope: "whole_chip"

tags: [paper, ti-adc, a-sscc, ti-pipeline-sar]
---
# A-SSCC 2025 Jin 78点2dB-SNDR 堆叠动态源跟随器降噪流水线SAR

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 78.2/90.0dB-SNDR/SFDR Pipelined-SAR ADC with Noise-Reducing Stacked Dynamic Source-Follower Amplifiers*
- **作者与团队**：Menghe Jin; Kyuik Cho; Kyojin Choo（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE A-SSCC 2025` · 题录号 `S033`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、15-bit、总采样率 0.012 GS/s，在输入频率 0.006 GHz条件下测得 SNDR 为 78.2 dB、SFDR 为 90 dB，整机/核心功耗为 0.82 mW（whole_chip），采用 180 nm CMOS 工艺。

补充原文字面记录：The prototype pipelined-SAR ADC operates at a sampling rate of 12 kS/s (0.012 GS/s) with a Nyquist input frequency, achieving an SNDR of 78.2 dB, an SFDR of 90.0 dB, 12.7-bit ENOB, and consuming 81 pJ/conv.-step in 180 nm CMOS under a 1.8 V supply.

## 电路结构与关键方法

This paper introduces a novel noise-reducing Stacked Dynamic Source-Follower Amplifier (Stacked DySFA) as shown in Fig. 1. By sampling the input signal on its gate and introducing a capacitor between the source and gate to form positive feedback, each SF stack achieves a gain greater than 1 while providing current reuse and noise cancellation across stacked stages as depicted in Fig. 2 and Fig. 3. The five-stage pipeline ADC architecture in Fig. 4 uses low RA gain in Stage 1 and higher gain in Stages 2-4 with an 8-bit last stage.

## 实现边界与校准口径

The prototype ADC is fabricated in 180 nm CMOS with an active area of 0.54 mm2 operating at a supply voltage of 1.8 V. The reported power consumption is 81 pJ per sample at Fs = 12 kS/s.

## 已核证据范围

Measured performance includes 78.2 dB SNDR and 90.0 dB SFDR at Nyquist rate as illustrated in Fig. 5, achieving 12.7-bit ENOB, 12.4 fJ/conv. step Walden FoM, and 176 dB Schreier FoM (summarized in Fig. 6). Die photograph and layout are shown in Fig. 7.

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 5. Measured output spectrum and ADC energy with estimated breakdown from post-layout simulation.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. Noise current from the SF at low frequency and 6dB bandwidth, and simulated noise power spectrum.*

