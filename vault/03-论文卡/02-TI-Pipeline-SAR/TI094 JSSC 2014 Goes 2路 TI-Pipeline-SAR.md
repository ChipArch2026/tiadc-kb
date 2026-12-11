---
type: paper
paper_id: "TI094"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "JSSC 2014 12"
year: 2014
author: "Frank van der Goes; Christopher M. Ward; Santosh Astgimath; Han Yan; Jeff Riley; Zeng Zeng; Jan Mulder; Sijia Wang; Klaas Bult"

pdf_page: "PDF 2 Fig.JSSC Fig.1–2 architecture and residue timing; original JSSC p.1–2 + later measured results"
architecture: "Two interleaved 2-stage pipelined SAR converters with integrator-based residue amplifier and background calibration"
channels: "2"
fs: "80 MS/s"
resolution: "11 ENOB (system)"
process: "28 nm CMOS"
sn_dr: "68 dB low fin"
sf_dr: ""
power: "1.5 mW"
power_scope: "1.5mW measured ADC with on-chip reference generator, no external components required; actual test equipment power excluded; same silicon as ISSCC 2014 11.4, not a separate ADC"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形", "CDAC与参考网络"]
mismatch_focus: ["none_or_single_channel"]
---
# A 1.5mW 68dB SNDR 80MS/s 2× Interleaved Pipelined SAR ADC in 28nm CMOS

> [!info] 来源与核验级别
> 原 PDF **CAND-014** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI094**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**Two interleaved 2-stage pipelined SAR converters with integrator-based residue amplifier and background calibration**。通道：2；采样率：80 MS/s；分辨率：11 ENOB (system)；工艺：28 nm CMOS。

- JSSC p.2 Fig.1 shows 2-way SAR pipeline with coarse SAR, integrator-based residue amplification and fine SAR (each channel interleaved half-rate).
- JSSC p.2 Fig.2 residue timing: interleaving staggers first-stage SAR and integration so current is only used where needed.
- Abstract/background calibration and integrator noise filtering reduce power compared with closed-loop RA; DAC switching and finite reference settling are deliberately exploited.
- JSSC extension of ISSCC 2014 11.4 (same chip). Use JSSC note for full equations and measured conditions; don't double-count DIGEST.

## 测量与功耗边界

- 原文实测/条件：JSSC original abstract: measured fs80MS/s with 11 ENOB /68dB SNDR at low input frequency; power1.5mW incl onchip reference, low-fin FoMW9.1fJ, FoMS172.2dB
- SNDR：68 dB low fin。
- SFDR：—（未确认）。
- 功耗：**1.5 mW**。1.5mW measured ADC with on-chip reference generator, no external components required; actual test equipment power excluded; same silicon as ISSCC 2014 11.4, not a separate ADC
- 图号：Fig.JSSC Fig.1–2 architecture and residue timing; original JSSC p.1–2 + later measured results；原始 PDF：

> [!warning] 比较限制
> 68dB is SNDR at low fin, not a guarantee at Nyquist. '11 ENOB' is system result not literal raw bit count of each pipeline stage.

## 结构卡与交叉对照

- [[TI-SAR结构 094 2014 已核对核心图文]]：双路流水SAR低功耗动态残差积分器/参考建立优化。
- [[TI094 JSSC 2014 Goes 2路 TI-Pipeline-SAR#TI094|TI094]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
