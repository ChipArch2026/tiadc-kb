---
type: paper
status: 核心图文已读
review_stage: selected_original_pdf_pages_visually_verified
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2021
author: "Haoyu Zhuang; Jiaxin Liu; He Tang; Xizhu Peng; Nan Sun"

pdf_page: "78; 80-81; 85-87"
architecture: "3-way fully dynamic CIFF time-interleaved noise-shaping SAR"
fs_gss: 0.4
channels: 3
process: "40 nm CMOS"
sndr_db: 69.1
sfdr_db: 81
power_mw: 8.5
power_scope: "整颗ADC，1.1 V；含comparator 3.3、CDAC 1.0、clock 0.3、digital 3.9 mW；不含外部信号源"
tags: [paper, ti-sar, core-reviewed, original-visual-checked]
aliases: ["TI-SAR 034 2021 核心图文文献卡", "TI-SAR 034 2021 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "清华_孙楠_揭路"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["dac_or_interstage_nonlinearity"]
paper_id: TI034
---
# A Fully Dynamic Low-Power Wideband Time-Interleaved Noise-Shaping SAR ADC

> [!info] 阅读证据（2026-11-04）
> 已独立直接查看原始 PDF 第 81、86 页的实际渲染图及关键区域放大；当前卡升级为 **核心图文已读**，不等于全文精读或电路复现。

## 架构与机制（Luna 视觉草稿）
- **3 路**交织、400 MS/s 总采样；40 nm CMOS、1.1 V；每路 10-bit CDAC 含 2 位 redundancy（**CDAC 位数不直接等同于整机标称位数**）。
- **Fig. 3–4，PDF p.80 / 印刷 p.2682**：比较 CIFF 与 EF；采用被动 SC IIR 的 CIFF，把积分 residue 馈入带多个差分输入路径的 **summing comparator**，避免静态 summing amplifier。Fig. 4 标注约 1×、3×、12× 相对权重；大小不用于推算未标出的 MOS 尺寸。
- **Fig. 5(a)(b)，PDF p.81 / 印刷 p.2683**：Channel 1–3 共用 Cint1/Cint2，Vres、Vint1、Vint2 传递/积分；15 个 clock phase 中穿插三路采样、四位 Comp1 决策、四位 Comp2 决策及 φns1/φns2。图示和作者文字支持相位机制，不等于晶体管级 non-overlap 已复现。

**Fig. 5 原始 PDF 第 81 页：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 指标、测量条件与功耗边界
- **Fig. 13，PDF p.86 / 印刷 p.2688（实测）**：fin=6.24 MHz、输入 −0.54 dBFS、OSR=4、BW=50 MHz；SNDR=69.1 dB，作者给出 SFDR=81 dB。
- **Fig. 14–15，PDF p.87（实测）**：OSR=6 时 BW=33.3 MHz、SNDR=73.7 dB、Walden FoM=32.1 fJ/conversion-step；**不可与 OSR=4 的 50 MHz 带宽混写为同点**。
- **Fig. 11–12 / Table I，PDF p.85–86**：全 ADC 8.5 mW；comparators / bootstrapped analog 3.3 mW、CDAC switching 1.0 mW、clock generator 0.3 mW、digital 3.9 mW；0.125 mm²；OSR4 时 FoM 36.3 fJ/step。
- **Fig. 10，PDF p.85**：CDAC 版图与寄生抑制讨论属于 post-layout 分析；不是独立硅片寄生测量。Fig. 8–9 关于 comparator 增益变化、mismatch robustness 为仿真分析。

**Fig. 13 / Table I 原始 PDF 第 86 页：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 待完成的独立图文复核
- 以 PDF p.80–81、85–87 与 Luna 草稿对照，再核查 Fig. 3–5 的每条残差路径/开关相位、Fig. 8–9 统计条件；未核实内容不能用于电路复现尺寸。
- 本文没有从上述测量页得到后台数字校准已开启的证据；勿将结构本征鲁棒性当作数字后台校准成绩。
- [[TI-SAR结构 034 2021 已核对核心图文]] · [[TI034 JSSC 2021 Zhuang 400MSps 3路 TI-SAR#TI034|TI034]] · 原图来源索引


## 2026-11-04 原始 PDF 关键页独立视觉复核

- **直接核实的原图**：原始 PDF p.81 Fig.5 可见三路 Channel<1:3>、Comp1/Comp2、Cint1/Cint2、φns1/φns2及 15 相时序；p.86 Fig.12 功耗 8.5mW=3.3mW analog+1.0mW CDAC+0.3mW clock+3.9mW digital，Fig.13 输入 6.24MHz、−0.54dBFS、OSR4、BW50MHz。
- **范围/待办**：其它 p.80/85/87 图的逐元件分析仍主要根据 Luna 旧草稿；非全文精读。
- **证据层级**：核心图文已读；选定关键页已直接目视，其他原有 Luna 记录保留为来源，不宣称全文所有 Fig./Eq. 均核验。
