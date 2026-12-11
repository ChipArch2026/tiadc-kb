---
type: paper
paper_id: "TI091"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2015 26.7"
year: 2015
author: "Hyeok-Ki Hong; Hyun-Wook Kang; Dong-Shin Jo; Dong-Suk Lee; Yong-Sang You; Yong-Hee Lee; Ho-Jin Park; Seung-Tak Ryu"

pdf_page: "PDF 667 Fig.26.7.1–26.7.6"
architecture: "4-way 10b 2.6bit/cycle SAR with SIG-DAC, dual REF-DAC and 5 comparator multistep hardware retirement"
channels: "4"
fs: "1.7 GS/s"
resolution: "10 bit"
process: "45 nm CMOS"
sn_dr: "55.3 dB low fin; 51.2dB near Nyquist"
sf_dr: ""
power: "15.4 mW"
power_scope: "15.4mW measured complete TI-SAR core at1.7GS/s/1.2V; 173.6CV² SIG/REF-DAC switching energy is a design/operation model not measured chip power"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "CDAC与参考网络"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["CDAC与参考网络", "比较器与异步SAR"]
mismatch_focus: ["none_or_single_channel"]
---
# A 2.6b/cycle-Architecture-Based 10b 1.7GS/s 15.4mW 4×-Time-Interleaved SAR ADC with a Multistep Hardware-Retirement Technique

> [!info] 来源与核验级别
> 原 PDF **CAND-011** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI091**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**4-way 10b 2.6bit/cycle SAR with SIG-DAC, dual REF-DAC and 5 comparator multistep hardware retirement**。通道：4；采样率：1.7 GS/s；分辨率：10 bit；工艺：45 nm CMOS。

- Fig.26.7.1: single-channel 2.6b/cycle 10b ADC has one signal DAC, two REF-DACs and five comparators; redundant decision boundaries support multistep retirement.
- Fig.26.7.2–3: unused REF-DAC/comparator retired after coarser decision phases to reduce energy while keeping enough redundancy; source reports ±12 and ±2 LSB correction windows.
- Fig.26.7.4 DAC switching energy is a design comparison (173.6CV²) with prior art, not a directly measured mW figure.
- Fig.26.7.5–6 measured spectra and SFDR/SNDR vs fin; off-chip comparator offset foreground calibration distinct from a continuously running skew LMS.

## 测量与功耗边界

- 原文实测/条件：Measured 1.7GS/s@1.2V; SNDR >55.3dB for 1MHz low-frequency input, >51.2dB near Nyquist, comparator offset calibrated foreground; skew RMS <570fs estimated from measurement, 0.057mm² ADC core
- SNDR：55.3 dB low fin; 51.2dB near Nyquist。
- SFDR：—（未确认）。
- 功耗：**15.4 mW**。15.4mW measured complete TI-SAR core at1.7GS/s/1.2V; 173.6CV² SIG/REF-DAC switching energy is a design/operation model not measured chip power
- 图号：Fig.26.7.1–26.7.6；原始 PDF：

> [!warning] 比较限制
> Avoid assuming every decision is exactly 2.6bit of information. Skew<570fs is estimated, not a measured local time register.

## 结构卡与交叉对照

- [[TI-SAR结构 091 2015 已核对核心图文]]：多位每周期SAR、冗余硬件退役/双REF-DAC。
- [[TI091 ISSCC 2015 Hong 4路 TI-SAR#TI091|TI091]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
