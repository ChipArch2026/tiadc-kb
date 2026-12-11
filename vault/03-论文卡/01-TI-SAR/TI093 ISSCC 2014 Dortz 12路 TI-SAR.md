---
type: paper
paper_id: "TI093"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2014 22.5"
year: 2014
author: "Nicolas Le Dortz; Jean-Pierre Blanc; Thierry Simon; Sarah Verhaeren; Emmanuel Rouat; Pascal Urard; Stéphane Le Tual; Dimitri Goguet; Caroline Lelandais-Perrault; Philippe Benabes"

pdf_page: "PDF 540 Fig.22.5.1–22.5.7"
architecture: "12-way 135MS/s 9b TI-SAR with digital derivative-FIR timing skew, gain and offset background equalization"
channels: "12"
fs: "1.62 GS/s"
resolution: "9 bit"
process: "40 nm CMOS"
sn_dr: "51dB low fin; ≥48dB through 750MHz"
sf_dr: ">62dBFS (full-scale single tone)"
power: "93 mW"
power_scope: "93mW measured includes 12 SAR lanes, buffer, references and **continuous on-chip digital calibration**, latter accounts ~53% total power; 0.83mm², ~40% area digital"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "digital_or_theory"
primary_category: "数字校准与失配修正"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["数字校准与失配修正", "CDAC与参考网络"]
mismatch_focus: ["timing_skew", "gain_mismatch", "offset_mismatch"]
---
# A 1.62GS/s Time-Interleaved SAR ADC with Digital Background Mismatch Calibration Achieving Interleaving Spurs Below −70dBFS

> [!info] 来源与核验级别
> 原 PDF **CAND-013** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI093**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**12-way 135MS/s 9b TI-SAR with digital derivative-FIR timing skew, gain and offset background equalization**。通道：12；采样率：1.62 GS/s；分辨率：9 bit；工艺：40 nm CMOS。

- Fig.22.5.1: 12 independent 9b SAR (135MS/s) then digital equalization; only one shared calibration logic, no analog clock-skew feedback stated.
- Fig.22.5.2: custom lateral comb-style CDAC bottom-plate sampling with transmission gates and small reference path; comparator SAR decision clocking in each lane.
- Fig.22.5.3: each channel error ≈skew×signal derivative; derivative-based LMS estimate via digital differentiating FIR, skew effect subtracted digitally; calibration accuracy limited above 750MHz.
- Fig.22.5.4–5: measured low-fin SNDR51dB versus 48dB at750MHz and spur suppression. 'Spurs below −70dBFS' is NOT SFDR70dB; full-scale SFDR >62dBFS.

## 测量与功耗边界

- 原文实测/条件：Measured 1.62GS/s 0–750MHz, 1Vpp differential, 1.1V digital/core, input buffer1.7V; interleaving mismatch spurs below −70dBFS up to750MHz; INL/THD and QAM16 at600MHz separately plotted
- SNDR：51dB low fin; ≥48dB through 750MHz。
- SFDR：>62dBFS (full-scale single tone)。
- 功耗：**93 mW**。93mW measured includes 12 SAR lanes, buffer, references and **continuous on-chip digital calibration**, latter accounts ~53% total power; 0.83mm², ~40% area digital
- 图号：Fig.22.5.1–22.5.7；原始 PDF：

> [!warning] 比较限制
> Published band limit for derivative FIR 750MHz (<fs/2=810MHz); do not claim high-frequency timing calibration unchanged at entire Nyquist. On-chip digital consumes >half total power, unlike papers using external skew estimation.

## 结构卡与交叉对照

- [[TI-SAR结构 093 2014 已核对核心图文]]：时偏数字微分FIR/相关估计与逐路gain/offset等化。
- [[TI093 ISSCC 2014 Dortz 12路 TI-SAR#TI093|TI093]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
