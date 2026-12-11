---
type: paper
paper_id: "TI092"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2014 22.3"
year: 2014
author: "Stéphane Le Tual; Pratap Narayan Singh; Christophe Curis; Pierre Dautriche"

pdf_page: "PDF 534 Fig.22.3.1–22.3.7"
architecture: "8-way 6b synchronous TI-SAR with single 10GS/s master T&H and charge redistribution to sub-SARs"
channels: "8"
fs: "10 GS/s"
resolution: "6 bit"
process: "28 nm UTBB FDSOI"
sn_dr: ""
sf_dr: ""
power: "32 mW"
power_scope: "32mW ADC core at1V including master T&H, input circuitry and 8 SAR quantizers; explicitly distinguish input driver stage ≈10mA from unknown external clock/source power; external 10GHz quadrature clocks supplied"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "voltage_time"
primary_category: "采样与自举开关"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["采样与自举开关", "比较器与异步SAR"]
mismatch_focus: ["timing_skew"]
---
# A 20GHz-BW 6b 10GS/s 32mW Time-Interleaved SAR ADC with Master T&H in 28nm UTBB FDSOI Technology

> [!info] 来源与核验级别
> 原 PDF **CAND-012** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI092**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**8-way 6b synchronous TI-SAR with single 10GS/s master T&H and charge redistribution to sub-SARs**。通道：8；采样率：10 GS/s；分辨率：6 bit；工艺：28 nm UTBB FDSOI。

- Fig.22.3.1–2: master top-plate T&H (100fF) captures 10GS/s signal, then successively charge-shares to eight 25fF SAR sampling caps; common sampling edge avoids separate per-channel input skew/bandwidth correction.
- Fig.22.3.3: LVT NMOS with forward body bias achieves fast master sampling without bootstrapping; no charge injection cancellation in this prototype.
- Fig.22.3.4: comparator preamp, clocked inverter and regenerative latch under FDSOI forward-body bias; figure is an actual topology, not only abstract.
- Fig.22.3.5: spectra at fs10GS/s and fin4.8/20GHz after off-chip offset spur subtraction; ENOB5.3 and4.6 correspond to different input frequencies.

## 测量与功耗边界

- 原文实测/条件：Measured 10GS/s, fin4.8GHz ENOB5.3b; fin20GHz ENOB4.6b, 20GHz analog input bandwidth; -3dBFS input; offset spurs calibrated OFF-CHIP, 0.009mm² core
- SNDR：—（未确认，不能将SNR或ENOB直接冒充）。
- SFDR：—（未确认）。
- 功耗：**32 mW**。32mW ADC core at1V including master T&H, input circuitry and 8 SAR quantizers; explicitly distinguish input driver stage ≈10mA from unknown external clock/source power; external 10GHz quadrature clocks supplied
- 图号：Fig.22.3.1–22.3.7；原始 PDF：

> [!warning] 比较限制
> Do not call the 32mW measurement 'on-chip background offset calibration': offset mismatch is corrected off-chip in reported tests. 20GHz refers analog input test bandwidth, not sampling rate.

## 结构卡与交叉对照

- [[TI-SAR结构 092 2014 已核对核心图文]]：Master T&H、无bootstrap顶板采样、FDSOI前放比较器。
- [[TI092 ISSCC 2014 Tual 8路 TI-SAR#TI092|TI092]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
