---
type: paper
paper_id: S034
status: 核心图文已核
created: 2026-12-10
updated: 2026-12-10
venue_group: "ISSCC"
venue: "ISSCC 2024"
year: 2024
author: "Xin Zhao; Dengquan Li; Feida Wang; Depan Li; Yi Shen; Hongzhi Liang; Zhangming Zhu"
doi: ""
arch_family: "ti_pipeline"
signal_domain: "voltage_time"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["采样与自举开关", "CDAC与参考网络", "流水线、残差与噪声整形", "时间域VTC/TDC与时量化", "数字校准与失配修正"]
mismatch_focus: ["timing_skew", "gain_mismatch"]
calib_mode: "foreground"
research_group: "西电_朱樟明_刘术彬_沈易"
architecture: "本文提出了一种3级时间域(TD)流水线ADC，采用分时电容(Split-CDAC)乒乓残差传输(SCPP)和PVT鲁棒的自跟踪时间放大器(TA)。第1级采样和量化后，部分CDAC电容分到第2级，实现无衰减的残差传输，消除了传统流水线第1级的放大相位并提速20%以上。第2级和第3级采用时间放大器与TDC进行量化，后端采用2通道TI-TDC，实现了13bit分辨率、2GS/s采样率的高性能。"
channels: 2
fs_gss: 2
resolution_bits: 13
process: "28nm CMOS"
sndr_db: 62.8
sfdr_db: 70.7
power_mw: 32.2
power_scope: "total_chip"
fulltext_doc_id: "A_13b_2GS-s_Time-Domain_Pipelined_ADC_with_Split-CDAC_Ping-Pong_Residue_"
tags: [paper, time-domain-hybrid, isscc, ti-pipeline]
---
# ISSCC 2024 Zhao 朱樟明组 2GSps 13b 乒乓分裂CDAC与自跟踪TA时间域流水线ADC

[[TH05-电压时间混合与时间域交织ADC技术路线图|← TH05 时间域路线图]] · [[模拟IC论文管理.base|论文分类看板]]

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
