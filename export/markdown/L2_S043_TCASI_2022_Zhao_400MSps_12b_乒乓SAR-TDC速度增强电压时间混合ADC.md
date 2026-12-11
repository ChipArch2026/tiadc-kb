---
card_id: "S043"
layer: "L2"
card_type: "paper_card"
title: "TCASI 2022 Zhao 400MSps 12b 乒乓SAR-TDC速度增强电压时间混合ADC"
paper_id: "S043"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
venue_group: "TCAS_TMTT_OJSSCS"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# TCASI 2022 Zhao 400MSps 12b 乒乓SAR-TDC速度增强电压时间混合ADC

← TH05 时间域路线图 · 论文分类看板

- **英文原题**：*A 400-MS/s 12-bit Voltage-Time Hybrid ADC with a Ping-Pong SAR TDC for Speed Enhancement*
- **作者与团队**：Yutong Zhao; Yuguo Xiang; Fan Ye; Junyan Ren（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE TCAS-I 2022` · 题录号 `S043` · 全文检索 `doc_id`: `A_400-MS-s_12-bit_Voltage-Time_Hybrid_ADC_with_a_Ping-Pong_SAR_TDC_for_S`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道、12-bit、采样率 0.4 GS/s，在输入频率 0.19688 GHz条件下测得 SNDR 为 63.3 dB、SFDR 为 79.1 dB，整机功耗为 9.6 mW（excluding the signal buffer, reference buffer, and calibration engine），采用 28 nm CMOS 工艺。

补充原文字面记录：仿真结果表明，该设计在400 MS/s采样率下，奈奎斯特输入时实现63.3 dB的SNDR和79.1 dB的SFDR，在0.9V电源电压下功耗为9.6 mW，工艺为28 nm CMOS。

## 电路结构与关键方法

采用电压-时间混合架构，第一级为6位异步SAR ADC，通过16倍开环动态放大器解耦残差，第二级采用Ping-Pong开关结合共模VTC与7位非二进制SAR TDC（带1位冗余），并结合基于LMS的后台校准技术。

## 实现边界与校准口径

包含异步6位SAR前级、16倍开环动态放大器、Ping-Pong开关、共模VTC以及7位非二进制SAR TDC的单通道电压-时间混合流水线ADC仿真实现

## 已核证据范围

已核验论文原文中的各项性能指标与架构描述。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. (a) Architecture and (b) timing diagram of the proposed 12-bit voltage-time hybrid pipeline ADC.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. Schematic of (a) conventional and (b) proposed VTC.*
