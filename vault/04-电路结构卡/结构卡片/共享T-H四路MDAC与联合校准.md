---
type: ic_structure
structure_id: "ST010"
category: "TI-ADC整机与交织组织"
year: 2026
venue: "CICC"
process: "28 nm"
source_paper: "[[CICC 2026 Cao 单采样四路MDAC与后台位权校准]]"
status: 已核对核心图文
aliases: ["TI-SAR", "校准"]
contains: []
part_of: []
compares_with: []
derived_from: []
relation_status: 未确认演化
tags: [电路结构, ti-adc, ti-sar]
module_types: ["采样与自举开关", "CDAC与参考网络", "数字校准与失配修正", "流水线、残差与噪声整形", "TI-ADC整机与交织组织"]
paper_id: TI002
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
calib_mode: "background"
venue_group: "CICC"
research_group: "西电_朱樟明_刘术彬_沈易"
mismatch_focus: ["gain_mismatch", "offset_mismatch"]
topology_note: "层级共享"
---
# 共享T-H四路MDAC与联合校准

> [!info] 原文定位
> [[CICC 2026 Cao 单采样四路MDAC与后台位权校准]]；Fig. 2–5，PDF 第 2–3 页。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

单个全速 T/H 采样后被动共享给四路 MDAC，再由八路 SAR 转换；共用 PN 统计的差值估计位权、均值估计 offset。

## 指标与边界

4 GS/s，1.99911 GHz 输入下整芯片 58.3 dB SNDR、77.9 dB SFDR；79.8 mW 含输入缓冲，后台算法片外。

## 设计权衡

共享衰减约 0.5；MDAC 建立和输入阈值访问率会影响精度和校准，公共采样不等于零抖动。

## 结构关系

属于上述论文中的结构或校准路径；尚未确认与其他卡片的直接演化。

## 后续

其他图表和器件细节以来源论文笔记中的阅读范围为准；未新增仿真结果。
## 结构导航与原论文（自动索引）

- **原论文**：[[CICC 2026 Cao 单采样四路MDAC与后台位权校准]]；**总表**：[[CICC 2026 Cao 单采样四路MDAC与后台位权校准#TI002|TI002]]
- **功能分类**：[[按电路功能查原始论文#采样与自举开关|采样与自举开关]]、[[按电路功能查原始论文#CDAC与参考网络|CDAC与参考网络]]、[[按电路功能查原始论文#数字校准与失配修正|数字校准与失配修正]]、[[按电路功能查原始论文#流水线、残差与噪声整形|流水线、残差与噪声整形]]、[[按电路功能查原始论文#TI-ADC整机与交织组织|TI-ADC整机与交织组织]]
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：[[12GSps 层级共享欠采样前端]]、[[38GSps 低占空比加速自举采样开关]]、[[56GSps 参数增益采样保持前端]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
