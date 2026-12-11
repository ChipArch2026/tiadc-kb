---
card_id: "TI051"
layer: "L2"
card_type: "paper_card"
title: "An 11b 450 MS/s Three-Way Time-Interleaved Subranging Pipelined-SAR ADC in 65 nm CMOS"
paper_id: "TI051"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
calib_mode: "foreground"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# An 11b 450 MS/s Three-Way Time-Interleaved Subranging Pipelined-SAR ADC in 65 nm CMOS

## 图文证据与架构
> [!info] JSSC 2016 原PDF **p.2/4/9/10**；Fig.1、12–15 和 Table I 已直接视觉查看；整篇未进行晶体管级复现。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- **3-way 450MS/s 11-bit subranging pipelined-SAR**，前段共用 **2-bit flash** 粗判，3路子 SAR 在第一 stage 决定剩余 coarse bits，后段有 residue gain **4×** 再通过 fine 8-bit SAR（其中校准需要额外判断位）；**1-bit stage redundancy** 限制 subrange over-range 错误。
- Fig.1 master/slave hierarchical sampling 减少 3 路时偏引起的 skew；SAR controller 采用 **Error-Decision-Correction (EDC)** 以减少高位 transition 的参考纹波。多个 comparator/OpAmp offset correction 全部在片上；**增益与 skew mismatch 多靠结构及版图约束，未使用通用数字 postprocess**。
- p.9 Fig.12 的 FFT 采集 **32768点并 decimated ×25**，fin10MHz/450MS/s：**校准前 SNDR13.7、SFDR34.1dB**，校准后 **SNDR59.6、SFDR70.4dB**。近Nyquist fin221MHz：**SNDR56.2/SFDR65.5dB**。这三组谱图不能与题名的 peak SNDR **60.8dB** 混同。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- Fig.15 p.9：offset 校准前 DNL/INL 大幅过量程，校准后 DNL约−0.35/+0.39LSB、INL约−0.64/+0.72LSB。Table I p.10：65nm、1.2V、450MS/s、11b、0.07mm²；峰值60.8dB与 Nyquist56.2dB不同。虽然摘要最后写 32fJ/conv-step at Nyquist，Table I 顶部同时列 DC FoM21与 Nyq FoM32，要保留具体频点。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- **功耗**：整 ADC **7.4mW = analog2.5 + digital4.9mW**（含片上时钟、逻辑及 offset calibration）；**没有集成 input/reference buffers**（由外部给参考），片上 300pF decoupling capacitor 占约0.028mm²。不能把该口径和集成输入buffer的设计做完全公平的 FoM 排名。
- 若复现重点：2-bit flash+subrange 译码、各级 offset 进入 residue 的符号/幅度、stage gain4和 reference divider，以及 EDC 对 DAC transition 的抑制。

## 原始来源
TI-SAR结构 051 2016 已核对核心图文 · TI051
