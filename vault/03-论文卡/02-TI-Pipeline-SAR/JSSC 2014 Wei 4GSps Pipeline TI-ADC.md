---
type: paper
ti_id: TI058
status: 核心图文已读（非逐页全文精读）
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2014
author: "Hegong Wei; Peng Zhang; Bibhu Datta Sahoo; Behzad Razavi"
architecture: "Four-way time-interleaved Pipeline ADC; 4-bit first stage, seven 1.5-bit stages, 2-bit final stage"
channels: 4
channel_scope: "Four interleaved pipeline slices"
fs_gss: 4.0
resolution_bits: 8
process: "65 nm CMOS"
sndr_db: "44.4 dB @ Nyquist"
sfdr_db: ""
power_mw: 120
power_scope: "Measured total reported as 120 mW; p.9 breakdown sums 57 mW analog + 46 mW digital + 16 mW reference =119 mW, rounding/measurement discrepancy retained. Table I lists 1.2/1.4-V supplies without unambiguous rail assignment."

pdf_pages: "1–9 (physical)"
evidence_level: 核心图文已读（非逐页全文精读）
tags: [paper, ti-adc, literature-review, non-sar-comparison]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "伯克利_斯坦福_UCLA"
circuit_modules: ["流水线、残差与噪声整形", "TI-ADC整机与交织组织"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI058
---

# An 8 Bit 4 GS/s 120 mW CMOS ADC

> [!success] 原PDF关键架构/电路/测量页已渲染并目视检查；这是核心图文级分析，不代表逐页全文精读、版图核验或复现验证。

## 文献信息

- **TI 编号**：TI058
- **作者**：Hegong Wei; Peng Zhang; Bibhu Datta Sahoo; Behzad Razavi
- **刊物/年份**：JSSC / 2014
- **原PDF**：（1–9 (physical)）
- **架构**：Four-way time-interleaved Pipeline ADC; 4-bit first stage, seven 1.5-bit stages, 2-bit final stage
- **性能记录**：SNDR 44.4 dB @ Nyquist；SFDR 待核实/未以可比单值记录；功耗 120 mW（Measured total reported as 120 mW; p.9 breakdown sums 57 mW analog + 46 mW digital + 16 mW reference =119 mW, rounding/measurement discrepancy retained. Table I lists 1.2/1.4-V supplies without unambiguous rail assignment.）
- **分类**：非 TI-SAR 对照架构；该分类不代表技术继承关系。
- **导航**：[[00-从这里开始]] · TI-ADC 论文总表：逐篇信息 · TI-ADC 总调研表与入门总结

## 流水架构与校准边界

原PDF p.5 Fig.9 显示四路交织流水ADC及其校准通路：每路4-bit首级、七个1.5-bit级和2-bit终级。校准计算/检测包含片外部分，片上相位生成和校正属于另一个边界；不能把整条校准链称为全片上。p.5 Fig.10 是bootstrap采样开关。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 校准与实测

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.19（p.8）在 fin=1.89 GHz、fs=4 GS/s时展示SNDR由38.4 dB提高至44.4 dB。文字描述的约−60 dB杂散没有当成正式SFDR。Fig.20显示输入频率扫描。Table I列出功耗/FOM；p.9分项57+46+16=119 mW，与摘要/表题120 mW存在1 mW差异，按原文呈现，不强行调平。供电表虽出现1.2/1.4 V，但当前图表不足以无歧义映射到每个电源域。

## 复现路线

搭建四相采样时钟和流水残差级的行为模型；先对照Fig.20频响，再将Fig.9片外估计/检测与片上相位控制分开建模。图10可用于开关级采样网络拓扑复现；需回到原PDF核实器件参数、时钟幅度和负载。

