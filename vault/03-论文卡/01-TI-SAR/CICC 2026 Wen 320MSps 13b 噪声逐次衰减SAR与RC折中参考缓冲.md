---
type: paper
paper_id: S019
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "CICC"
venue: "IEEE CICC 2026"
year: 2026
author: "Jiangfan Wen; Qide Cheng; Shenglong Zhuo; Miao Meng; Hui Zhang; Bingbing Yao; Lei Qiu"
doi: ""
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
circuit_modules: ["采样与自举开关", "交织时钟与时偏调节", "比较器与异步SAR", "CDAC与参考网络"]
mismatch_focus: ["offset_mismatch", "dac_or_interstage_nonlinearity"]
calib_mode: "hybrid_fg_bg"
research_group: "其他高校与工业界"
architecture: "This paper presents a 13-bit 320-MS/s noise-successive-attenuated (NSA) SAR ADC featuring an NSA preamplifier with an adaptive current-biasing loop, a dynamic-power-and-slew-free switching technique, and an R-C-traded-off (RCTO) reference buffer."
channels: 1
fs_gss: 0.32
resolution_bits: 13
process: "28-nm CMOS"
sndr_db: 68.4
sfdr_db: 90.1
power_mw: 2.8
power_scope: "including_reference_buffer"

tags: [paper, ti-adc, cicc, ti-sar]
---
# CICC 2026 Wen 320MSps 13b 噪声逐次衰减SAR与RC折中参考缓冲

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 13-b 320-MS/s Noise-Successive-Attenuated SAR ADC with R-C-Traded-Off Reference Buffer*
- **作者与团队**：Jiangfan Wen; Qide Cheng; Shenglong Zhuo; Miao Meng; Hui Zhang; Bingbing Yao; Lei Qiu（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE CICC 2026` · 题录号 `S019`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、13-bit、总采样率 0.32 GS/s，在输入频率 0.1599 GHz条件下测得 SNDR 为 68.4 dB、SFDR 为 90.1 dB，整机/核心功耗为 2.8 mW（including_reference_buffer），采用 28-nm CMOS 工艺。

补充原文字面记录：在 320 MS/s 采样率、Nyquist 输入频率（159.9 MHz）及 1.8 Vpp 全幅差分输入下，实测 SNDR 为 68.4 dB，SFDR 为 90.1 dB，总功耗为 2.8 mW（含片上参考缓冲器，核心功耗 2.25 mW），工艺为 28-nm CMOS。

## 电路结构与关键方法

1. 提出了噪声逐次衰减（NSA）SAR 架构，在比较器前级引入 3 位噪声逐次衰减电容阵列（NSACA），在最后 3 个 LSB 阶段依次配置为 12 fF、48 fF 和 128 fF，以平差和衰减噪声并节省前级功耗（如图 1、图 2 所示）。\n2. 提出了无电流源的反相器型前置放大器及自 adaptive 电流偏置环路，实现 9.5 GHz 的高带宽；并采用动态功率与压摆消除开关技术，避免电容充放电引起的动态功耗与输出压摆（如图 2、图 4 所示）。\n3. 提出了 R-C 折中（RCTO）参考缓冲器，在传统 FVF 结构中引入串联共源共栅管 M_CN 和 M_CP，形成简单 R-C 折中，在降低输出阻抗的同时通过增大 C_REF 抑制码元相关纹波和信号相关参考误差（SDRE），实现极佳的功耗与面积平衡（如图 5 所示）。

## 实现边界与校准口径

采用 28-nm CMOS 工艺制造，有效面积为 0.024 mm^2；包含片上参考源与参考缓冲电容在内的总功耗为 2.8 mW（其中核心功耗为 2.25 mW），电源电压为 0.95V。DAC 电容大小为 500 fF/side。参考缓冲器及 50 pF C_REF 占用约 0.0225 mm^2（占 ADC 核心面积的 22.9%）。

## 已核证据范围

基于 28-nm CMOS 原型芯片实测结果：CDAC 权值在测量前通过片外前台校准一次；两比较器间的失调失配在片上通过后台自适应校准；实测峰值 DNL 为 +0.23/-0.21 LSB，INL 为 +0.49/-0.49 LSB（如图 8 所示）。在 320 MS/s、Nyquist 输入下实测 SNDR 为 68.4 dB、SFDR 为 90.1 dB（如图 9、图 10 所示）。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. (a) Concept and architecture of the proposed NSA SAR ADC (single-ended). (b) Timing diagram.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. (a) Proposed NSA preamplifier and current-biasing loop. (b) Replica circuit for V<sub>CM</sub>\_<sub>REF</sub> generation. (c) Propo*

