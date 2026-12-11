---
author: 'Zhiheng Cao; Shouli Yan; Yunchu Li'
type: paper
status: 核心图文已读
review_stage: original_pdf_selected_architecture_and_measurement_figures_verified_not_full_transistor_read
venue: JSSC
year: 2009

architecture: "2-way TI-SAR with shared T/H; each core has 3 C-nets/comparators and 2-bit-per-step x3; digital-background offset estimate with analog correction"
process: '0.13 µm CMOS'
channels: '2'
fs_gss: 1.25
resolution_bits: 6
power_mw: 32
power_scope: 'ADC <=32mW at 1.25GS/s; includes two ADCs, shared T/H, reference and clock/SAR logic on 1.2V analog/digital rails; excludes separate test PLL ~23mW.'
updated: 2026-11-09
pdf_page: "原PDF物理 p.2 Fig.1–2；p.5 Fig.8；p.9 Fig.15；p.11 Table II；原图已直接查看"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 072 2009 核心图文文献卡", "TI-SAR 072 2009 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["比较器与异步SAR"]
mismatch_focus: ["offset_mismatch"]
paper_id: TI072
---
# A 32 mW 1.25 GS/s 6b 2b/Step SAR ADC in 0.13 µm CMOS

> [!info] 证据范围
> 已直接查看原 PDF p.2 Fig.1–2、p.5 Fig.8、p.9 Fig.15 和 p.11 Table II。关键页视觉核验不等于逐页 transistor-level 精读或已复现网表。

## 结构和工作节拍

两个 SAR ADC 交替输出，前端共用一个 T/H，因此输入采样时刻由一只 1.25 GHz 时钟决定。每个 SAR 量化器每步判 2 bit：三组 C-net/三只比较器产生 2-bit 决策，三步完成 6-bit；每个 core 使用 2.5 GHz 内部逻辑时钟。包含采样/auto-zero 在内共 4 个周期完成一次 6-bit 转换。作者给出的总量化器数是 6 个比较器，而同位数 flash 约需 63 个（Fig.1–2，PDF p.2）。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 比较器 offset 后台校准

Fig.8 画出 C-net、前置放大器、比较器、SAR logic、FIR、开关电容积分器和控制逻辑。工作时利用 SAR 的 auto-zero 相位采集比较器的 offset 信息；数字结果经过 FIR，驱动被动 switched-capacitor integrator，再控制辅助放大器产生反向补偿。该环在转换持续运行时借 auto-zero 窗口更新，所以属于片上数字估计、模拟校正的 background loop；它不是离线输出码重映射（PDF p.5）。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.7 是内部波形仿真，不能当作硅上测量；Fig.8 解释的是 offset loop 的模拟/数字连接。论文还说明三只 C-net 与比较器形成 2-bit 量化器，参考由电容插值生成，不需静态电阻梯（PDF p.2、p.5）。

## 实测指标与系统功耗

Fig.15 使用 14,800-point Hanning FFT（PDF p.9）：60 MHz、−1 dBFS 得 SNDR/SFDR 35.4/47 dB；453 MHz、−2 dBFS 得 31.6/39.7 dB；571 MHz、−3 dBFS 得 28.6/34.5 dB；1.2 GHz、−5 dBFS 得 25.2/30.7 dB。不要把这些不同输入幅度的点当成等幅测试。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Table II 报告 6-bit、1.25 GS/s、1.2 Vpp differential input、1.2 V analog/digital supplies、≤32 mW、2-clock latency（1.6 ns）、input capacitance ≤100 fF/side、active area 0.09 mm²（含 decoupling）。ENOB：5.8 @1 GS/s/20 MHz，5.5 @1.25 GS/s/20 MHz，5.0 @1.25 GS/s/453 MHz（PDF p.11）。两路 ADC、共享 T/H 与 reference buffers 用 AVDD 18.5 mA；clock buffers 和 SAR logic 用 DVDD 8 mA；两者各 1.2 V，合计约 32 mW。用于测试的 clock multiplier PLL 约 23 mW，作者将其标成不同研究模块，未计入 32 mW（PDF p.2、p.11）。

## 复现检查点

1. 搭建 shared T/H 与两个 SAR core 的交替调度；核对 1.25 GHz 采样、2.5 GHz SAR 时钟和 4-cycle conversion latency。
2. 以三个 C-net/比较器建 2-bit 阈值，先跑 3 步 6-bit 转换，再核对内部 auto-zero 时间窗。
3. 分开实现 FIR 数字估计、开关电容积分器和辅助放大器模拟 offset 注入；比较器输出统计要在 offset error 改善时接近作者所述的平衡状态。
4. 使用 14,800-point Hanning FFT，逐一匹配输入频率、幅度和供电；核心 32 mW 与外部测试 PLL 23 mW 分栏记录。

Fig.8 的晶体管级完整偏置、辅助放大器补偿范围和完整 FIR 系数不在当前摘录中，复现时必须继续查原文细节，不能从方框图推断晶体管连接。

[[TI-SAR结构 072 2009 已核对核心图文]] · [[TI072 JSSC 2009 Cao 1.25GSps 6b 2路 TI-SAR#TI072|TI072]] · 原图来源索引

