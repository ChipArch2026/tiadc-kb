---
type: paper
ti_id: TI063
status: 核心图文已读（非逐页全文精读）
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2012
author: "Chun-Ying Chen; Jiangfeng Wu; Juo-Jung Hung; Tianwei Li; Wenbo Liu; Wei-Ta Shih"
architecture: "Two-way time-interleaved Pipeline ADC; per slice SHA, three 2.5-bit MDAC stages, 6-bit Flash/encoder backend"
channels: 2
channel_scope: "Two interleaved 1.5-GS/s slices"
fs_gss: 3.0
resolution_bits: 12
process: "40 nm digital CMOS"
sndr_db: "58 dB (Table II; exact input tone not stated there)"
sfdr_db: ""
power_mw: 500
power_scope: "Measured ADC 500 mW at 2.5 V, area 0.4 mm². For >51 dB SNDR at 1.5-GHz input, an additional 35 mW internal input-buffer setting is described; keep it separate from headline."

pdf_pages: "1–9 (physical)"
evidence_level: 核心图文已读（非逐页全文精读）
tags: [paper, ti-adc, literature-review, non-sar-comparison]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形", "TI-ADC整机与交织组织"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI063
---

# A 12-Bit 3 GS/s Pipeline ADC With 0.4 mm² and 500 mW in 40 nm Digital CMOS

> [!success] 原PDF关键架构/电路/测量页已渲染并目视检查；这是核心图文级分析，不代表逐页全文精读、版图核验或复现验证。

## 文献信息

- **TI 编号**：TI063
- **作者**：Chun-Ying Chen; Jiangfeng Wu; Juo-Jung Hung; Tianwei Li; Wenbo Liu; Wei-Ta Shih
- **刊物/年份**：JSSC / 2012
- **原PDF**：（1–9 (physical)）
- **架构**：Two-way time-interleaved Pipeline ADC; per slice SHA, three 2.5-bit MDAC stages, 6-bit Flash/encoder backend
- **性能记录**：SNDR 58 dB (Table II; exact input tone not stated there)；SFDR 待核实/未以可比单值记录；功耗 500 mW（Measured ADC 500 mW at 2.5 V, area 0.4 mm². For >51 dB SNDR at 1.5-GHz input, an additional 35 mW internal input-buffer setting is described; keep it separate from headline.）
- **分类**：非 TI-SAR 对照架构；该分类不代表技术继承关系。
- **导航**：[[00-从这里开始]] · TI-ADC 论文总表：逐篇信息 · TI-ADC 总调研表与入门总结

## 两路流水架构与局部电源

原PDF p.2 Fig.2 显示两个1.5-GS/s slice交织到3 GS/s；每slice包括SHA、三个2.5-bit MDAC和6-bit Flash/encoder后端。数字滤波器处理通道时序失配，但已核图文不足以称为闭环自动校准。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

p.4 Fig.6 是adaptive local rails方框图，图示Vcm约1.25 V、VDD1约1.75 V、VSS1约0.75 V；放大器使用2.5 V域。它不是详细LDO晶体管原理图。Fig.7对比参考电压外推/over-ranging和dummy comparator思路；不从系统框图臆造内部晶体管连接。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 测量与功耗

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Table II（p.7）报告3 GS/s下SNR 61 dB、SNDR 58 dB、500 mW@2.5 V、0.4 mm²。该表未列精确输入音调。正文说明100 MHz–1.5 GHz约60 dB SNR，峰值SNDR58 dB，至1.2 GHz大于50 dB；1.5 GHz输入下达到>51 dB时需要额外35 mW输入buffer设置。

## 复现路线

按Fig.2建立双路流水行为模型，先评估交织时序误差如何进入频谱，再用Fig.6方框图约束电压域/开关耐压分配；对Fig.7参考外推与dummy comparator做可控比较。MOS级电源保护、LDO环路、参考网络细节需从完整原文和器件模型补充。

