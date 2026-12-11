---
type: paper
ti_id: TI026
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2024
author: "Rishabh Mittal; Hajime Shibata; Sharvil Patil; Erik Krommenhoek; Prawal Shrestha; Gabriele Manganaro; Anantha P. Chandrakasan; Hae-Seung Lee"
architecture: "连续时间两级流水 ADC；首级双路交织 sub-ADC/DAC；第二级 VCO ADC"
channels: 2
channel_scope: "首级 sub-ADC-DAC 两路交织，不代表完整 ADC 的输出通道数"
fs_gss: 6.4
process: "16 nm FinFET"
sndr_db: "61.6 dB"
sfdr_db: "68 dB"
power_mw: 240.0
power_scope: "ADC 芯片功耗；DRF 在片外重构，未报告片外 DRF 功耗"

pdf_pages: "188–198"
evidence_level: 核心图文已读（非逐页全文精读）
tags: [paper, ti-adc, literature-review]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "流水线、残差与噪声整形", "时间域VTC/TDC与时量化"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI026
---
# A 6.4-GS/s 1-GHz BW Continuous-Time Pipelined ADC With Time-Interleaved Sub-ADC-DAC Achieving 61.7-dB SNDR in 16-nm FinFET

> [!success] 原 PDF 关键架构、校准/时序和测量图已渲染并目视核对；本文按物理 PDF 页码引用。这是核心图文级分析，不代表逐页全文或逐晶体管核验。

## 文献信息

- **TI 编号**：TI026
- **作者**：Rishabh Mittal; Hajime Shibata; Sharvil Patil; Erik Krommenhoek; Prawal Shrestha; Gabriele Manganaro; Anantha P. Chandrakasan; Hae-Seung Lee
- **刊物/年份**：JSSC / 2024
- **原 PDF**：（PDF 物理页 188–198）
- **架构**：连续时间两级流水 ADC；首级双路交织 sub-ADC/DAC；第二级 VCO ADC
- **通道口径**：首级 sub-ADC-DAC 两路交织，不代表完整 ADC 的输出通道数
- **测量指标主记录**：SNDR 61.6 dB；SFDR 68 dB；功耗 240 mW
- **相关入口**：[[JSSC 2024 Mittal CT Pipeline TI SubADC-DAC#TI026|逐篇总表]] · TI-ADC 论文总表：结构与指标 · [[00-从这里开始]]

## 结构与工作过程

Fig. 1（原 PDF p.189）和 Fig. 4（p.190）给出两级连续时间流水架构。没有前置采样保持器：输入先经延迟线进入首级，首级为 4-bit 连续时间量化级，内部有两路相差 180° 的 sub-ADC-DAC 通道；两个通道各以 6.4 GHz 工作，等效 sub-ADC-DAC 采样率为 12.8 GHz。首级 sub-DAC 电流与延迟输入相减形成连续时间残差，残差经级间放大器/低通网络送入 6.4-GHz VCO ADC。数字端组合首级两路与后级结果。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Eq. (1)–(2)（p.189）给出重构关系：$D_{out}=D_1+H_{DRF}(z)D_2$。滤波器用于跟踪级间传递函数并在数字端抵消首级误差；本文样机的数字重构滤波器（DRF）在片外实现，LMS 用于优化 FIR 系数。因此，这项工作的片上 ADC 功耗不包含片外 DRF 的实现功耗。

Fig. 8（p.194）可见首级延迟线、两路交替工作的 Flash sub-ADC 与 sub-DAC 及残差电流相减路径。原文 p.194 还说明 sub-DAC 由 2-bit coarse 和 8-bit fine 组成。该图能证明功能级信号路径；这里不从简化框图推断未画出的晶体管级连接。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 实测结果与边界

| 项目 | 论文数据 | 证据 |
|---|---:|---|
| 工艺、采样率、带宽 | 16-nm FinFET；6.4 GS/s；1 GHz | 原 PDF pp.188–190；Table I p.197 |
| SNDR / SFDR | Table I：61.6 / 68 dB | Table I p.197 |
| 低频/高频峰值 SNR | 206.25 MHz：61.7 dB；993.75 MHz：60.8 dB | Figs. 15–16，p.195 |
| 面积 / 总功耗 | 0.77 mm² / 240 mW | Abstract p.188；功耗分项 p.197 |

题名写“61.7-dB SNDR”，但摘要/正文报告的是低频峰值 **SNR 61.7 dB**、高频峰值 SNR 60.8 dB；Table I 的 SNDR/SFDR 为 **61.6/68 dB**。本库将 Table I 的 SNDR 记为 61.6 dB，并保留题名与正文的术语/数值差异，不把 SNR 和 SNDR 合并。

Fig. 17（p.196）显示输入频率扫描；该图以 ADC 输出约 −1 dBFS 设置输入幅度。Fig. 18 的 SNR/SNDR/SFDR 频率曲线与在每个频点重新优化幅度的 SNR 曲线有不同测试条件，不能把两种设置视作完全相同。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 校准与功耗口径

- p.194：级间放大器用小正弦、关闭 sub-ADC-DAC 路径并以第二级作观测代理来校准；延迟线则用较大正弦在 50–1000 MHz 扫描并观察泄漏、手动调节。原文描述不是片上自动后台校准。
- p.197 的模拟子电路分项为两路 sub-ADC-DAC 各 44 mW、级间放大器 9 mW、后级 ADC 80 mW，合计 177 mW。与芯片总计 240 mW 的差额 63 mW 在该分项中没有归属说明，不推断为某一数字/时钟模块。
- DRF 片外实现；其功耗未包含在 240 mW，也未单独报告。

## 复现路线

1. 在 MATLAB/Python 建立 Fig. 1 和 Eq. (1)–(2) 的连续时间行为模型，分别建模 $G_{DLY}(s)$、首级量化/重构、$G_{DAC}(s)$、$H_1(s)$ 与第二级量化噪声。
2. 先验证两路 sub-ADC-DAC 的交替采样时序、延迟匹配和残差，再加入 FIR/LMS 片外重构；分别统计 206.25 MHz 和接近带边输入下的 SNR、SNDR、SFDR。
3. 电路级复现时，先从作者公开图中的信号路径和 Table I 条件建 testbench；本笔记没有原始版图、晶体管尺寸或完整滤波器系数，不能直接据此声称完成 transistor-level reproduction。

## 可追溯证据与未决项

- 架构：Fig. 1 p.189、Fig. 4 p.190；首级路径：Fig. 8 p.194；实测：Figs. 15–18 pp.195–196；指标：Table I p.197。页码均为 PDF 物理页。
- 标称总位数未在本次已核证据中确认，故不填位数；首级 4-bit 不等于整机分辨率。
- 题名 SNDR 与正文 SNR/Table I 存在上述差异；DRF 片外功耗缺失；240 mW 分项未覆盖的 63 mW 未归属。
- 本卡是核心图文级分析，不是逐页、逐晶体管全文精读。

## 关系与研究定位

本卡把原文明确的结构、可见图中信息和测量边界分别记录；没有证据表明该工作是库中其他设计的直接技术继承，因此不新增 `derived_from` 关系。可通过 TI-ADC 论文总表：结构与指标 与其他架构按指标条件对照。
