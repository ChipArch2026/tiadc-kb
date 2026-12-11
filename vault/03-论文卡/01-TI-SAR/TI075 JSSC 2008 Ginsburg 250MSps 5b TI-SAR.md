---
author: 'Brian P. Ginsburg; Anantha P. Chandrakasan'
type: paper
status: 核心图文已读
review_stage: original_pdf_selected_architecture_and_measurement_figures_verified_not_full_transistor_read
venue: JSSC
year: 2008

architecture: '42 physically integrated channels, 36 active +6 redundant; global top-plate sampler + offline redundant-channel selection'
process: '65 nm CMOS'
channels: '36 active / 42 physical'
fs_gss: 0.25
resolution_bits: 5
power_mw: 1.2
power_scope: '约1.2mW：core 0.8V ×1.17mA≈0.936mW，sampling 1.2V ×0.2mA=0.24mW；TableII analog270µW+digital930µW，**不含外部 I/O 与片外测试选择耗能**。'
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 075 2008 核心图文文献卡", "TI-SAR 075 2008 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "采样与自举开关"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "伯克利_斯坦福_UCLA"
circuit_modules: ["采样与自举开关"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI075
---
# Highly Interleaved 5-bit, 250-MSample/s, 1.2-mW ADC With Redundant Channels in 65-nm CMOS

> [!info] 证据级别与审计
> 实际阅读原始 PDF 关键电路/时序和芯片实测图，包含 Fig./Table/PDF 页证据；下述关键结论由独立 researcher 的原图视觉复核再次确认。**核心图文已读，不等于全文逐晶体管精读、也不等于已复现网表**。旧文件名保留，避免断开原有 Obsidian backlinks。

## 架构与机制

42 physically integrated channels, 36 active +6 redundant; global top-plate sampler + offline redundant-channel selection。p.4 Fig5–6 42物理/36活动通道与冗余配置；p.5 Fig7/8 全局顶板采样与重叠采样；p.7 Fig14/15 FFT与性能 TableII；p.8 Fig16/17通道差异；p.9 TableV 24 chips 良率。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 测量条件与指标

p.7 Fig14/TableII：fs250MS/s、fin117MHz、700mVpp differential、SNDR28.4、SFDR47.5、THD−44.6dBc；p.9 TableV 24 chips yield 10/24→21/24 with test-time redundant selection。

28.4 dB @fin117MHz, fs250MS/s (Table II)。不能将不同输入频率、不同供电或不同原型混合比较。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 功耗边界

约1.2mW：core 0.8V ×1.17mA≈0.936mW，sampling 1.2V ×0.2mA=0.24mW；TableII analog270µW+digital930µW，**不含外部 I/O 与片外测试选择耗能**。

## 实测、仿真与未解决事项

42个物理通道、36个同时参与，不是36含6冗余；冗余选择在测试时片外完成，不是片上持续后台calibration；42%→88%仅24片条件下实测良率。

## 逐图索引与复现边界

p.4 Fig5–6 42物理/36活动通道与冗余配置；p.5 Fig7/8 全局顶板采样与重叠采样；p.7 Fig14/15 FFT与性能 TableII；p.8 Fig16/17通道差异；p.9 TableV 24 chips 良率。

当前只完成关键图与关键测量条件核对；**未执行 Virtuoso 自动网表、器件级 Spectre/PVT 测试，未测任何新硬件数据**。

[[TI-SAR结构 075 2008 已核对核心图文]] · [[TI075 JSSC 2008 Ginsburg 250MSps 5b TI-SAR#TI075|总表 TI075]] · 原图来源索引
