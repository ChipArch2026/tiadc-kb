---
type: paper
paper_id: "TI085"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2021 27.5"
year: 2021
author: "Chin-Yu Lin; Ying-Zu Lin; Chih-Hou Tsai; Chao-Hsin Lu"

pdf_page: "PDF 16, 17 Fig.27.5.1–27.5.7"
architecture: "Two-channel coarse/fine TI-NS-SAR with shared fine stage and passive cross-channel residue transfer"
channels: "2 TI channels, shared fine quantizer"
fs: "640 MS/s"
resolution: "noise-shaping SAR"
process: "22 nm FDSOI CMOS"
sn_dr: "66.3 dB @12MHz, 80MHz BW"
sf_dr: "73.56 dBc @12MHz spectrum"
power: "2.56 mW"
power_scope: "2.56mW measured ADC @0.87V and 640MS/s including passive residue sharing; clock/input source external, no active residue amplifier"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["none_or_single_channel"]
---
# An 80MHz-BW 640MS/s Time-Interleaved Passive Noise-Shaping SAR ADC in 22nm FDSOI Process

> [!info] 来源与核验级别
> 原 PDF **CAND-005** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI085**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**Two-channel coarse/fine TI-NS-SAR with shared fine stage and passive cross-channel residue transfer**。通道：2 TI channels, shared fine quantizer；采样率：640 MS/s；分辨率：noise-shaping SAR；工艺：22 nm FDSOI CMOS。

- Fig.27.5.1: time diagrams explain why naively interleaving two single-channel NS-SARs gives the wrong residual phase; fine-stage sharing restores causality.
- Fig.27.5.2–3: coarse/fine segmentation, back-to-back residue sampling capacitors and ping-pong residue transfer across the 2 channels; series passive residue sum, no gain op amp.
- Ideal capacitor ratio yields NTF (1−0.5 z⁻¹)/(1+0.5 z⁻¹); switch parasitic coupling to reference is canceled with an always-off dummy and symmetric routing.
- Fig.27.5.4–6: measured spectrum & DR/SNDR, comparison table. 160MHz spur is outside 80MHz signal BW and can be digitally filtered; it is not proof of full-band low spurs.

## 测量与功耗边界

- 原文实测/条件：Measured fs640MS/s, OSR4, BW80MHz, fin12MHz -0.18dBFS, SNDR66.32dB measured spectrum Fig.27.5.4, DR70.2dB; 0.87V supply
- SNDR：66.3 dB @12MHz, 80MHz BW。
- SFDR：73.56 dBc @12MHz spectrum。
- 功耗：**2.56 mW**。2.56mW measured ADC @0.87V and 640MS/s including passive residue sharing; clock/input source external, no active residue amplifier
- 图号：Fig.27.5.1–27.5.7；原始 PDF：

> [!warning] 比较限制
> Do not confuse SFDR from full 0–320MHz output plot with 80MHz in-band SNDR, nor claim 70.2dB DR equals SNDR.

## 结构卡与交叉对照

- [[TI-SAR结构 085 2021 已核对核心图文]]：双通道共享fine SAR、被动跨通道残差转移与NS求和。
- [[TI085 ISSCC 2021 Lin TI-SAR#TI085|TI085]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
