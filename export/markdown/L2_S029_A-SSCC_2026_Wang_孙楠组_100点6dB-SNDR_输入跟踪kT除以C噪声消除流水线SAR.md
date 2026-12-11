---
card_id: "S029"
layer: "L2"
card_type: "paper_card"
title: "A-SSCC 2026 Wang 孙楠组 100点6dB-SNDR 输入跟踪kT除以C噪声消除流水线SAR"
paper_id: "S029"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "A-SSCC"
research_group: "清华_孙楠_揭路"
calib_mode: "foreground"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# A-SSCC 2026 Wang 孙楠组 100点6dB-SNDR 输入跟踪kT除以C噪声消除流水线SAR

← A-SSCC / CICC 专题索引 · 按研究问题找创新

- **英文原题**：*A 8.4nV/√Hz 2pF-Input-Load 100.6dB-SNDR Pipelined-SAR ADC with Input-Tracked kT/C Noise Cancellation and Feedback-Embedded Gm-C Residue Amplifier*
- **作者与团队**：Hongrui Wang; Zhishuai Zhang; Chaoyang Xing; Yian Gao; Yi Zhong; Nan Sun; Lu Jie（归属分组：`清华_孙楠_揭路`）
- **出处与编号**：`IEEE A-SSCC 2026` · 题录号 `S029`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、16-bit、总采样率 0.00175 GS/s，在输入频率 0.000193 GHz条件下测得 SNDR 为 100.6 dB、SFDR 为 117 dB，整机/核心功耗为 16.4 mW（total_chip），采用 28nm CMOS 工艺。

补充原文字面记录：The prototype ADC achieves a sampling rate of 1.75 MS/s (or 10 sub-conversions per Nyquist period), measured with input frequencies of 105 kHz and 193 kHz, achieving 100.6 dB SNDR and 114 dB SFDR at 105 kHz input, and 98.8 dB SNDR and 117 dB SFDR at 193 kHz input, with a total power consumption of 16.4 mW in 28 nm CMOS.

## 电路结构与关键方法

The paper proposes a pipelined-SAR ADC with an efficiency- and linearity-enhanced kT/C noise cancellation technique, as illustrated in Fig. 1 and Fig. 2. A Gm-C integrator is adopted for kT/C noise extraction, where a comparator-assisted IDAC feedback loop tracks integrator output current to suppress input transistor VGS variation and enhance linearity. Fig. 3 shows the feedback-embedded Gm cell with complementary source-degenerated differential pairs and a sliced-chopping technique dividing each tail current source into five identical slices to suppress flicker noise by over 10 dB without charge leakage.

## 实现边界与校准口径

The prototype ADC is implemented in 28nm CMOS technology, occupying an active area of 0.12 mm² with 2 pF sampling capacitors (Fig. 7). The total power consumption is 16.4 mW from 1.8V and 0.9V supplies. DAC mismatch and inter-stage gain are foreground calibrated.

## 已核证据范围

Measured performance across 5 devices and 55°C to 125°C temperature shows SNDR variation within 2 dB (Fig. 5), demonstrating high PVT robustness. Dynamic range is measured at 104.2 dB with a 1.8V reference voltage, corresponding to an NSD of 8.4 nV/√Hz.

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Principle of the proposed pipe-SAR with input-tracked kT/C noise cancellation, and comparison with prior architectures.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 3. (a) Gm cell design, (b) input stage of proposed feedbackembedded Gm cell, and (c) schematic and simulated waveform of Gm output stag*
