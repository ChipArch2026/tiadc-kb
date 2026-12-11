---
type: paper
paper_id: "TI088"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2017 16.5"
year: 2017
author: "John P. Keane; Nathaniel J. Guilar; Dusan Stepanovic; Bernd Wuppermann; Charles Wu; et al."

pdf_page: "PDF 397 Fig.16.5.1–16.5.7"
architecture: "16×500MS/s 1-bit/cycle synchronous SAR with StrongARM unresolved-decision detection (URD) and split capacitive DAC"
channels: "16"
fs: "8 GS/s"
resolution: "10-bit DAC, 11.2b with URD-level encoding; 12-bit digital output"
process: "28 nm CMOS"
sn_dr: ""
sf_dr: ""
power: "300 mW ADC"
power_scope: "Total analog180mW (incl clock/reference/bias) + digital120mW (incl radix converter, on-chip 96kb memory and counters) at0.9/1.1/1.9V; excludes digital I/O power"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
calib_mode: "background"
research_group: "伯克利_斯坦福_UCLA"
circuit_modules: ["比较器与异步SAR", "CDAC与参考网络"]
mismatch_focus: ["none_or_single_channel"]
---
# An 8GS/s Time-Interleaved SAR ADC with Unresolved Decision Detection Achieving −58dBFS Noise and 4GHz Bandwidth in 28nm CMOS

> [!info] 来源与核验级别
> 原 PDF **CAND-008** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI088**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**16×500MS/s 1-bit/cycle synchronous SAR with StrongARM unresolved-decision detection (URD) and split capacitive DAC**。通道：16；采样率：8 GS/s；分辨率：10-bit DAC, 11.2b with URD-level encoding; 12-bit digital output；工艺：28 nm CMOS。

- Fig.16.5.1: 16 slices each500MS/s; 10b binary split DAC (two 5b halves) with ~0.8b redundancy and sequential latch reset suppressing code-dependent VREF current.
- Fig.16.5.2: 4GHz divider/regeneration and per-slice reference distribution; clock jitter and interchannel skew have different error paths.
- Fig.16.5.3–4: StrongARM comparator produces complementary decision latch bits. XNOR detects unresolved decisions; flagged and subsequent bits masked, generating an additional decision level, not conventional repeated comparison or raw digital sorting.
- Fig.16.5.5: observed 4GHz bandwidth and ENOB rolloff; 10^15 error-free samples produce **statistical evidence**, but failure rate <10⁻18 is explicitly extrapolated.

## 测量与功耗边界

- 原文实测/条件：Measured fs8GS/s, 4GHz bandwidth; peak SNR56dB at -2dBFS; ENOB8.8 @207MHz and7.8 @3.82GHz; 1015 samples no observed metastability errors, <1e-18 rate extrapolated not directly measured
- SNDR：—（未确认，不能将SNR或ENOB直接冒充）。
- SFDR：—（未确认）。
- 功耗：**300 mW ADC**。Total analog180mW (incl clock/reference/bias) + digital120mW (incl radix converter, on-chip 96kb memory and counters) at0.9/1.1/1.9V; excludes digital I/O power
- 图号：Fig.16.5.1–16.5.7；原始 PDF：

> [!warning] 比较限制
> Do not report -58dBFS input-referred noise as SNDR. 11.2b refers augmented resolution of the SAR/URD levels, whereas output is truncated to12bits; no silicon measurement of an absolute <1e-18 error event rate.

## 结构卡与交叉对照

- [[TI-SAR结构 088 2017 已核对核心图文]]：StrongARM未决判决检测、分段DAC与顺序复位。
- [[TI088 ISSCC 2017 Keane 16路 TI-SAR#TI088|TI088]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
