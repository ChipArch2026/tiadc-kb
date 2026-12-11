---
card_id: "ST128"
layer: "L2"
card_type: "structure_card"
title: "A 10-mW 10-ENoB 1-GS/s Ring-Amp-Based Pipelined TI-SAR ADC With Split MDAC and Switched Reference Decoupling Capacitor"
paper_id: "TI028"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "清华_孙楠_揭路"
calib_mode: "background"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# A 10-mW 10-ENoB 1-GS/s Ring-Amp-Based Pipelined TI-SAR ADC With Split MDAC and Switched Reference Decoupling Capacitor

> [!info] 来源和范围
> TI028 JSSC 2023 Zhan 1GSps 12b TI-Pipeline-SAR；Luna 渲染并查看 Fig. 14、19；原文 PDF 295,296；本地归档为整页图。。原始全页图可能包含多幅子图，具体 Fig. 编号见下。

**原文 PDF 第 295 页**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**原文 PDF 第 296 页**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

3 bit flash/MDAC 加 ringamp，后接四路交织 SAR；拆分 CDAC 为互补输入对提供偏置，并在残差建立后段接入参考去耦电容。

## 指标与边界

1 GS/s、499.6 MHz 输入，62.5 dB SNDR / 80.5 dB SFDR，5 倍抽取；core 6.9 mW，加参考缓冲共 10.6 mW。

## 限制与后续

Fig. 14、19 的详细分析、作者假设和未经确认部分见论文卡。尚未对所有器件及 PVT 情形逐项验证；没有建立可复现电路。
## 结构导航与原论文（自动索引）

- **原论文**：TI028 JSSC 2023 Zhan 1GSps 12b TI-Pipeline-SAR；**总表**：TI028
- **功能分类**：流水线、残差与噪声整形、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 018 2026 核心图文、TI-SAR结构 022 2025 已核对核心图文、TI-SAR结构 025 2025 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
