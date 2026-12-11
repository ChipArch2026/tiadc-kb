---
type: paper
paper_id: "TI095"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2013 26.2"
year: 2013
author: "Erwin Janssen; Kostas Doris; Athon Zanikopoulos; Alessandro Murroni; Gerard van der Weide; Yu Lin; et al."

pdf_page: "PDF 466 Fig.26.2.1–26.2.7"
architecture: "Four bootstrapped front-end T/Hs × sixteen 11b reduced-radix SAR subADCs per quarter (64 total) with central background and per-quarter startup calibration"
channels: "4 front-end T/H ×16 SAR=64"
fs: "3.6 GS/s"
resolution: "11 bit"
process: "65 nm CMOS"
sn_dr: "≈54dB at DC, ≈50dB @1GHz"
sf_dr: ""
power: "795 mW"
power_scope: "795mW full chip ADC reported includes front-end T/H and startup/background calibration; 16k memory integrated; 110fs RMS jitter is estimated including external clock; 570fs RMS skew estimated, not corrected as background timing LMS"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "voltage_time"
primary_category: "采样与自举开关"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["采样与自举开关", "数字校准与失配修正"]
mismatch_focus: ["timing_skew"]
---
# An 11b 3.6GS/s Time-Interleaved SAR ADC in 65nm CMOS

> [!info] 来源与核验级别
> 原 PDF **CAND-015** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI095**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**Four bootstrapped front-end T/Hs × sixteen 11b reduced-radix SAR subADCs per quarter (64 total) with central background and per-quarter startup calibration**。通道：4 front-end T/H ×16 SAR=64；采样率：3.6 GS/s；分辨率：11 bit；工艺：65 nm CMOS。

- Fig.26.2.1: 4 bootstrapped T/H each feed quarter ADC (QADC) containing16 radix-reduced 11b SAR slices, central BG engine and four local QCAL blocks.
- Fig.26.2.2–3: reduced-radix SAR current-steering main DAC, comparator preamp and bootstrapped chopping MUX; 12 SAR cycles plus resampling for 11 bits.
- Fig.26.2.4: SUCAL weights/offset/gain at startup with CALDACs; continuous BGCAL separately estimates front-end T/H offset/gain and subADC comparator drift with pseudo-random chopping.
- Fig.26.2.5–6: measured spurs after background calibration; jitter/skew residual measured or inferred from SNR rolloff, not an auto-skew correction loop.

## 测量与功耗边界

- 原文实测/条件：Measured 3.6GS/s, 1.2Vpp diff, 1.2V+2.5V rails, input BW>5GHz, THD≈−71dB DC and better than −55dB to2.5GHz, spur below −80dBFS following 1.5s background operation
- SNDR：≈54dB at DC, ≈50dB @1GHz。
- SFDR：—（未确认）。
- 功耗：**795 mW**。795mW full chip ADC reported includes front-end T/H and startup/background calibration; 16k memory integrated; 110fs RMS jitter is estimated including external clock; 570fs RMS skew estimated, not corrected as background timing LMS
- 图号：Fig.26.2.1–26.2.7；原始 PDF：

> [!warning] 比较限制
> Do not equate startup calibration, background offset/gain and uncorrected skew. 1.5s convergence from startup cannot be attributed to 16k sample memory length.

## 结构卡与交叉对照

- [[TI-SAR结构 095 2013 已核对核心图文]]：4×16层级交织、前台CALDAC与后台chopping失调/增益校准。
- [[TI095 ISSCC 2013 Janssen TI-SAR#TI095|TI095]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
