---
author: 'Simon M. Louwsma; A. J. M. van Tuijl; Maarten Vertregt; Bram Nauta'
type: paper
status: 核心图文已读
review_stage: original_pdf_selected_architecture_and_measurement_figures_verified_not_full_transistor_read
venue: JSSC
year: 2008

architecture: '16-way track/hold + per-channel dual 6b SAR pipeline, interstage gain 16× and single-sided overrange'
process: '0.13 µm CMOS'
channels: '16'
fs_gss: 1.35
resolution_bits: 10
power_mw: 175
power_scope: '基础原型总功耗约175mW（分项34mW T/H clocks/timing+40mW T/H buffers+100mW 16 lane SAR）；T/H buffer 1.6V，其他1.2V。改进版约416mW（TableII约0.42W），不能用标题175mW代表改进版。'
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 073 2008 核心图文文献卡", "TI-SAR 073 2008 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI073
---
# A 1.35 GS/s, 10 b, 175 mW Time-Interleaved AD Converter in 0.13 µm CMOS

> [!info] 证据级别与审计
> 实际阅读原始 PDF 关键电路/时序和芯片实测图，包含 Fig./Table/PDF 页证据；下述关键结论由独立 researcher 的原图视觉复核再次确认。**核心图文已读，不等于全文逐晶体管精读、也不等于已复现网表**。旧文件名保留，避免断开原有 Obsidian backlinks。

## 架构与机制

16-way track/hold + per-channel dual 6b SAR pipeline, interstage gain 16× and single-sided overrange。p.2 Fig2–4 16路 T/H/sample switch；p.4 Fig8/9 THA→SAR1 6b→16× amp→SAR2 6b；p.5 Fig12 单边 overrange、TableI理论能耗；p.6 Fig15–16实测；p.7 Fig17 skew；p.8 TableII 两版指标。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 测量条件与指标

原型A 1.35GS/s、ENOB7.7低频/5.8@fin4GHz、有效分辨率带宽1GHz；原型B改进版1.8GS/s、ENOB7.9低频/6.4@4GHz。两套不同供电/功耗，不可混列。

ENOB 7.7b low fin/5.8b @4GHz (base chip); not a uniform SNDR figure。不能将不同输入频率、不同供电或不同原型混合比较。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 功耗边界

基础原型总功耗约175mW（分项34mW T/H clocks/timing+40mW T/H buffers+100mW 16 lane SAR）；T/H buffer 1.6V，其他1.2V。改进版约416mW（TableII约0.42W），不能用标题175mW代表改进版。

## 实测、仿真与未解决事项

作者手动配置偏置/DAC，并非后台自适应时偏校准；0.2ps jitter与0.6ps通道时偏是不同概念；Fig12/TableI属理论设计对照不是实测。

## 逐图索引与复现边界

p.2 Fig2–4 16路 T/H/sample switch；p.4 Fig8/9 THA→SAR1 6b→16× amp→SAR2 6b；p.5 Fig12 单边 overrange、TableI理论能耗；p.6 Fig15–16实测；p.7 Fig17 skew；p.8 TableII 两版指标。

当前只完成关键图与关键测量条件核对；**未执行 Virtuoso 自动网表、器件级 Spectre/PVT 测试，未测任何新硬件数据**。

[[TI-SAR结构 073 2008 已核对核心图文]] · [[TI073 JSSC 2008 Louwsma 1.35GSps 10b 16路 TI-SAR#TI073|总表 TI073]] · 原图来源索引
