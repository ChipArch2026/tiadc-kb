---
type: paper
paper_id: S046
status: 核心图文已核
created: 2026-12-10
updated: 2026-12-10
venue_group: "TCAS_TMTT_OJSSCS"
venue: "IEEE TCAS-II 2022"
year: 2022
author: "Yanbo Zhang; Zhangming Zhu"
doi: "10.1109/TCSII.2022.3169741"
arch_family: "calibration_theory_review"
signal_domain: "voltage_time"
primary_category: "基础理论与综述"
circuit_modules: ["流水线、残差与噪声整形", "时间域VTC/TDC与时量化", "比较器与异步SAR"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "theory_or_review"
research_group: "西电_朱樟明_刘术彬_沈易"
architecture: "本文是关于电压-时间域混合ADC（Voltage-Time Domain Hybrid ADC）的综述与进展教程。文章总结了SAR、TDC、VCO等基本构件的原理与局限性，重点探讨了低功耗两步式混合ADC、高速流水线/交织混合ADC以及高分辨率噪声整形（NS）混合ADC的最新进展与架构演进。"
process: "CMOS"
power_scope: "unknown"
fulltext_doc_id: "Recent_Advances_and_Trends_in_Voltage-Time_Domain_Hybrid_ADCs"
tags: [paper, time-domain-hybrid, tcas_tmtt_ojsscs, calibration-theory-review]
---
# TCASII 2022 Zhang 朱樟明 电压-时间混合域ADC架构演进与前沿综述

[[TH05-电压时间混合与时间域交织ADC技术路线图|← TH05 时间域路线图]] · [[模拟IC论文管理.base|论文分类看板]]

- **英文原题**：*Recent Advances and Trends in Voltage-Time Domain Hybrid ADCs*
- **作者与团队**：Yanbo Zhang; Zhangming Zhu（归属分组：`西电_朱樟明_刘术彬_沈易`）
- **出处与编号**：`IEEE TCAS-II 2022` · 题录号 `S046` · 全文检索 `doc_id`: `Recent_Advances_and_Trends_in_Voltage-Time_Domain_Hybrid_ADCs`

## 核心指标与测试条件

本文为综述论文（Recent Advances and Trends in Voltage-Time Domain Hybrid ADCs），不包含单一特定芯片的实测性能指标表格。

## 电路结构与关键方法

文章深入分析了SAR、TDC和VCO的原理与局限，归纳了低电压下的时间域量化方法、两步式SAR+TDC混合架构、高速流水线/交织混合架构以及基于VCO/SAR的高分辨率噪声整形（NS）混合架构，并展望了未来进一步混合化与自动化设计的趋势。

## 实现边界与校准口径

电压-时间域混合ADC综述论文，涵盖多类混合架构与基础理论分析。

## 已核证据范围

综述了电压-时间域混合ADC领域的架构发展与前沿进展。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. The classical architectures and operation principles of (a) SAR ADC, (b) TDC, and (c) VCO.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 4. 2b/cycle SAR ADC architecture utilized comparation delay time [25].*
