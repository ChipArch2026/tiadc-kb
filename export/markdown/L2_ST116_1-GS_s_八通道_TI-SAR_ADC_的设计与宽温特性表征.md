---
card_id: "ST116"
layer: "L2"
card_type: "structure_card"
title: "1-GS/s 八通道 TI-SAR ADC 的设计与宽温特性表征"
paper_id: "TI016"
arch_family: "ti_sar"
signal_domain: "voltage_time"
venue_group: "Other_Preprint"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "交织时钟与时偏调节"
source: "tiadc-kb 0.9.0-preview.1"
---

# 1-GS/s 八通道 TI-SAR ADC 的设计与宽温特性表征

> [!info] 来源和范围
> TI016 Other_Preprint 2026 赵津 1GSps 10b 8路 TI-Pipeline-SAR；Luna 渲染并查看 Fig. 1、4–6；原文 PDF 3,5；本地归档为整页图。。原始全页图可能包含多幅子图，具体 Fig. 编号见下。

**原文 PDF 第 3 页**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**原文 PDF 第 5 页**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

八路异步 SAR，每路 125 MS/s；失配在片外软件估计并回写片上可调延时，局部参考缓冲降低相互耦合。比较器 offset 由 1-bit ΣΔ 控制与 ΔV DAC 校正。

## 指标与边界

55 nm、1 GS/s、10 bit、22.36 mW；25°C 时 49.9878/450.0122 MHz 平均 SNDR 分别约 41.80/40.56 dB。温度从 −25 到 95°C，ENOB 6.37–6.79 bit，片外估计主机不计入芯片功耗。

## 限制与后续

Fig. 1、4–6 的详细分析、作者假设和未经确认部分见论文卡。尚未对所有器件及 PVT 情形逐项验证；没有建立可复现电路。
## 结构导航与原论文（自动索引）

- **原论文**：TI016 Other_Preprint 2026 赵津 1GSps 10b 8路 TI-Pipeline-SAR；**总表**：TI016
- **功能分类**：交织时钟与时偏调节、数字校准与失配修正、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：7与8路拆分交织及数字时偏修正、HPF辅助斜率检测与随机参考ADC时偏校准、TI-SAR结构 031 2021 核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
