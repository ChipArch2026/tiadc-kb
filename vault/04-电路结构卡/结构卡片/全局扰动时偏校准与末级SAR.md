---
type: ic_structure
structure_id: "ST015"
category: "交织时钟与时偏调节"
year: 2024
venue: "JSSC"
process: "28 nm CMOS"
source_paper: "JSSC 2024 Cao 全局抖动时偏校准"
status: 已核对核心图文
aliases: ["global dither", "sampling skew", "SAR", "全局扰动", "时偏"]
contains: []
part_of: []
compares_with: ["ST007", "ST008", "ST009"]
derived_from: []
relation_status: 技术对照，不证明演化
tags: [电路结构, ti-sar, timing-skew]
module_types: ["交织时钟与时偏调节", "数字校准与失配修正"]
paper_id: TI009
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
calib_mode: "background"
venue_group: "JSSC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
mismatch_focus: ["timing_skew"]
topology_note: "时钟与校准"
---
# 全局扰动时偏校准与末级SAR

> [!info] 原文
> JSSC 2024 Cao 全局抖动时偏校准，Fig. 7–8 与 Fig. 18；PDF 第 9 页，印刷 p. 4219。张明磊教授署名。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构与原理

每个交织通道由四个 3 bit 流水级和一个 4 bit flash-assisted SAR 末级组成（Fig. 18，pp. 4218–4219）。因此这是一篇**含 SAR 后端的 TI 流水混合 ADC**，而不是每一级均为 SAR。全局扰动在输入缓冲公共路径注入，利用 PN 控制、数字误差估计和 DCDL 纠正时偏（Fig. 7–8）。

## 指标与边界

4 路、12 GS/s、28 nm，5.71 GHz 输入时 54.1 dB SNDR 和 66 dBc SFDR；FFT 输出 539 倍抽取。芯片 179.8 mW 不包含片外数字校准。不能把输入扰动称为对所有输入、PVT 情况均无代价。

## 技术关系

可与 [[相邻自相关交织时偏校准]]、[[HPF辅助斜率检测与随机参考ADC时偏校准]]、[[7与8路拆分交织及数字时偏修正]] 比较检测路径与条件；不推断直接继承关系。
## 结构导航与原论文（自动索引）

- **原论文**：JSSC 2024 Cao 全局抖动时偏校准；**总表**：[[03-论文速查97篇#TI009|TI009]]
- **功能分类**：[[按电路功能查原始论文#交织时钟与时偏调节|交织时钟与时偏调节]]、[[按电路功能查原始论文#数字校准与失配修正|数字校准与失配修正]]
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：[[7与8路拆分交织及数字时偏修正]]、[[HPF辅助斜率检测与随机参考ADC时偏校准]]、[[TI-SAR结构 016 2026 核心图文]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
