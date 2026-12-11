---
type: thesis-book
tb_id: TB16
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "Li_washington_0250O_17330"
doc_kind: "硕士或本科论文"
primary_track: "TI-ADC失配与校准理论"
author: "Shuowei Li"
institution: "University of Washington"
year: "2017"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB16 Li 2017 华盛顿大学硕士论文 PCAST 自动电容阵列综合与版图生成

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*PCAST: A Practical Capacitor Array Synthesizer Targeted for SAR-ADC Implementation*
- **作者与机构/出版方**：Shuowei Li（University of Washington, 2017）
- **所属核心赛道**：`TI-ADC失配与校准理论` · **文献类型**：`硕士或本科论文`
- **MCP 分章检索 `doc_id`**：`Li_washington_0250O_17330`

## 一、核心工程与学术价值

本文介绍了 PCAST（Practical Capacitor Array Synthesizer），这是一个基于 Cadence SKILL 语言开发的实用电容阵列自动综合工具，专门针对 SAR-ADC 的金属-氧化物-金属（MOM）电容阵列设计。PCAST 能够自动生成符合对称性和匹配约束的单元电容版图、符号、网表及完整的电容阵列版图（GDSII），并自动提取寄生参数与失配特性，显著减少了手工版图的设计工作量并降低了版图错误率。论文在 180nm 至 14nm FinFET 工艺中验证了该工具的有效性。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **Chapter 1 & 2 (Introduction & Background)**: 了解 SAR-ADC 架构及电容阵列设计的核心挑战，梳理 MOM 电容与版图匹配的背景。
- **Chapter 3 (Overview of Proposed Methodology)**: 掌握 PCAST 自动综合工具的总体架构和工作流图（如图 3.1 所示）。
- **Chapter 4 (Unit Capacitor Generation)**: 核心章节，深入分析 MOM 电容结构（HPP 与 VPP）、单元电容版图生成算法以及 Pelgrom 失配系数与标准差拟合公式（如 $\sigma(\Delta C/C)$）。
- **Chapter 5 (Capacitor Array Synthesis)**: 核心章节，详细讲解电容阵列的大小计算、对称性与匹配约束下的 Placement（布局）与 Routing（布线）算法，以及冗余电容与底板/顶板连接处理。
- **Chapter 6 (Analysis and Results)**: 研读生成的单元电容版图、HFSS 三维电磁仿真模型、S 参数以及不同工艺节点（180nm 至 14nm FinFET）下的 10 位/5 位电容阵列仿真结果对比。
- **Chapter 7 (Conclusion)**: 略读，总结全文贡献。可跳过 **BIBLIOGRAPHY**。

## 三、什么情况下应该按章调取本书？

当在模拟/混合信号集成电路设计中遇到 SAR-ADC 的 MOM 单元电容版图自动生成、版图对称性与匹配约束、Pelgrom 失配参数提取，或者需要基于 Cadence SKILL 语言开发电容阵列综合（PCAST）与寄生参数提取工具时，应使用 read_paper_section 查询本书。
