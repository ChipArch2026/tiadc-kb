---
card_id: "ST150"
layer: "L2"
card_type: "structure_card"
title: "A 6 b 5 GS/s 4 Interleaved 3 b/Cycle SAR ADC"
paper_id: "TI050"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "TI-ADC整机与交织组织"
source: "tiadc-kb 0.9.0-preview.1"
---

# A 6 b 5 GS/s 4 Interleaved 3 b/Cycle SAR ADC

> [!info] 来源和范围
> TI050 JSSC 2016 Chan 5GSps 6b 4路 TI-SAR；Luna 渲染并查看 Fig. 2–3、14–15；原文 PDF 2,10；本地归档为整页图。。原始全页图可能包含多幅子图，具体 Fig. 编号见下。

**原文 PDF 第 2 页**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**原文 PDF 第 10 页**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

四路交织、单路每周期 3 bit；动态前置放大器输出插值、fractional DAC switching 与边界检测码覆盖降低开销和错误。

## 指标与边界

5 GS/s、2.413 GHz：30.76 dB SNDR、43.12 dB SFDR，625 倍抽取；1 V 下 5.5 mW；6 GS/s 时 1.2 V、10.6 mW，工况不可混用。

## 限制与后续

Fig. 2–3、14–15 的详细分析、作者假设和未经确认部分见论文卡。尚未对所有器件及 PVT 情形逐项验证；没有建立可复现电路。
## 结构导航与原论文（自动索引）

- **原论文**：TI050 JSSC 2016 Chan 5GSps 6b 4路 TI-SAR；**总表**：TI050
- **功能分类**：比较器与异步SAR、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
