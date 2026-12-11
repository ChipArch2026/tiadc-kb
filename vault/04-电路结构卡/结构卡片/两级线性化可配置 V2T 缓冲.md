---
type: ic_structure
structure_id: "ST006"
category: "时间域VTC/TDC与时量化"
year: 2023
venue: "JSSC"
process: "28 nm"
source_paper: "[[JSSC 2023 Zhao 张明磊 双路时间量化SAR]]"
status: 已核对核心图文
derived_from: []
relation_status: 明确区分组成与对照
aliases: ["V2T", "VTC", "voltage to time", "电压时间转换", "时间域量化"]
tags: [电路结构, ti-adc]
module_types: ["时间域VTC/TDC与时量化"]
paper_id: TI010
arch_family: "ti_sar"
signal_domain: "voltage_time"
calib_mode: "calibration_free_or_uncalibrated"
venue_group: "JSSC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
mismatch_focus: ["none_or_single_channel"]
topology_note: "电压时间转换"
---
# 两级线性化可配置 V2T 缓冲

> [!info] 定位
> **电压时间转换** · JSSC 2023 · 工艺：28 nm  
> 来源：[[JSSC 2023 Zhao 张明磊 双路时间量化SAR]]，Fig. 3–4；印刷 p. 3589；合订本 PDF 第 303 页。

用动态跨导级与积分级的动态过程补偿 V2T 非线性，并配置时间满量程。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

第一阶段动态跨导含 flipped voltage follower 与源退化电阻，第二阶段通过放电电容和阈值检测转换为边沿时间差。调整 Gm、CP 和 RD 改变建立过程，在扩张与压缩非线性之间寻求较好线性；第二周期旁路 RD 并配置 CL。

## 指标及边界

5 bit/cycle、1 bit 冗余下，理想第二周期与第一周期转换因子比为 16，见原文 Eq. 1；不是独立电路测得的增益或误差。

## 设计权衡

增大退化改善线性可能减慢转换并增加功耗；第二周期转换因子误差、PVT 与噪声仍需考虑。

## 结构关系

本卡记录 [[JSSC 2023 Zhao 张明磊 双路时间量化SAR]] 单路 ADC 的子电路；与采样前端卡片属于不同功能块。

## 复现状态

仅完成原文和已有笔记的核心图文核对；尚无可直接导入 Virtuoso 的验证网表、PDK 器件尺寸或仿真结果。后续若建立复现工程，记录 PDK、测试平台、版本、波形与参数，并与论文指标分开。
## 结构导航与原论文（自动索引）

- **原论文**：[[JSSC 2023 Zhao 张明磊 双路时间量化SAR]]；**总表**：[[JSSC 2023 Zhao 张明磊 双路时间量化SAR#TI010|TI010]]
- **功能分类**：[[按电路功能查原始论文#时间域VTC/TDC与时量化|时间域VTC/TDC与时量化]]
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：[[TI-SAR结构 020 2026 已核对核心图文]]、[[TI-SAR结构 038 2023 已核对核心图文]]、[[TI-SAR结构 081 2026 已核对核心图文]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
