---
type: thesis-book
tb_id: TB14
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "eetop_cn_ADC_Verification_1"
doc_kind: "EDA技术手册"
primary_track: "混合信号建模与验证"
author: "Cadence Design Systems"
institution: "Cadence Design Systems"
year: "2023"
has_chapters: false
tags: [thesis-book, progressive-disclosure]
---
# TB14 Cadence 2023 模拟ADC验证与性能评估快速上手指南 RAK

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]] · `list_theses_and_books(doc_id='eetop_cn_ADC_Verification_1')`

- **英文原名**：*ADC Verification Rapid Adoption Kit (RAK)*
- **作者与机构/出版方**：Cadence Design Systems（Cadence Design Systems, 2023）
- **所属核心赛道**：`混合信号建模与验证` · **文献类型**：`EDA技术手册`
- **MCP 分章检索 `doc_id`**：`eetop_cn_ADC_Verification_1`

## 一、核心工程与学术价值

本文档是Cadence官方针对10位SAR ADC设计的Rapid Adoption Kit (RAK)，系统讲解了基于Spectre与ADE环境的模数转换器（ADC）关键指标验证与“分而治之”法（Divide and Conquer）的ENOB综合计算方法。涵盖动态比较器表征、电容式DAC失配与蒙特卡洛分析、时钟发生器相位噪声及电源抑制比分析，是现代混合信号集成电路设计中ADC顶层仿真与性能预算分解的经典工程实操指南。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **Module 1 & 2 (概述与ENOB评估方法)**：核心讲解SAR ADC架构参数、45nm CMOS工艺背景以及基于“分而治之”法将各项非理想性（量化噪声、kT/C噪声、比较器噪声、失配、时钟抖动等）折算至输入端的ENOB预算表格计算原理。\n- **Module 3 (动态比较器表征)**：重点介绍动态比较器瞬态噪声、噪声特性、失调电压及工艺角跨越测试的Testbench搭建与仿真方法。\n- **Module 4 (电容DAC表征与失配分析)**：学习CAPDAC单元电容失配提取及Monte Carlo统计分析方法。\n- **Module 5 & 6 (时钟发生器与顶层ADC计算)**：讲解时钟噪声、PSS/Pnoise电源抑制分析，以及顶层ADC Transient、Transient Noise与Run Plan联合仿真。\n- **致谢与附录**：可跳过。

## 三、什么情况下应该按章调取本书？

当在设计SAR ADC时需要进行系统级ENOB噪声预算分解、动态比较器噪声/失调仿真、电容DAC失配蒙特卡洛分析、或利用Cadence ADE进行顶层ADC PSS/Pnoise与瞬态噪声仿真时，应查阅此文档。
