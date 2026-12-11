---
type: paper
paper_id: "TI090"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2015 26.4"
year: 2015
author: "Ba-Ro-Saim Sung; Dong-Shin Jo; Il-Hoon Jang; Dong-Suk Lee; Yong-Sang You; Yong-Hee Lee; Ho-Jin Park; Seung-Tak Ryu"

pdf_page: "PDF 658 Fig.26.4.1–26.4.6"
architecture: "Two folding-flash front-end paths (4b each) + six SAR sub-channels each = 12 SAR channels; flash-assisted TI-SAR with TREF skew calibration"
channels: "2 folding-flash ×6 SAR =12"
fs: "1.6 GS/s"
resolution: "10 bit; measured ≈9 ENOB"
process: "45 nm CMOS"
sn_dr: "57.2 dB @17MHz; 56.1dB @790MHz"
sf_dr: "68 dB @17MHz; 61.2dB @790MHz"
power: "17.3 mW"
power_scope: "17.3mW measured full ADC at1.1V, F-flash analog 6.1mW + digital11.2mW; includes channel comparator offset calibration and timing reference generator"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "voltage_time"
primary_category: "数字校准与失配修正"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["采样与自举开关", "数字校准与失配修正", "比较器与异步SAR"]
mismatch_focus: ["timing_skew", "offset_mismatch"]
---
# A 21fJ/conv-step 9 ENOB 1.6GS/s 2× Time-Interleaved FATI SAR ADC with Background Offset and Timing-Skew Calibration in 45nm CMOS

> [!info] 来源与核验级别
> 原 PDF **CAND-010** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI090**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**Two folding-flash front-end paths (4b each) + six SAR sub-channels each = 12 SAR channels; flash-assisted TI-SAR with TREF skew calibration**。通道：2 folding-flash ×6 SAR =12；采样率：1.6 GS/s；分辨率：10 bit; measured ≈9 ENOB；工艺：45 nm CMOS。

- Fig.26.4.1: odd/even 2-way FATI ADC each with a 4b folding-flash and six 10b SAR channels; each SAR uses flash coarse MSB then 7b SAR including 1b redundant correction.
- Fig.26.4.2–3: 80fF designated sampler separate from CDAC; 1b sign and 3b thermometer flash code applied to unary MSB capacitors; dual input-pair/sampler folding-flash comparator reuses latches across six SARs.
- Fig.26.4.4: TREF distributed to flash/SAR channels in dedicated Pcal phase; comparator sign of TREF edge controls sampling delay trim, 160fs step within20.5ps range; charge-pump background offset calibration runs in other calibration phases.
- Fig.26.4.5–6: measured spectra at17/790MHz show the different SNDR/SFDR; 21fJ/conv-step is Nyquist FoM based on full 17.3mW chip.

## 测量与功耗边界

- 原文实测/条件：Measured fs1.6GS/s, 1.1V, fin17MHz SNDR57.2/SFDR68; fin790MHz SNDR56.1/SFDR61.2; 0.36mm² active including calibration and TREF; background offset/skew on chip
- SNDR：57.2 dB @17MHz; 56.1dB @790MHz。
- SFDR：68 dB @17MHz; 61.2dB @790MHz。
- 功耗：**17.3 mW**。17.3mW measured full ADC at1.1V, F-flash analog 6.1mW + digital11.2mW; includes channel comparator offset calibration and timing reference generator
- 图号：Fig.26.4.1–26.4.6；原始 PDF：

> [!warning] 比较限制
> 12 is number of SAR sub-channels (two F-flash plus twelve SAR); 2× refers TI flash groups, not two total SARs. 160fs is delay trim step, not measured residual RMS skew.

## 结构卡与交叉对照

- [[TI-SAR结构 090 2015 已核对核心图文]]：Folding-flash辅助SAR、TREF模拟时偏校准和比较器偏置校准。
- [[TI090 ISSCC 2015 Sung TI-SAR#TI090|TI090]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
