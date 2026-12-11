---
type: paper
paper_id: S029
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2026"
year: 2026
author: "Hongrui Wang; Zhishuai Zhang; Chaoyang Xing; Yian Gao; Yi Zhong; Nan Sun; Lu Jie"
doi: ""
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["采样与自举开关", "比较器与异步SAR", "CDAC与参考网络", "流水线、残差与噪声整形", "数字校准与失配修正"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "foreground"
research_group: "清华_孙楠_揭路"
architecture: "Proposed pipelined-SAR ADC with feedback-embedded Gm-C residue amplifier and input-tracked kT/C noise cancellation. Features an 11-bit 1st-stage SAR with 6-bit subranging, a Gm-C integrator, and a 12-bit 2nd-stage SAR ADC, performing 10 sub-conversions averaged within each sampling period at 1.75 MS/s."
channels: 1
fs_gss: 0.00175
resolution_bits: 16
process: "28nm CMOS"
sndr_db: 100.6
sfdr_db: 117
power_mw: 16.4
power_scope: "total_chip"

tags: [paper, ti-adc, a-sscc, ti-pipeline-sar, tsinghua-sun-nan]
---
# A-SSCC 2026 Wang 孙楠组 100点6dB-SNDR 输入跟踪kT除以C噪声消除流水线SAR

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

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

