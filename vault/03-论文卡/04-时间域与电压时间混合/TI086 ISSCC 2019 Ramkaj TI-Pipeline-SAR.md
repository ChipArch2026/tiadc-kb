---
type: paper
paper_id: "TI086"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2019 3.3"
year: 2019
author: "V. Ramkaj et al."

pdf_page: "PDF 72 Fig.3.3.1–3.3.6"
architecture: "8-way passive sampling with three-stage 4b/4b/6b dynamic pipelined-SAR slices and two residue amplifiers"
channels: "8, each625MS/s"
fs: "5 GS/s"
resolution: "12 bit"
process: "28 nm CMOS"
sn_dr: "61.3 dB @600MHz; 58.5dB @2.4GHz"
sf_dr: "69.5 dB @600MHz; 65.4dB @2.4GHz"
power: "158.6 mW"
power_scope: "158.6mW measured ADC at1V, includes clock/calibration blocks, excludes output buffers (paper explicitly says total power excludes only output buffers)"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形", "交织时钟与时偏调节"]
mismatch_focus: ["timing_skew"]
---
# A 5GS/s 158.6mW 12b Passive-Sampling 8×-Interleaved Hybrid ADC

> [!info] 来源与核验级别
> 原 PDF **CAND-006** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI086**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**8-way passive sampling with three-stage 4b/4b/6b dynamic pipelined-SAR slices and two residue amplifiers**。通道：8, each625MS/s；采样率：5 GS/s；分辨率：12 bit；工艺：28 nm CMOS。

- Fig.3.3.1: passive direct input/clock intertwined Y-tree enables 8×625MS/s dynamic pipeline-SAR subADCs and mitigates analog mismatch without a static front-end input buffer.
- Fig.3.3.2: 5GHz master clock phase division and local segmented digital-to-delay tuner (6b binary+3b unary); estimated clock-jitter extraction ≈11fs in the timing circuit, not measured stand-alone total input jitter.
- Fig.3.3.3: each subADC comprises asynchronous 4b+4b+6b stages and two residue amplifiers; offset/gain digital correction and analog clock-edge skew trim are separate.
- Fig.3.3.4–5: measured spectra at 600MHz and 2.4GHz; Nyquist spectrum at 2.4GHz SNDR58.5/SFDR65.4dB, distortion partly due to external balun; power measured at 1V.

## 测量与功耗边界

- 原文实测/条件：Measured 5GS/s, 600MHz and 2.4GHz input spectra; peak ENOB≈9.4b, 65k on-chip samples; 1V supply; BW >6GHz
- SNDR：61.3 dB @600MHz; 58.5dB @2.4GHz。
- SFDR：69.5 dB @600MHz; 65.4dB @2.4GHz。
- 功耗：**158.6 mW**。158.6mW measured ADC at1V, includes clock/calibration blocks, excludes output buffers (paper explicitly says total power excludes only output buffers)
- 图号：Fig.3.3.1–3.3.6；原始 PDF：

> [!warning] 比较限制
> ISSCC 2019 digest (candidate) is one design; do not count JSSC later extension as separate chip without verifying. SNDR62.4dB is mean peak across five samples, not the same input spectrum as 61.3dB.

## 结构卡与交叉对照

- [[TI-SAR结构 086 2019 已核对核心图文]]：直采无源Y树、分段时偏DDT、3级流水SAR。
- [[TI086 ISSCC 2019 Ramkaj TI-Pipeline-SAR#TI086|TI086]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
