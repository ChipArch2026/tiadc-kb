---
sfdr_db: 87.1
review_stage: "visually_verified_key_original_pdf_pages_not_full_paper"
resolution_bits: "not verified nominal bits"
fs_gss: 0.6
channels: "partial first-stage interleaving; not full-ADC channels"
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2021
author: "Yan Song; Yan Zhu; Chi-Hang Chan; Rui P. Martins"

pdf_page: "JSSC Vol56 No6 PDF p.122–132; Fig.3/4 p.124, Fig.11 p.127, Fig.18/19 p.130, Fig.20–23/TableI p.131"
architecture: "Partial-interleaving SAR-assisted noise-shaping pipeline ADC"
sndr_db: 75.2
power_mw: 2.56
process: "28 nm CMOS"
power_scope: "complete ADC 2.56mW@1V; on-chip calibration/digital correction 0.34mW (13%), dynamic amplifier <7% per original p.131"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 033 2021 核心图文文献卡", "TI-SAR 033 2021 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["dac_or_interstage_nonlinearity"]
paper_id: TI033
---
# A 40-MHz Bandwidth 75-dB SNDR Partial-Interleaving SAR-Assisted Noise-Shaping Pipeline ADC

## 原始 PDF 图文证据
> [!info] 核心图文已读（非整篇逐晶体管精读）
> JSSC 2021 Vol.56 No.6 合订 PDF **p.122–132**，本轮直接查看 p.124、127、130、131 的原页 Fig.3/4、11、18/19、20–23/Table I，核对动态 residue amplifier 与校准状态。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 架构与技术点
- **Partial-interleaving first-stage SAR** 用两套 DAC/比较器共享部分阶段以放宽三相 sampling、residue amplification 和二级转换之间的速度瓶颈；整体是 SAR-assisted **noise-shaping pipeline ADC**，不能写成全路径同频多核 TI-SAR。
- Fig.3/4 p.124：开环 dynamic amplifier 兼做 residue amplification + error-feedback (EF) sum，产生一阶 noise-shaping；二级 SAR 中再加入 residue feedforward (FF) 来缓解多个输入管对增益不匹配造成 NTF pole 偏离。
- p.127 Fig.11 的 inter-stage offset 校准、dynamic amp gain 校准/DWA 的使能条件要拆开。Fig.20 p.131 5 颗芯片、约 **10^6 samples** 才将 gain 校准误差压到 1% 内；这不等于一个 16K 测试立即完成全部芯片校准。
- 数据编码中 PRN、DWA 与 interstage offset/gain calibration 用于校正 mismatch，而不是把 75.2dB 解释为未校准 raw ADC。

## 实测结果/范围
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- 28nm CMOS，**600MS/s，40MHz BW，OSR7.5**；p.130 Fig.18 `fin=2MHz、−0.4dBFS、32768-point FFT`，**启用所有相关校准**后实测 SNR76.3dB/SNDR**75.2dB**/SFDR**87.1dB**。Fig.18 显示 DWA OFF 时 SNDR67.8dB、SFDR72.6dB，不能把两个配置混为单一输入。
- Fig.19 p.130 比较五颗样品是否启用 offset 校准，另以 **29MHz/31MHz 双音**测出 IMD3≈83.4dB；不是主 Fig.18 单音 FFT。
- Fig.21 p.131 的 full-scale **263MHz blocker** 图，需额外**1st-order 40MHz low-pass filter** 于 ADC 前衰减约17dB；两音输入带内−7dBFS，不能宣称完全不需任何前端滤波器。
- Fig.22 p.131：DR**76.6dB**，1V整机功耗 **2.56mW**；PRN/DWA/interstage offset 等校准数字相关共 **0.34mW、约13%**，dynamic amplifier <7% ADC 功耗。面积0.016mm²（p.130）。
- PVT p.131 Fig.23：作者实测 −30～120°C 温度下 SNDR>73dB，5%供电变化下 SNDR variation<1dB。

## 复现与不可推断
- 截止本轮仅核对原始系统/关键校准和实测图；尚未对开关级 EF/FF transfer F(z) 做 RTL+Spectre 全链路复现，不能把 Fig.11 图中所有 comparator reset 相位当已验证。
- 值得单独研究的是 `multi-input dynamic amp` 造成的 NTF mismatch，以及 FF path 的容错，而不是一味增大时钟交织路数。

## 结构和原文位置
- [[TI-SAR结构 033 2021 已核对核心图文]]
- [[TI033 JSSC 2021 Song 600MSps TI-Pipeline-SAR#TI033|总表 TI033]]
