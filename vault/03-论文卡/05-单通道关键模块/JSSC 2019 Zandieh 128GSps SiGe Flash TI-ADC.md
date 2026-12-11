---
type: paper
ti_id: TI041
status: 核心图文已读（非逐页全文精读）
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2019
author: "Alireza Zandieh; Peter Schvan; Sorin P. Voinigescu"
architecture: "Two-way 5-bit Flash ADC; antiphase 64-GS/s channels; up to 128 GS/s combined"
channels: 2
channel_scope: "Two 64-GS/s antiphase channels; maximum combined rate 128 GS/s"
fs_gss: 128.0
resolution_bits: 5
enob_bits: "4.6 @ 1 GHz; 4.4 @ 21 GHz; 4.0 @ 32 GHz"
process: "55 nm SiGe BiCMOS"
sndr_db: ""
sfdr_db: ""
power_mw: 1250
power_scope: "Authors assign 1.25 W to ADC boundary; includes analog/clock distribution, excludes 65-GHz single-ended-to-differential clock buffer; combo chip is 1.8 W and assigns second latch to DAC. Moving second latch into ADC bubble logic adds 160 mW."

pdf_pages: "21–31 (physical; print pp. 2375–2385)"
evidence_level: 核心图文已读（非逐页全文精读）
tags: [paper, ti-adc, literature-review, non-sar-comparison]
venue_group: "JSSC"
arch_family: "single_channel_building_block"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "比较器与异步SAR"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI041
---

# Design of a 55-nm SiGe BiCMOS 5-bit Time-Interleaved Flash ADC for 64-Gbd 16-QAM Fiberoptics Applications

> [!success] 原PDF关键架构/电路/测量页已渲染并目视检查；这是核心图文级分析，不代表逐页全文精读、版图核验或复现验证。

## 文献信息

- **TI 编号**：TI041
- **作者**：Alireza Zandieh; Peter Schvan; Sorin P. Voinigescu
- **刊物/年份**：JSSC / 2019
- **原PDF**：（21–31 (physical; print pp. 2375–2385)）
- **架构**：Two-way 5-bit Flash ADC; antiphase 64-GS/s channels; up to 128 GS/s combined
- **性能记录**：SNDR 待核实/未以可比单值记录；SFDR 待核实/未以可比单值记录；功耗 1250 mW（Authors assign 1.25 W to ADC boundary; includes analog/clock distribution, excludes 65-GHz single-ended-to-differential clock buffer; combo chip is 1.8 W and assigns second latch to DAC. Moving second latch into ADC bubble logic adds 160 mW.）
- **分类**：非 TI-SAR 对照架构；该分类不代表技术继承关系。
- **导航**：[[00-从这里开始]] · TI-ADC 论文总表：逐篇信息 · TI-ADC 总调研表与入门总结

## 架构与采样前端

原PDF p.23 Fig.2 展示两路交织、反相工作的 5-bit Flash 通道；系统最大采样率 128 GS/s。Fig.3 将比较器lane拆为前置放大和锁存级。p.25 Figs.7–8 分别呈现采样信号分配和输入buffer/THA电路。图中可见的晶体管连接仅按标注描述，不从框图臆测器件尺寸或未标出的偏置。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 测量结果与功耗口径

Table I（p.31）给出 ENOB：4.6 bit@1 GHz、4.4 bit@21 GHz、4.0 bit@32 GHz；p.30 Figs.20–21 展示多采样率下的输入频率曲线。论文文字报告 128 GS/s 时大信号带宽34 GHz、110 GS/s时32 GHz。没有从曲线读数补造单点SFDR。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

p.29 Fig.17与正文区分1.8 W的ADC-DAC组合芯片和作者指定的1.25 W ADC边界。该ADC边界排除65-GHz单端转差分输入时钟buffer；组合测试芯片还把第二级latch分配给DAC。作者指出若典型ADC应用将第二级latch移入bubble logic，ADC需增加160 mW。面积与耗电结论必须随边界一起引用。

## 复现阅读路线

先按Fig.2重画交替采样/编码时序，再由Fig.7–8建立采样前端和THA的小信号/开关级模型；对输入频率和采样率扫描，以Fig.20–21为曲线形状对照。比较器器件尺寸、偏置和版图寄生需回到原文电路说明并另行提取，当前卡不提供猜测值。

