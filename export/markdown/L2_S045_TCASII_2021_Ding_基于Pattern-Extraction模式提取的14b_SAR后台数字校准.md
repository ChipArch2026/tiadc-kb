---
card_id: "S045"
layer: "L2"
card_type: "paper_card"
title: "TCASII 2021 Ding 基于Pattern-Extraction模式提取的14b SAR后台数字校准"
paper_id: "S045"
arch_family: "single_channel_building_block"
signal_domain: "voltage"
venue_group: "TCAS_TMTT_OJSSCS"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "数字校准与失配修正"
source: "tiadc-kb 0.9.0-preview.1"
---

# TCASII 2021 Ding 基于Pattern-Extraction模式提取的14b SAR后台数字校准

← TH05 时间域路线图 · 论文分类看板

- **英文原题**：*A Pattern Extraction Based Background Calibration Technique for SAR ADCs*
- **作者与团队**：Xiang Ding; Liang Zhang; Wenfeng Liu; Dongbai Yi; Yingjiang Ma; Klaus Hofmann（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE TCAS-II 2021` · 题录号 `S045` · 全文检索 `doc_id`: `A_Pattern_Extraction_Based_Background_Calibration_Technique_for_SAR_ADCs`

## 核心指标与测试条件

基于14位、1.86 radix的SAR ADC行为级模型与UMC 65nm LL工艺综合验证，PEX模式下功耗0.116 mW（10 MHz/1.2 V），训练模式下功耗降至0.047 mW，校准引擎面积0.02 mm²，收敛速度相比传统方案显著提升。

## 电路结构与关键方法

提出一种基于模式提取（PEX）的SAR ADC数字后台校准技术，通过提取常规校准中的有效模式并训练LMS环路，解耦输入信号对收敛速度的限制，并采用64×28位RAM和PEX控制器实现轻量化硬件开销。

## 实现边界与校准口径

基于UMC 65nm LL工艺综合的数字校准引擎与行为级模型（面积0.02 mm²，校准模式功耗0.116 mW @ 10 MHz/1.2 V，训练模式功耗0.047 mW）

## 已核证据范围

基于14位SAR ADC MATLAB行为模型仿真以及UMC 65nm LL工艺综合验证

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Block diagram of the RDC based calibration.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 8. Block diagram of the lightweight PEX architecture.*
