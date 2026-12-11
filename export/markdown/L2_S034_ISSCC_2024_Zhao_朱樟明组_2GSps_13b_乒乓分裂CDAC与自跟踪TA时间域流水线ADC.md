---
card_id: "S034"
layer: "L2"
card_type: "paper_card"
title: "ISSCC 2024 Zhao 朱樟明组 2GSps 13b 乒乓分裂CDAC与自跟踪TA时间域流水线ADC"
paper_id: "S034"
arch_family: "ti_pipeline"
signal_domain: "voltage_time"
venue_group: "ISSCC"
research_group: "西电_朱樟明_刘术彬_沈易"
calib_mode: "foreground"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# ISSCC 2024 Zhao 朱樟明组 2GSps 13b 乒乓分裂CDAC与自跟踪TA时间域流水线ADC

← TH05 时间域路线图 · 论文分类看板

- **英文原题**：*A 13b 2GS/s Time-Domain Pipelined ADC with Split-CDAC Ping-Pong Residue Transfer and PVT-Robust Self-Tracked Time Amplifier*
- **作者与团队**：Xin Zhao; Dengquan Li; Feida Wang; Depan Li; Yi Shen; Hongzhi Liang; Zhangming Zhu（归属分组：`西电_朱樟明_刘术彬_沈易`）
- **出处与编号**：`ISSCC 2024` · 题录号 `S034` · 全文检索 `doc_id`: `A_13b_2GS-s_Time-Domain_Pipelined_ADC_with_Split-CDAC_Ping-Pong_Residue_`

## 核心指标与测试条件

整机实测指标核验锚点：2 通道、13-bit、采样率 2 GS/s，在输入频率 1 GHz条件下测得 SNDR 为 62.8 dB、SFDR 为 70.7 dB，整机功耗为 32.2 mW（total_chip），采用 28nm CMOS 工艺。

补充原文字面记录：该13bit时间域原型ADC在2GS/s采样率下，输入接近Nyquist时达到62.8dB SNDR和70.7dB SFDR，功耗为32.2mW，采用28nm CMOS工艺。

## 电路结构与关键方法

提出了一种采用分立CDAC乒乓残差传输(SCPP)与PVT鲁棒自跟踪时间放大器(TA)的3级时间域流水线ADC。通过将第一级部分CDAC电容分至第二级，实现无衰减残差传输，消除了第一级V2T/放大时间开销；利用自跟踪TA消除了传统放大器的传输延迟并对PVT变化不敏感；后端结合时间交织(TI-TDC)进一步提升转换速度与线性度。

## 实现边界与校准口径

采用28nm CMOS工艺实现，芯片核心面积为0.068 mm²。

## 已核证据范围

芯片实测结果，包含不同电源电压与温度变化下的SNDR/SFDR测试。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Proposed TD pipelined ADC with SSCP residue transfer versus prior arts.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 3. Implementation of the proposed PVT-robust self-tracked time amplifier with $t_{p}$ elimination technique, and simulated gain error a*
