---
type: paper
paper_id: "TI089"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "JSSC 2015 12"
year: 2015
author: "Massimo Brandolini; Young J. Shin; Karthik Raviprakash; Tao Wang; et al."

pdf_page: "PDF 2 Fig.JSSC Fig.1–2, extra calibration/measurement figures in 13-page paper"
architecture: "Two interleaved 2.5b 2.5GS/s MDACs followed by eight 8b 625MS/s SARs; SHA-less pipeline/SAR hybrid"
channels: "2 front MDAC + 8 backend SAR"
fs: "5 GS/s"
resolution: "10 bit"
process: "28 nm CMOS"
sn_dr: ""
sf_dr: ""
power: "150 mW"
power_scope: "150mW chip ADC under 1.8V MDAC and 1V SAR rails; PLL jitter contaminates measured 2.35GHz SNR. Confirm exact power inclusion from detailed JSSC measurement section before cross-paper FoM ranking"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形", "比较器与异步SAR"]
mismatch_focus: ["gain_mismatch"]
---
# A 5 GS/s 150 mW 10 b SHA-Less Pipelined/SAR Hybrid ADC for Direct-Sampling Systems in 28 nm CMOS

> [!info] 来源与核验级别
> 原 PDF **CAND-009** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI089**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**Two interleaved 2.5b 2.5GS/s MDACs followed by eight 8b 625MS/s SARs; SHA-less pipeline/SAR hybrid**。通道：2 front MDAC + 8 backend SAR；采样率：5 GS/s；分辨率：10 bit；工艺：28 nm CMOS。

- JSSC original PDF p.2 Fig.2: two SHA-less 2.5b interleaved MDACs at 2.5GS/s generate amplified residue consumed by 8 interleaved 8b SARs at625MS/s.
- No stand-alone front sample-hold amplifier: MDAC overlap sampling/hold/residue timing, demanding an overrange calibration loop to correct MDAC/SAR timing mismatch.
- Fig.2 and JSSC p.1–2: SAR reference-alignment foreground loop reduces MDAC vs SAR fullscale mismatch; distinct from interchannel timing skew calibration.
- JSSC abstract p.1 measured noise and THD at500MHz and2.35GHz; reported 55.8dB SNR excluding PLL contribution is derived/conditional, NOT the actual 2.35GHz SNR.

## 测量与功耗边界

- 原文实测/条件：Original JSSC abstract: input500MHz SNR57.1dB, THD -61.8dB; fin2.35GHz SNR46.8dB including integrated PLL noise (estimated 55.8dB SNR if PLL noise excluded), THD -54.7dB
- SNDR：—（未确认，不能将SNR或ENOB直接冒充）。
- SFDR：—（未确认）。
- 功耗：**150 mW**。150mW chip ADC under 1.8V MDAC and 1V SAR rails; PLL jitter contaminates measured 2.35GHz SNR. Confirm exact power inclusion from detailed JSSC measurement section before cross-paper FoM ranking
- 图号：Fig.JSSC Fig.1–2, extra calibration/measurement figures in 13-page paper；原始 PDF：

> [!warning] 比较限制
> Same design as ISSCC2015 26.6; one project/chip, do not count two. JSSC extended version is the primary paper. Do not put SNR in SNDR field.

## 结构卡与交叉对照

- [[TI-SAR结构 089 2015 已核对核心图文]]：SHA-less MDAC两路与8路SAR后端、overrange及参考对齐。
- [[TI089 JSSC 2015 Brandolini TI-Pipeline-SAR#TI089|TI089]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
