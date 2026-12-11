---
type: paper
status: 核心图文已核
created: 2026-12-01
updated: 2026-12-01
venue: IEEE TCAS I
year: 2025
author: Shuai Liu; Yechen Tian; Congyang Sun; Guoyu Li; Hao Xu; Na Yan
doi: 10.1109/TCSI.2025.3559354
architecture: 8路 TI-SAR ADC 系统设计
channels: 8
fs_gss: 3.5
resolution_bits: 11
process: 28 nm CMOS
power_mw: 66
power_scope: 含14.8mW时钟缓冲；一次性前台时偏和失调校正

tags: [paper, ti-adc, ti-sar, front-end, reference, clock]
venue_group: "TCAS_TMTT_OJSSCS"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "输入缓冲与宽带接口"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["输入缓冲与宽带接口"]
mismatch_focus: ["timing_skew"]
paper_id: S003
---
# TCASI 2025 Liu 3点5GSps ADC原型系统设计

[[08-TI-ADC校准入门与新增文献|← 校准阅读入口]] · [[TI-ADC 时偏校准方法对照 2026-12-01|方法对照]] · [IEEE 题录](https://ieeexplore.ieee.org/document/10969137)

**为什么与 Ye 一起读**：[[TCASII 2026 Ye 矩阵分解与FPGA时偏校准]] 的 Fig. 7 和参考文献 [14] 将本论文的 ADC 原型用于其 FPGA 校准验证。本论文适合查前端、参考纹波、多相时钟与单通道误差的原始设计背景。

**摘要边界**：28 nm、8 路、3.5 GS/s、11 bit。摘要报告采用一次性前台时偏和失调补偿后，低频及 Nyquist SNDR 分别为 55.6 dB、54.3 dB；66.0 mW 包含 14.8 mW 时钟缓冲（PDF p.1）。这不是 Ye 论文中 FPGA 后台校准引擎已计入同一个芯片功耗的证明。

**已核范围**：核对摘要、论文身份及 Ye 的引用；14页原文的结构图和测量条件尚待进一步视觉复核。
<!-- 2026-12-10-DEEP-UPGRADE -->
## 全文深度拆解（2026-12-10 补充核验）

### 1. 核心痛点与方案定位
本文旨在解决高速高分辨率时间交织（TI）SAR ADC 中由于子通道失配（如非线性结电容导致的谐波失真、多相时钟采样时偏、带宽失配及参考电压纹波）引起的 SNDR 恶化问题。传统设计在追求 1-10 GS/s、10-12 bit 时面临着 SNDR 损失与设计开销难以平衡的挑战。为此，本文通过建立统一的量化设计框架，在系统层面定量分析并优化了各项非理想因素。

### 2. 数学模型与算法收敛机理
本文针对时间交织（TI）系统中的误差进行了系统性量化建模：分析了非线性结电容在全差分无源 T/H 电路中引入的总体谐波失真（参见相关非线性失真估计公式）；推导了多相时钟生成电路中数字到时间转换器（DTC）的抖动与残余时偏（sampling skew）表达式，建立了清晰的功耗-抖动折中关系；量化了参考电压纹波（reference ripple）对交织系统高频噪声底抬升及谐波失真的数学影响。

### 3. 电路结构与硬件开销
采用 8 路时间交织 SAR ADC 架构（如图 1 所示），基于 28 nm CMOS 工艺实现，总采样率为 3.5 GS/s，分辨率为 11-bit。片上模拟/数字硬件结构包含全差分无源采样保持电路（T/H）、数模转换器电容阵列（CDAC）、异步 SAR 逻辑控制模块、多相时钟生成电路以及用于时偏补偿的数字到时间转换器（DTC）。同时片上集成了去耦电容以抑制参考电压纹波，并包含总功耗 66.0 mW（1 V 电源供电），其中含 14.8 mW 的输入时钟缓冲器功耗。

### 4. 工程实现边界与复现启示
严格划清的边界包括：本设计采用一次性前台（foreground）时偏和失调补偿，而非复杂的后台自适应校准引擎；片上集成了无源 T/H、SAR 量化核心、多相时钟与 DTC 及参考去耦电容，而具体的时偏/失调校准参数通过前台一次性补偿确定。测量在 3 个测试样品上进行，涵盖低频及 Nyquist 输入频率。

对 MATLAB/Python 行为级仿真或 T28 电路设计的具体启发包括：必须对非线性结电容引起的 T/H 谐波失真进行精细量化建模；在多相时钟与 DTC 设计中需平衡功耗与抖动/残余时偏折中；必须严格评估参考电压纹波对噪声底和高频谐波恶化的影响，合理分配片上电容。
