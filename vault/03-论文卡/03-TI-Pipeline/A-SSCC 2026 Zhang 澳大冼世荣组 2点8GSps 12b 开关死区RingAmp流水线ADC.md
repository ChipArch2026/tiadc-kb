---
type: paper
paper_id: S026
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2026"
year: 2026
author: "Kaize Zhang; Jingxiang Wang; Xiuyuan Zhao; Liangjun He; Sai-Weng Sin; Rui P. Martins; Mingqiang Guo"
doi: ""
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["采样与自举开关", "交织时钟与时偏调节", "比较器与异步SAR", "流水线、残差与噪声整形", "数字校准与失配修正"]
mismatch_focus: ["timing_skew", "offset_mismatch", "gain_mismatch"]
calib_mode: "foreground"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
architecture: "A 12-bit two-stage pipelined ADC featuring a switched-deadzone (SDZ) ring amplifier in the first stage as a 4x residue amplifier, followed by a 10-bit 4-channel time-interleaved (TI) SAR ADC directly driven by the residue amplifier without requiring an additional flash ADC."
channels: 4
fs_gss: 2.8
resolution_bits: 12
process: "28-nm CMOS"
sndr_db: 58.2
sfdr_db: 67.5
power_mw: 23.1
power_scope: "core_power"

tags: [paper, ti-adc, a-sscc, ti-pipeline, timing-skew, macau-zhang-minglei]
---
# A-SSCC 2026 Zhang 澳大冼世荣组 2点8GSps 12b 开关死区RingAmp流水线ADC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 2.8 GS/s 12-bit pipelined ADC using a Switched-Deadzone Ring Amplifier*
- **作者与团队**：Kaize Zhang; Jingxiang Wang; Xiuyuan Zhao; Liangjun He; Sai-Weng Sin; Rui P. Martins; Mingqiang Guo（归属分组：`澳大_张明磊_陈知行_诸嫣_冼世荣`）
- **出处与编号**：`IEEE A-SSCC 2026` · 题录号 `S026`

## 核心指标与测试条件

整机实测指标核验锚点：4 通道/支路、12-bit、总采样率 2.8 GS/s，在输入频率 1.309 GHz条件下测得 SNDR 为 58.2 dB、SFDR 为 67.5 dB，整机/核心功耗为 23.1 mW（core_power），采用 28-nm CMOS 工艺。

补充原文字面记录：Operating at 2.8 GS/s from a 1-V supply, the ADC core dissipates 23.1 mW. At 2.8 GS/s, 59.6 dB SNDR and 69.5 dB SFDR are achieved with a low-frequency input, and 58.2 dB SNDR and 67.5 dB SFDR are achieved at Nyquist. Measured DNL is within ±0.75 LSB, and INL is within ±1.5 LSB in 28-nm CMOS.

## 电路结构与关键方法

论文提出了一种采用开关死区（SDZ）环形放大器的 12 位两级流水线 ADC 架构（如图 3 所示）。放大过程分为高速欠阻尼阶段 ΦA1 和稳定精确建立阶段 ΦA2，通过 VBP 和 VBN 控制两个独立共源放大器产生动态死区，有效优化了单位增益带宽（UGBW）与相位裕度（PM）之间的折衷。此外，采用 PVT 补偿的开关时间生成器来跟踪 PVT 变化并确定最佳切换时间 TΦA1。

## 实现边界与校准口径

本设计采用 28-nm CMOS 工艺制造，有效芯片面积为 0.026 mm²。ADC 核心在 1-V 电源电压下工作，总功耗为 23.1 mW（其中放大器 6.1 mW、Flash 4.2 mW、SAR 4.9 mW、时钟 5.5 mW、数字 1.7 mW、基准 1.5 mW）。输出经过 125 分频。校准方面，采用了一次性（one-time）位权重和增益校准来修正电容失配与级间增益误差。

## 已核证据范围

基于 3 个测试芯片（Chip1, Chip2, Chip3）的实测结果。如图 4 所示，在 2.8 GS/s 采样率下，低频输入时测得 SNDR 为 59.6 dB、SFDR 为 69.5 dB；Nyquist 输入下测得 SNDR 为 58.2 dB、SFDR 为 67.5 dB。如图 5 所示，在 ±5% 电源电压和 40~85°C 温度变化范围内，无进一步调谐或校准时，SNDR 变化量分别在 2.0 dB 和 1.8 dB 以内。实测 DNL 在 ±0.75 LSB 以内，INL 在 ±1.5 LSB 以内（如图 S1 所示）。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Comparison between static deadzone, dynamic deadzone and proposed switched-deadzone ringamp.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. Detailed circuit of the amplifier and its bias circuit and PVT simulation results of the amplifier.*

