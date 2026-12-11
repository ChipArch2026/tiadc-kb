---
card_id: "ST134"
layer: "L2"
card_type: "structure_card"
title: "Fully dynamic CIFF TI NS-SAR：被动积分与多路径动态比较器"
paper_id: "TI034"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "清华_孙楠_揭路"
calib_mode: "background"
primary_category: "TI-ADC整机与交织组织"
source: "tiadc-kb 0.9.0-preview.1"
---

# Fully dynamic CIFF TI NS-SAR：被动积分与多路径动态比较器

> [!info] 阅读证据（2026-11-04）
> 已独立直接查看原始 PDF 第 81、86 页的实际渲染图及关键区域放大；当前卡升级为 **核心图文已读**，不等于全文精读或电路复现。

## 原始 PDF 页面

**Fig. 5，PDF p.81 / 印刷 p.2683：3 路 CDAC、共享 Cint 和 15 相时序**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig. 12–13 / Table I，PDF p.86：功耗与实测频谱**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 作者提出的拓扑与时序（依据 Luna 已看原图草稿）
- Fig. 3–4（PDF p.80）：CIFF 把 SC IIR residue 送到加权 summing comparator，不用静态 summing amplifier；多输入比较器路径标 1×、3×、12×。
- Fig. 5（PDF p.81）：三路 TI，Cint1/Cint2 共享，Comp1/Comp2 依不同 logical phase 决策；φns1、φns2 组织 charge sharing。图示不提供每个 MOS 的尺寸和完整非交叠验证。
## 量化条件与边界
- **实测**：400 MS/s、OSR4/BW 50 MHz、fin 6.24 MHz、−0.54 dBFS，SNDR 69.1、SFDR 81 dB（Fig. 13, PDF p.86）。
- **不同点**：OSR6/BW 33.3 MHz，SNDR 73.7 dB（Fig.15, p.87），不与前述带宽合并。
- **功耗**：ADC 8.5 mW（1.1 V），含 comparator/bootstrapped analog 3.3、CDAC 1.0、clock 0.3、digital 3.9 mW；不是单个 comparator 独立功耗。
- **仿真**：版图寄生与 comparator gain variation 的结论（Fig. 8–10）非硅后统计。
## 结构对照与复现状态
- 与 ST140 **作方法对照**：本结构 CIFF + 动态比较器；ST140 midway error-feedback + summing preamp。此链接仅比较，不表示技术传承。
- 独立视觉复核、器件尺寸、寄生、采样波形及 Spectre 复现均**未完成**。

## 来源

TI034 JSSC 2021 Zhuang 400MSps 3路 TI-SAR · TI034 · 原图索引

## 2026-11-04 原始 PDF 关键页独立视觉复核

- **直接核实的原图**：原始 PDF p.81 Fig.5 可见三路 Channel<1:3>、Comp1/Comp2、Cint1/Cint2、φns1/φns2及 15 相时序；p.86 Fig.12 功耗 8.5mW=3.3mW analog+1.0mW CDAC+0.3mW clock+3.9mW digital，Fig.13 输入 6.24MHz、−0.54dBFS、OSR4、BW50MHz。
- **范围/待办**：其它 p.80/85/87 图的逐元件分析仍主要根据 Luna 旧草稿；非全文精读。
- **证据层级**：核心图文已读；选定关键页已直接目视，其他原有 Luna 记录保留为来源，不宣称全文所有 Fig./Eq. 均核验。
## 结构导航与原论文（自动索引）

- **原论文**：TI034 JSSC 2021 Zhuang 400MSps 3路 TI-SAR；**总表**：TI034
- **功能分类**：TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、56GSps 参数增益采样保持前端、72GSps 层级交织采样前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
