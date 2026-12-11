---
type: paper
paper_id: "TI084"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2023 17.4"
year: 2023
author: "Sandeep Santhosh Kumar; Masahiro Kudo; Vlad Cretu; Antoine Morineau; Atsushi Matsuda; Minori Yoshida; Masazumi Marutani; Aadil Hussain Maniyar; Jay Kumar"

pdf_page: "PDF 13, 14 Fig.17.4.1–17.4.7"
architecture: "8-way front-end S/H × 10 subADC/column = 80 asynchronous SAR subADCs; coarse/fine hybrid CDAC"
channels: "80 SAR, 8 front-end samplers"
fs: "24 GS/s"
resolution: "12 bit"
process: "7 nm FinFET"
sn_dr: "46.5 dB @7.24GHz"
sf_dr: "76 dB @7.24GHz"
power: "750 mW"
power_scope: "750mW ADC measured, includes hierarchical sampler, clock/reference and 14b digital calibration (as functional system); reference and clock test source external, not a whole RF receiver"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "采样与自举开关"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["采样与自举开关"]
mismatch_focus: ["none_or_single_channel"]
---
# A 750mW 24GS/s 12b Time-Interleaved ADC for Direct RF Sampling in Modern Wireless Systems

> [!info] 来源与核验级别
> 原 PDF **CAND-004** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI084**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**8-way front-end S/H × 10 subADC/column = 80 asynchronous SAR subADCs; coarse/fine hybrid CDAC**。通道：80 SAR, 8 front-end samplers；采样率：24 GS/s；分辨率：12 bit；工艺：7 nm FinFET。

- Fig.17.4.1: Eight front-end S/H channels drive 8 columns, each with ten 300MS/s SAR slices. Distinguish 8 timing-critical S/H clocks from 80 SAR code paths.
- Fig.17.4.2: differential 100Ω input with inductive boosting; pseudo-differential push–pull source follower, signal-side bootstrapped S/H and programmable common-mode bootstrap for bandwidth matching.
- Fig.17.4.3: SAR uses coarse/fine CDAC, double-tail comparator with programmable offset and asynchronous SAR logic; not an all-pipeline ADC.
- Fig.17.4.4–5: bandwidth/phase correction measured and power/noise breakdown. Fourteen-bit digital corrections cover channel offset/gain, memory effect, input nonlinearity and fractional-delay timing distortion.

## 测量与功耗边界

- 原文实测/条件：Measured fs24GS/s fin7.24GHz, 0.7Vpp-differential full scale, NSD -147.5dBFS/Hz, 7.2GHz signal bandwidth, area 0.9mm²
- SNDR：46.5 dB @7.24GHz。
- SFDR：76 dB @7.24GHz。
- 功耗：**750 mW**。750mW ADC measured, includes hierarchical sampler, clock/reference and 14b digital calibration (as functional system); reference and clock test source external, not a whole RF receiver
- 图号：Fig.17.4.1–17.4.7；原始 PDF：

> [!warning] 比较限制
> Fig.17.4.6 power/FoM table includes OTHER published works; do not attribute them to this chip. Clock phase adjustment ~20fs is a design-resolution statement, not direct measured RMS skew.

## 结构卡与交叉对照

- [[TI-SAR结构 084 2023 已核对核心图文]]：层级前端S/H、80 SAR子ADC、异步CDAC比较器、背景带宽/记忆效应校准。
- [[TI084 ISSCC 2023 Kumar TI-SAR#TI084|TI084]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
