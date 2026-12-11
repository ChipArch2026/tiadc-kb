---
type: paper
paper_id: "TI096"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2013 26.5"
year: 2013
author: "Hyeok-Ki Hong; et al."

pdf_page: "PDF 472 Fig.26.5.1–26.5.6"
architecture: "2-way 9-bit nonbinary 2b/cycle SAR with switchable 1b/cycle error-correction tail and shared shift register"
channels: "2"
fs: "900 MS/s"
resolution: "9 bit"
process: "45 nm CMOS"
sn_dr: "53.7dB @5MHz; ≥51.2dB Nyquist"
sf_dr: ""
power: "10.8 mW"
power_scope: "10.8mW measured ADC 2-channel including SAR/shift register/clock at1.2V, off-chip measurement and unspecified test support excluded"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["比较器与异步SAR", "CDAC与参考网络"]
mismatch_focus: ["offset_mismatch"]
---
# An 8.6ENOB 900MS/s Time-Interleaved 2b/cycle SAR ADC with 1b/cycle Reconfiguration for Error Correction

> [!info] 来源与核验级别
> 原 PDF **CAND-016** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI096**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**2-way 9-bit nonbinary 2b/cycle SAR with switchable 1b/cycle error-correction tail and shared shift register**。通道：2；采样率：900 MS/s；分辨率：9 bit；工艺：45 nm CMOS。

- Fig.26.5.1–2: SIG-DAC + REF-DAC and 3 comparator parallel coarse decisions, 2bits/cycle; two comparator/REF-DAC retired in reconfigured 1b/cycle correction phase.
- Fig.26.5.3: nonbinary threshold weights decomposed into binary adders; no conventional 9b radix-2 DAC mapping assumed.
- Fig.26.5.4: two ADCs share physically folded shift-register to reduce relative clock routing/skew without a tunable digital delay engine.
- Fig.26.5.5: measured 900MS/s low-fin and Nyquist SNDR curves; comparator offsets corrected in foreground, not continuous LMS.

## 测量与功耗边界

- 原文实测/条件：Measured 900MS/s under1.2V after foreground comparator calibration, 5MHz input SNDR53.7dB (8.6ENOB), near Nyquist SNDR>51.2dB; 0.038mm²; per-DAC cap700fF
- SNDR：53.7dB @5MHz; ≥51.2dB Nyquist。
- SFDR：—（未确认）。
- 功耗：**10.8 mW**。10.8mW measured ADC 2-channel including SAR/shift register/clock at1.2V, off-chip measurement and unspecified test support excluded
- 图号：Fig.26.5.1–26.5.6；原始 PDF：

> [!warning] 比较限制
> This is 9-bit physical SAR achieving 8.6ENOB, not a 10-bit raw converter. The reconfiguration is part of every conversion, not reconfiguration of the physical ADC between sample-rate modes.

## 结构卡与交叉对照

- [[TI-SAR结构 096 2013 已核对核心图文]]：2b/cycle非二进制SAR→1b/cycle纠错，双路共享shift register。
- [[TI096 ISSCC 2013 Hong 2路 TI-SAR#TI096|TI096]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
