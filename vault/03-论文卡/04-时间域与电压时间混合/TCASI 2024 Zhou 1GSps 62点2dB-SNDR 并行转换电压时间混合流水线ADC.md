---
type: paper
paper_id: S040
status: 核心图文已核
created: 2026-12-10
updated: 2026-12-10
venue_group: "TCAS_TMTT_OJSSCS"
venue: "IEEE TCAS-I 2024"
year: 2024
author: "Huilin Zhou; Xinsheng Wang; Congyi Zhang; Chenrui Liang"
doi: ""
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["采样与自举开关", "交织时钟与时偏调节", "比较器与异步SAR", "CDAC与参考网络", "流水线、残差与噪声整形", "时间域VTC/TDC与时量化", "数字校准与失配修正"]
mismatch_focus: ["offset_mismatch", "dac_or_interstage_nonlinearity"]
calib_mode: "foreground"
research_group: "其他高校与工业界"
architecture: "A single-channel hybrid-domain pipelined ADC composed of a 7-bit two-stage pipelined SAR ADC and a 4-bit time-domain (TD) ADC in the 3rd stage, featuring parallel conversion with large and small CDACs and a Gm-R open-loop residue amplifier."
channels: 1
fs_gss: 1
resolution_bits: 11
process: "40-nm CMOS"
sndr_db: 62.2
sfdr_db: 69.2
power_mw: 7.8
power_scope: "total_chip"
fulltext_doc_id: "A_Single-Channel_1-GS-s_62_2-dB_Sndr_Hybrid_Voltage-Time_Pipelined_ADC_w"
tags: [paper, time-domain-hybrid, tcas_tmtt_ojsscs, ti-pipeline-sar]
---
# TCASI 2024 Zhou 1GSps 62点2dB-SNDR 并行转换电压时间混合流水线ADC

[[TH05-电压时间混合与时间域交织ADC技术路线图|← TH05 时间域路线图]] · [[模拟IC论文管理.base|论文分类看板]]

- **英文原题**：*A Single-Channel 1-GS/s 62.2-dB SNDR Hybrid Voltage-Time Pipelined ADC with Parallel Conversion Technique in 40-nm CMOS*
- **作者与团队**：Huilin Zhou; Xinsheng Wang; Congyi Zhang; Chenrui Liang（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE TCAS-I 2024` · 题录号 `S040` · 全文检索 `doc_id`: `A_Single-Channel_1-GS-s_62_2-dB_Sndr_Hybrid_Voltage-Time_Pipelined_ADC_w`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道、11-bit、采样率 1 GS/s，在输入频率 0.4875 GHz条件下测得 SNDR 为 62.2 dB、SFDR 为 69.2 dB，整机功耗为 7.8 mW（total_chip），采用 40-nm CMOS 工艺。

补充原文字面记录：This 40-nm prototype ADC achieves 1 GS/s with a 62.2-dB signal-to-noise and distortion ratio (SNDR) and 69.2-dB spurious-free dynamic range (SFDR) at a Nyquist input, consuming only 7.8 mW under a 1.1-V supply and yielding a Schreier figure of merit (FoM) of 170.2 dB.

## 电路结构与关键方法

提出了一种采用并行转换技术的单通道混合域流水线ADC，包含由7位两级流水线SAR ADC和第3级4位时间域(TD) ADC组成。第1级同时利用大电容CDAC和小电容CDAC以扩展采样率。结合Gm-R残差放大器与TD ADC的敏感性特征提出了温度和电源电压变化的协同补偿技术，并实现了比较器与残差放大器的失配前台校准。

## 实现边界与校准口径

40-nm CMOS单通道混合域流水线SAR ADC原型，电源电压1.1 V。

## 已核证据范围

基于40-nm CMOS工艺的仿真验证，采样率为1 GS/s，Nyquist输入下SNDR为62.2 dB，SFDR为69.2 dB，功耗7.8 mW。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Timing diagram of (a) conventional pipelined SAR ADC and (b) proposed hybrid domain ADC with parallel-conversion technique.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. The architecture of the proposd hybrid ADC.*
