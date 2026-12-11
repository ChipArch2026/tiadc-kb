---
type: thesis-book
tb_id: TB07
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "2025_Zhaokai_Liu_Automated_Data_Converters_UCB_EECS-2025-21"
doc_kind: "博士论文"
primary_track: "AIC模拟自动化与强化学习"
author: "Zhaokai Liu"
institution: "UC Berkeley EECS"
year: "2025"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB07 Zhaokai Liu 2025 伯克利博士论文 自动与工艺可移植ADC生成框架与SAR-VCO架构

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Automated and Process-Portable Generation of Data Converters*
- **作者与机构/出版方**：Zhaokai Liu（UC Berkeley EECS, 2025）
- **所属核心赛道**：`AIC模拟自动化与强化学习` · **文献类型**：`博士论文`
- **MCP 分章检索 `doc_id`**：`2025_Zhaokai_Liu_Automated_Data_Converters_UCB_EECS-2025-21`

## 一、核心工程与学术价值

本文系统阐述了基于 Berkeley Analog Generator (BAG) 的自动化与工艺可移植模数转换器 (ADC) 生成框架。论文深入探讨了传统电压域 SAR ADC、时间域 VCO-based ADC 以及混合架构（SAR-VCO）与时间交织（Time-Interleaved）技术的电路级实现与参数化自动生成流程，并在 Intel 22FFL 和 Intel 16 工艺中成功流片验证了多通道 TI SAR-VCO ADC 原型，实现了高能效与高采样率的平衡。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- Chapter 1: 绪论与研究背景，了解自动化 ADC 生成器的动机与目标。
- Chapter 2: 高速 ADC 设计综述，深入对比传统电压域（SAR、Pipelined）、时间域（VCO-based、TDC）及时间交织架构的原理与优缺点。
- Chapter 3: 模拟设计自动化与 BAG 工作流，核心学习基于 BAG 框架的电路参数化生成、原理图/版图自动化流程与优化方法。
- Chapter 4: 提案 ADC 生成器的核心构建模块，详细剖析自举采样开关、SAR ADC、VCO-based ADC 及环形放大器等关键电路设计与公式推导。
- Chapter 5: 生成的原型与测试结果，结合 Intel 22FFL 与 Intel 16 工艺下多通道 TI SAR-VCO ADC 的实测性能，评估生成器方法的有效性。

## 三、什么情况下应该按章调取本书？

当需要研究基于 Berkeley Analog Generator (BAG) 的模拟电路自动化生成、自举采样开关设计、SAR 与时间域 VCO-based ADC 混合架构设计，或是时间交织（TI）ADC 的版图自动化与性能评估时，应当查阅本文。
