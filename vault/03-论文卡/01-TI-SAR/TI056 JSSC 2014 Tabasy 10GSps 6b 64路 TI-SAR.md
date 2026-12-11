---
review_stage: "selected_original_PDF_circuit_and_measurement_pages_verified"
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2014
author: "Ehsan Zhian Tabasy; Ayman Shafik; Keytaek Lee; Sebastian Hoyos; Samuel Palermo"

pdf_page: "JSSC 2014 p.6 Fig8–9, p.10 embedded controls, p.13 Fig21–22 measured BER, p.14 Fig23"
architecture: "64-way TI successive-approximation-based ADC front-end"
fs_gss: 10
resolution_bits: 6
channels: 64
power_mw: 79.1
process: "65 nm CMOS"
power_scope: "10GS/s ADC with embedded equalization consumes 79.1mW incl front-end T/H, ref/common-mode buffer and clock phase generation; 0.33mm² core; not entire wireline RX DSP"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 056 2014 核心图文文献卡", "TI-SAR 056 2014 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "输入缓冲与宽带接口", "比较器与异步SAR", "FFE/DFE与接收均衡"]
mismatch_focus: ["timing_skew"]
paper_id: TI056
---
# A 6 bit 10 GS/s TI-SAR ADC With Low-Overhead Embedded FFE/DFE Equalization for Wireline Receiver Applications

## 原始论文与图文边界
> [!info] JSSC 2014 论文 PDF p.3/6/10/13，实际查看 Fig.8–9 SAR/FFE/DFE schematic+timing、Fig.21–22 measured BER/bathtub；p.14 Fig.23 功耗来自原文。局部时序尚未作版图后仿。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- **64路×156.25MS/s=10GS/s** 的 6-bit TI-SAR；采样前端有 time-interleaved T/H 与 reference/common-mode buffer。不是在采样后再挂一颗完整数字均衡器，而是在 **SAR CDAC switching network** 合并 **2-tap embedded FFE** 和 **1-tap embedded DFE**。
- Fig.8–9 p.6：输入跨片内 T/H 延迟采样，CDAC reference 的码控电平实现 FFE postcursor 的电荷加权；DFE 从先前量化结果反馈，利用 redundant cycle 放宽反馈 critical loop，同时保持 main cursor 信号幅度。
- 图中 `sampling phase`、`FFE/DFE update phase`、`SAR bit decisions` 的顺序决定能否在 100ps UIs 下完成，不能只看等效 2tap/1tap 频率响应就判断时序可复现。

## 实测链路与功耗
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- Fig.21 p.13 为 **10Gb/s PRBS** 经10-inch FR4 channel 的 measured digitized 6b ADC output，对比 noEQ / only1tap DFE / only2tap FFE / both；Fig.22 p.13 为 **6/10/15-inch FR4** 实测 bathtub curves，对应不同插损。眼口/BER 等是 **ADC-based RX path 测量**，不是 ADC 单音 SNDR 仪器曲线。
- p.14 结论说明在所实现 tap 系数范围内有效信道的 Nyquist insertion loss **约低于20dB**；后续大损耗拓扑是 future plan，不能写成原型已经支持30dB Nyquist loss。
- **79.1mW** 为带 embedded EQ 的 ADC 功耗（含 input T/H/ref/common-mode buffer 与 clock phase generator）；65nm GP CMOS、1.1V、core area **0.33mm²**；FoM 0.48pJ/conv-step 以 **ERBW ENOB** 计，不能当 10Gb/s PRBS 的每bit均衡开销。详见 p.13/14 Fig.23。
- 若做 wireline 复现，优先仿真 T/H 延迟、CDAC 符号/tap weight、decision-feedback closure 与 BER，而不直接假定可推广到 PAM4 56Gb/s。

## 原始来源
[[TI-SAR结构 056 2014 已核对核心图文]] · [[TI056 JSSC 2014 Tabasy 10GSps 6b 64路 TI-SAR#TI056|TI056]]
