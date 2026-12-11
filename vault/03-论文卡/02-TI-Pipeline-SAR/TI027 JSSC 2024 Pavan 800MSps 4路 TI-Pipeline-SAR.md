---
sndr_db: 73.5
review_stage: "visually_verified_key_original_pdf_pages_not_full_paper"
resolution_bits: "4-way 7-bit TI-SAR backend; system equivalent 12.5-bit"
channels: 4
type: paper
status: 核心图文已读
created: 2026-11-04
venue: "JSSC"
year: 2024
author: "Shanthi Pavan; Saravana Manivannan; Nishanth Basavaraj"

pdf_page: "JSSC Vol59 No1 2024 compilation PDF p.270–282; Fig.5 p.274, Fig.13–15 p.279, Fig.21 p.282"
architecture: "连续时间流水 ADC，4路 TI-SAR 后端"
process: "65 nm CMOS"
power_scope: "59mW@1.2V measured CTP ADC circuit (not TI-SAR backend); OFF-CHIP digital reconstruction filter power excluded, ~27mW is synthesis estimate"
fs_gss: 0.8
power_mw: 59
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 027 2024 核心图文文献卡", "TI-SAR 027 补录文献卡"]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["bandwidth_mismatch"]
paper_id: TI027
---
# Analysis and Design of Wideband Filtering ADCs Using Continuous-Time Pipelining

## 原始 PDF 与范围
> [!info] 关键原图已读，非全篇每张图精读。
> JSSC 2024 Jan 合订 PDF **p.270–282（印刷 268–280）**，实际打开 p.272、274、279、282；验证 Fig.5 continuous-time pipelined filter、Fig.13–15 实测频谱和半速率模式、Fig.21 作者功耗比较图。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 架构：并非独立的 4-way TI-SAR 芯片
- 主结构是三级 **continuous-time pipeline (CTP)**，每级的 DAC/量化误差经过 RC 低通/持续时间反馈；末级是 **4-way interleaved SAR ADC**。整体同等效果是一个 **6th-order、约106MHz 带宽 Butterworth** filter 再接 **12.5-bit 800MS/s** ADC；不能称 59mW 为 TI-SAR 后端独立功耗。
- Fig.5 p.274 中不同 stage 的时间路径和数字 FIR reconstruction 用来在后端合成输出，并利用热噪声估计数字 reconstruction filter taps 的**前台**过程（注意：不是常规 SAR CDAC LMS 权重校准）。
- input double-sampling quantizer 降低强 out-of-band blocker 对信号转移的影响；等效滤波器抑制带外信号，亦有 **half-rate mode 400MS/s** 输出。

## 硅片实测指标
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- **fs=800MS/s**、ADC 100MHz 信号带宽，Fig.13(a) p.279 的动态范围 DR≈**76dB**，峰值 SNDR 在 fin20/55/70MHz 附近 **73.5/73.1/71.5dB**（以图注/内嵌数值为准）；Fig.13(b) 有 16K FFT 的 PSD。
- Fig.15 p.279：fin≈20MHz，full rate 800MS/s **SNDR73.5dB**，half rate 400MS/s **72.8dB**；不是同时两颗独立 ADC 的功耗点。
- Fig.14 的小信号输入带内噪底（图内约−155.5dBFS/Hz）是功率谱密度，不应当写成另一组输入条件下的 SNDR。
- p.282 结论：65nm CMOS、**1.2V / 59mW**（实测片上 CTP ADC；**数字 FIR 重构在片外，约27mW 的重构计算功耗为作者综合估计，未包含在59mW中**），约 100MHz signal BW。Fig.21 和传统滤波器的横向对照属于作者系统分析，不能直接等同同工艺同测量条件。

## 边界
- 此论文必须归入 **含 TI-SAR 子级的混合 CT pipeline ADC**，不仅是 SAR interleaver；数字重构、reconstruction tap identification、前台输入噪声和 CTP stage 时序均为整体性能的重要组成。
- 尚未在 Spectre 复现 RC parasitic/linearity、四路后端比较器连接或重构系数。

## 结构和原文位置
- [[TI-SAR结构 027 2024 已核对核心图文]]
- [[TI027 JSSC 2024 Pavan 800MSps 4路 TI-Pipeline-SAR#TI027|总表 TI027]]
