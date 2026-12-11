---
card_id: "S036"
layer: "L2"
card_type: "paper_card"
title: "AICSP 2025 Chang 2GSps 10b One-Hot后台校准电压时间混合流水线ADC"
paper_id: "S036"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
venue_group: "Other_Preprint"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# AICSP 2025 Chang 2GSps 10b One-Hot后台校准电压时间混合流水线ADC

← TH05 时间域路线图 · 论文分类看板

- **英文原题**：*A 10-Bit 2-GS/s Voltage–Time-Pipelined Hybrid ADC with One-Hot Background Calibration Scoring > 60-dB SFDR in 28-nm CMOS*
- **作者与团队**：Yuan Chang; Chenghao Zhang; Yihang Yang; Maliang Liu; Yintang Yang; Yong Chen（归属分组：`其他高校与工业界`）
- **出处与编号**：`AICSP 2025` · 题录号 `S036` · 全文检索 `doc_id`: `01A_10-Bit_2-GSs_Voltage_Time-Pipelined_Hybrid_ADC_with_One-Hot_Backgrou`

## 核心指标与测试条件

整机实测指标核验锚点：2 通道、10-bit、采样率 2 GS/s，在输入频率 1 GHz条件下测得 SNDR 为 53.2 dB、SFDR 为 65.49 dB，整机功耗为 18.71 mW（total_chip），采用 28-nm CMOS 工艺。

补充原文字面记录：Post-calibration measurement results demonstrate a signal-to-noise-and-distortion ratio (SNDR) of 53.20 dB and a spurious-free dynamic range (SFDR) of 65.49 dB at a sampling rate of 2 GS/s with the input signal at the Nyquist frequency. The total power consumption is 18.71 mW at a 1 V supply. resulting in a Walden figure-of-merit (FoM) of 25.0 fJ/conversion step.

## 电路结构与关键方法

采用3位电压域MDAC与双通道交织ping-pong基于GRO的TD-ADC构成的两步法电压-时间流水线混合架构，结合闭环两阶基于反相器的残差放大器、恒流VTC以及单热点后台校准技术。

## 实现边界与校准口径

基于28-nm CMOS工艺实现，核心面积为0.0301 mm^2。

## 已核证据范围

后仿真与芯片实测验证（Post-calibration measurement results）

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1 Block diagram of the proposed ADC*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2 Block diagram of representative architectures of TD-ADCs: a The delay-line, b The interpolated, c the free-running RO-based, d the GR*
