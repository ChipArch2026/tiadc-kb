---
type: paper
status: 核心图文已读
review_stage: selected_original_pdf_pages_visually_verified
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2018
author: "Ewout Martens; Benjamin Hershberg; Jan Craninckx"

pdf_page: "2-9"
architecture: "2-way pipelined SAR: 6b coarse first stage, 8b+2 additional low-noise comparisons in second stage; capacitive reference stabilization"
fs_gss: 0.303
channels: 2
process: "16 nm CMOS FinFET"
sndr_db: 69.3
power_mw: 3.6
power_scope: "303MS/s 0.8V prototype ADC; no on-chip input or reference buffers; reference from external Keithley source. Breakdown Fig15 simulated"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 044 2018 核心图文文献卡", "TI-SAR 044 2018 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "流水线、残差与噪声整形", "CDAC与参考网络", "比较器与异步SAR"]
mismatch_focus: ["none_or_single_channel", "dac_or_interstage_nonlinearity"]
paper_id: TI044
---
# Martens et al.｜A 69-dB SNDR 300-MS/s Two-Time Interleaved Pipelined SAR ADC With Capacitive Reference Stabilization

> [!info] 阅读与核验
> 已直接检查原PDF p.2–5 与 p.7–9 的关键原图及放大 Fig.1/4/11–15/Table I；p.6时序和其余方程尚非逐元素完整深读，因此仅标 **核心图文已读**，不声称完整电路复现。

## 结构与真正的创新点

- **Fig.4，PDF p.4，印刷1164**：前端2-way interleaved、每路**6-bit coarse SAR B1**→ high-accuracy DAC生成关键残差→ dynamic residue amplifier → second-stage SAR先量化8bit B2，再通过额外两次低噪声比较获取B3。作者称考虑级间冗余的**总量化级别为13.5bit**，它不是“11.2-bit ENOB”的同义语，也不应不加说明写成标称13.5bit输出编码宽度。
- **Fig.1，PDF p.2**：传统 CDAC 转换残差时参考库 Cref 的抽电荷和输入码相关；使用辅助电容 **Caux** 补偿转换期间的 code-dependent charge，再用 **Creset** 补偿DAC复位期间参考节点负载。使每个转换从参考端取得的电荷尽量恒定，参考电压的下降变为可容忍的常量而非随输入变化的 nonlinear error。
- **Fig.2–3，PDF p.3**：高精度DAC分成若干 sub-DAC；Caux 与 Creset 的选择随 coarse code B1 非线性变化，图中理论模型与考虑寄生的结果不能直接当成 silicon measurement。单端 high-accuracy CDAC约4pF、每路局部 reference reservoir约50pF。50pF下 reference drop **约8mV/1%来自仿真**，不是无需参考电容。
- **Fig.5，PDF p.5**：coarse B1有6位，LUT根据其逐次有效bit提前开始行译码，将B1送到Caux的7bit setting；文中用了64个8T SRAM cells。此局部LUT不是完整SAR输出校正LMS。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 校准模式不能混为一谈

- **p.7, Section V A/B/D（off-line/foreground）**：高精度DAC MSB电容误差、sub-DAC gain、coarse/accurate DAC gain、residue amplifier offset/gain与比较器相关初始化采用多项离线/前台校准。
- **p.7, Section V-C（background）**：测量 Vref1 与标称 Vref0 的差，再根据 comparator 和 counter **按每一个 B1 码修改 Caux LUT**。作者认为可在收敛后 freeze，因为主要依赖稳定的电容比；收敛 **250k cycles 是仿真**，不是硅片实测收敛保证。
- p.7说 foreground 搜索最长约350k clock cycles；其“量化分辨率”与后台LUT统计不等于纯 TI 时偏校准，本文并不是以 skew 校准为主创新。

## 硅后结果、功耗和测试边界

- **Fig.13，PDF p.8，印刷1168**：在 fin≈3.6MHz 下 fs=204/256/303MS/s，SNDR分别70.2/69.9/69.3dB；相应 Nyquist输入分别65.6/64.7/63.9dB。**不要将69dB题名对应数搬到 Nyquist**。
- **Fig.14，PDF p.9**：fs=303MS/s，低频 fin=3.6MHz 报 ENOB≈11.2bit、HD2≈−83.8dBc、HD3≈−86.0dBc；输出数据**抽取11倍**。较高频输入有非谐波邻近spur限制SFDR约73.6dB，与低频SFDR>83dB为不同测量频点。
- **Fig.11，PDF p.8**：仅选一通道（抽取6倍）fin=30MHz，比较无辅助DAC/仅Caux/Caux+Creset对harmonic distortion的实测；图中 **51MS/s 与204MS/s** 两种时钟条件不能混合成同一次测量。
- **p.7–8 Measurement Results**：核心面积约350μm×325μm（约0.114mm²），参考稳定结构（含50pF Cref）约占核心面积16%。单电源800mV；303MS/s总功耗**3.6mW**，**没有集成输入缓冲或参考缓冲**，参考由外部 Keithley 2400 DC source 提供。200μW无时钟功耗包含leakage/Vcm，不应当作动态ADC的最低功耗。
- **Fig.15，PDF p.9**：饼图注明 **Simulated power breakdown**，不能冒充每个模块的独立实测 mW。reference stabilization约占5%是仿真分配。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 推断与待进一步核验

Caux/Creset不是直接让reference绝对不下降，而是把**信号相关**的扰动转化为大致恒定的下降。对多通道高速SAR参考网络设计有参考意义，但不应把该技术不经时序和寄生分析迁移到你的14-step sub-radix CDAC。仍需独立核对全部公式、LUT模拟电路的电容细节及转换状态机；没有Virtuoso网表/后仿。

[[TI-SAR结构 044 2018 已核对核心图文]] · [[TI044 JSSC 2018 Martens 303MSps 2路 TI-Pipeline-SAR#TI044|TI044]] · 原图来源索引
