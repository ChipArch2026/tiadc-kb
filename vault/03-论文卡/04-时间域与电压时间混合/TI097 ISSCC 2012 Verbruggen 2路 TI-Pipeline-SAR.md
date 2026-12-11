---
type: paper
paper_id: "TI097"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2012 27.5"
year: 2012
author: "Bob Verbruggen; Masao Iriguchi; Jan Craninckx"

pdf_page: "PDF 645 Fig.27.5.1–27.5.7"
architecture: "Two interleaved 6b coarse + dynamic residue integrator + 7b fine SAR with factor-2 interstage/bit redundancy"
channels: "2"
fs: "250 MS/s"
resolution: "11 bit"
process: "40 nm CMOS"
sn_dr: "58.7 dB low fin @250MS/s; >56dB Nyquist"
sf_dr: ""
power: "1.7 mW"
power_scope: "1.7mW chip ADC @250MS/s, 1.1V; reference input and PC MATLAB-controlled calibration external; not proof of on-chip background LMS loop"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
primary_category: "流水线、残差与噪声整形"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形", "采样与自举开关"]
mismatch_focus: ["timing_skew"]
---
# A 1.7mW 11b 250MS/s 2× Interleaved Fully Dynamic Pipelined SAR ADC in 40nm Digital CMOS

> [!info] 来源与核验级别
> 原 PDF **CAND-017** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI097**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**Two interleaved 6b coarse + dynamic residue integrator + 7b fine SAR with factor-2 interstage/bit redundancy**。通道：2；采样率：250 MS/s；分辨率：11 bit；工艺：40 nm CMOS。

- Fig.27.5.1: shared full-rate bootstrapped front sampling switch turns off before two interleaved coarse 6b SAR branches to avoid timing skew; each contains dynamic residue amp and fine 7b SAR.
- Fig.27.5.2: step-down CDAC coarse and fine stages, comparator-driven asynchronous bit-level decisions and series sampling capacitor in coarse stage.
- Fig.27.5.3: dynamic integrating residue amplifier and fine SAR handshake; no continuously biased closed-loop OTA required.
- Fig.27.5.4–6: measured INL/DNL, near-Nyquist SNDR and energy. Foreground calibration runs via PC Matlab for comparator offset, amp gain, MSB size and channel gain/offset.

## 测量与功耗边界

- 原文实测/条件：Measured 250MS/s@1.1V, low fin SNDR58.7dB/9.5ENOB; Nyquist >56dB; 10MS/s mode 70µW; gain/offset/cap mismatch 3-step OFFLINE calibration via PC Matlab
- SNDR：58.7 dB low fin @250MS/s; >56dB Nyquist。
- SFDR：—（未确认）。
- 功耗：**1.7 mW**。1.7mW chip ADC @250MS/s, 1.1V; reference input and PC MATLAB-controlled calibration external; not proof of on-chip background LMS loop
- 图号：Fig.27.5.1–27.5.7；原始 PDF：

> [!warning] 比较限制
> Source explicitly says calibration controlled via Matlab on PC. Do not classify as fully on-chip background calibration; 70µW at10MS/s is another rate/operating point.

## 结构卡与交叉对照

- [[TI-SAR结构 097 2012 已核对核心图文]]：动态残差放大6+7b两级SAR与片外Matlab三步校准。
- [[TI097 ISSCC 2012 Verbruggen 2路 TI-Pipeline-SAR#TI097|TI097]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
