---
type: ic_structure
structure_id: 'ST253'
category: "比较器与异步SAR"
year: 2016
venue: JSSC
process: '32 nm CMOS SOI'
source_paper: '[[TI052 JSSC 2016 Kull 90GSps TI-SAR]]'
status: 已核对核心图文
aliases: ['alternate comparators','set-and-up/down CDAC','asynchronous SAR']
contains: []
part_of: ['ST152']
compares_with: ['ST248']
derived_from: []
relation_status: '仅方法对照；演化未核实'
tags: [电路结构, ti-sar, comparator, core-reviewed]
module_types: ["比较器与异步SAR", "CDAC与参考网络"]
paper_id: TI052
arch_family: "ti_sar"
signal_domain: "voltage"
calib_mode: "background"
venue_group: "JSSC"
research_group: "其他高校与工业界"
mismatch_focus: ["offset_mismatch"]
topology_note: "异步SAR双比较器与CDAC开关"
---
# TI052 alternating comparator与set-up-down SAR

> [!info] 来源
> JSSC 2016 Kull et al. PDF p.8 Fig.12、Fig.13、Table I；原始 PDF 中间两张电路图及原生正文已核对，不包含单管级 sizes。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 架构与相序

- Fig.12 中由 **decision detector** 触发异步bit-cycle，比较器1完成某位后，比较器2执行下一位而比较器1复位。此法把 reset 从 critical path 拿走；作者估计比单比较器快约30%，不是硅片同条件A/B实测。
- 在非冗余DAC中 metastability 最坏只需在终端决策前额外等待一次，作者利用相应时间执行 comparator-offset calibration；该**子ADC比较器offset为片上后台校准**，不同于 interchannel offset 的片外扣除。
- Fig.13 的 set-and-up/down CDAC 使比较器输入common-mode稳定；8bit 64way用一个额外 redundancy cycle 来减少MSB settling，6bit 32way不采用此redundancy。不能把8bit的cycle表硬套到6bit架构。

**Fig.13 与 SAR 结构原页**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 复现优先级

- 先验证两个 comparator reset/decision non-overlap、非冗余及有冗余模式下 CDAC RC settling、comparator common-mode，后处理 skew/gain 需独立测试。
- 与 [[TI047 preamp与StrongArm比较器]] 对照时只比较多比较器延迟路径，不能默认同器件尺寸或同偏置。

[[TI-SAR结构 052 2016 已核对核心图文]] · [[TI052 JSSC 2016 Kull 90GSps TI-SAR]]
## 结构导航与原论文（自动索引）

- **原论文**：[[TI052 JSSC 2016 Kull 90GSps TI-SAR]]；**总表**：[[TI052 JSSC 2016 Kull 90GSps TI-SAR#TI052|TI052]]
- **功能分类**：[[按电路功能查原始论文#比较器与异步SAR|比较器与异步SAR]]、[[按电路功能查原始论文#CDAC与参考网络|CDAC与参考网络]]
- **同篇论文其他结构卡**：[[TI-SAR结构 052 2016 已核对核心图文]]、[[TI052 inline-demux采样与feedthrough补偿]]
- **相似方案（技术对照，非引用/演化）**：[[TI-SAR结构 037 2020 已核对核心图文]]、[[TI-SAR结构 038 2023 已核对核心图文]]、[[TI-SAR结构 042 2018 已核对核心图文]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
