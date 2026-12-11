---
card_id: "S044"
layer: "L2"
card_type: "paper_card"
title: "JSSC 2025 Lim 150MSps 12b 参考嵌入时间域残差放大电压时间混合流水线ADC"
paper_id: "S044"
arch_family: "ti_pipeline"
signal_domain: "voltage_time"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# JSSC 2025 Lim 150MSps 12b 参考嵌入时间域残差放大电压时间混合流水线ADC

← TH05 时间域路线图 · 论文分类看板

- **英文原题**：*A Hybrid Voltage-Time Domain Pipelined ADC With Reference-Embedded Time-Domain Residues*
- **作者与团队**：Jae-Geun Lim; Jun-Ho Boo; Jae-Hyuk Lee; Hyoung-Jung Kim; Byeongho Yu; Kang-Il Cho; Sungho Lee; Un-Ku Moon; Gil-Cho Ahn（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE JSSC 2025` · 题录号 `S044` · 全文检索 `doc_id`: `A_Hybrid_Voltage-Time_Domain_Pipelined_ADC_With_Reference-Embedded_Time-`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道、12-bit、采样率 0.15 GS/s，在近奈奎斯特频率输入条件下测得 SNDR 为 61.1 dB、SFDR 为 75.5 dB，整机功耗为 2.54 mW（total_chip），采用 40-nm CMOS 工艺。

补充原文字面记录：Operating at a sampling rate of 150 MS/s, the ADC achieves an SNDR of 61.1 dB and an SFDR of 75.5 dB at a Nyquist input, while consuming 2.54 mW, resulting in a Walden figure-of-merit (FoMW) of 18.3 fJ/conv.-step in 40-nm CMOS.

## 电路结构与关键方法

提出了一种混合电压-时间域流水线ADC，粗级采用电压域7位SAR量化器，细级采用6位插值时间数字转换器（TDC）；通过提出混合域双残差方法（dual-residue method）生成参考嵌入式时间域残差，消除了级间增益绝对精度和VTC转换增益匹配校准的需求。

## 实现边界与校准口径

40-nm CMOS process, 0.034 mm² active area

## 已核证据范围

基于40-nm CMOS流片测试验证（150 MS/s采样率、61.1 dB SNDR、75.5 dB SFDR、2.54 mW功耗）

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. Conventional voltage-domain two-stage dual-residue pipelined ADC. (a) Block diagram. (b) Example of $ZX_{V}$ detection independent o*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 3. Concept of the dual-residue-based hybrid voltage-time domain twostage pipelined ADC. (a) Block diagram. (b) Example of $ZX_{T}$ dete*
