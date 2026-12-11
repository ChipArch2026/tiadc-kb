---
type: ic_structure
structure_id: "ST005"
category: "采样与自举开关"
year: 2026
venue: "CICC"
process: "28 nm"
source_paper: "[[CICC 2026 Liu 张明磊 12GSps 层级共享欠采样ADC]]"
status: 已核对核心图文
compares_with: ["ST003", "ST004"]
derived_from: []
relation_status: 明确区分组成与对照
aliases: ["HSI", "hierarchical sharing", "欠采样", "sub-sampling", "电荷共享"]
tags: [电路结构, ti-adc]
module_types: ["采样与自举开关", "TI-ADC整机与交织组织"]
paper_id: TI003
arch_family: "ti_sar"
signal_domain: "voltage"
calib_mode: "calibration_free_or_uncalibrated"
venue_group: "CICC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
mismatch_focus: ["timing_skew"]
topology_note: "层级共享"
---
# 12GSps 层级共享欠采样前端

> [!info] 定位
> **层级共享** · CICC 2026 · 工艺：28 nm  
> 来源：[[CICC 2026 Liu 张明磊 12GSps 层级共享欠采样ADC]]，Fig. 2、4；印刷 pp. 2–3；原文 PDF 第 2–3 页。

公共首级采样后，被动共享给四个较慢分支，再由子 buffer 驱动 ADC。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

时序为首级采样、分支被动电荷共享、子 buffer 建立并送入 ADC。论文报告共享幅度约 0.67，D2S 有效增益约 1.65；近似值不能当作精确系统增益。Fig. 4 首级电容约 40 fF。

## 指标及边界

12 GS/s ADC 在 33.001 GHz 输入报告 36.2 dB SNDR、43.0 dB SFDR，FFT 输出抽取 1875；这是整机欠采样结果。

## 设计权衡

公共采样可减少首级分支间差异，但共享衰减、后级建立、buffer 噪声及带通频率规划仍重要。

## 结构关系

可与 [[72GSps 层级交织采样前端]] 和 [[56GSps 参数增益采样保持前端]] 比较，当前仅标记技术对照，**不假设演化来源**。

## 复现状态

仅完成原文和已有笔记的核心图文核对；尚无可直接导入 Virtuoso 的验证网表、PDK 器件尺寸或仿真结果。后续若建立复现工程，记录 PDK、测试平台、版本、波形与参数，并与论文指标分开。
## 结构导航与原论文（自动索引）

- **原论文**：[[CICC 2026 Liu 张明磊 12GSps 层级共享欠采样ADC]]；**总表**：[[CICC 2026 Liu 张明磊 12GSps 层级共享欠采样ADC#TI003|TI003]]
- **功能分类**：[[按电路功能查原始论文#采样与自举开关|采样与自举开关]]、[[按电路功能查原始论文#TI-ADC整机与交织组织|TI-ADC整机与交织组织]]
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：[[38GSps 低占空比加速自举采样开关]]、[[56GSps 参数增益采样保持前端]]、[[72GSps 双路径自举采样开关]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
