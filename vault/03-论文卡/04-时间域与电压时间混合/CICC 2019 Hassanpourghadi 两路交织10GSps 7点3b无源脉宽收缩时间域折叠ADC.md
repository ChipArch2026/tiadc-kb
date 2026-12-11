---
type: paper
paper_id: S021
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "CICC"
venue: "IEEE CICC 2019"
year: 2019
author: "Mohsen Hassanpourghadi; Mike Shuo-Wei Chen"
doi: ""
arch_family: "time_domain_adc"
signal_domain: "time"
primary_category: "时间域VTC/TDC与时量化"
circuit_modules: ["时间域VTC/TDC与时量化", "交织时钟与时偏调节", "采样与自举开关"]
mismatch_focus: ["timing_skew"]
calib_mode: "hybrid_fg_bg"
research_group: "其他高校与工业界"
architecture: "A 2-way time-interleaved time-based folding ADC using a passive pulse-shrinking (PPS) technique with an R-C network, coarse VDL TDC for MSBs, and a time folding/subtraction circuit for extended dynamic range."
channels: 2
fs_gss: 10
process: "65nm CMOS"
sndr_db: 32.5
sfdr_db: 40.7
power_mw: 29.7
power_scope: "complete_chip"

tags: [paper, ti-adc, cicc, time-domain-adc, timing-skew]
---
# CICC 2019 Hassanpourghadi 两路交织10GSps 7点3b无源脉宽收缩时间域折叠ADC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 2-way 7.3-bit 10 GS/s Time-based Folding ADC with Passive Pulse-Shrinking Cells*
- **作者与团队**：Mohsen Hassanpourghadi; Mike Shuo-Wei Chen（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE CICC 2019` · 题录号 `S021`

## 核心指标与测试条件

整机实测指标核验锚点：2 通道/支路、总采样率 10 GS/s，在输入频率 5.001 GHz条件下测得 SNDR 为 32.5 dB、SFDR 为 40.7 dB，整机/核心功耗为 29.7 mW（complete_chip），采用 65nm CMOS 工艺。

补充原文字面记录：在 10 GS/s 采样率、5.001 GHz 输入频率下，实测 SNDR 为 32.5 dB，SFDR 为 40.7 dB，功耗为 29.7 mW，工艺为 65nm CMOS。

## 电路结构与关键方法

论文提出了一种基于无源脉冲收缩（PPS）单元的两路时间域折叠 ADC 架构（如图 1 所示）。输入差分信号经 S/H 及 PWM 发生器转换为脉冲宽度差，随后由粗量化 TDC（2位 VDL）决定前两位 MSB，并结合时间折叠与减法电路压缩残差脉冲幅度（如图 4 所示）。精细量化采用由金属走线电阻与 ED 输入电容构成的无源脉冲收缩（PPS）链（如图 2、3 所示），辅以末端调谐电阻（R_T）改善非线性。

## 实现边界与校准口径

采用 65nm CMOS 工艺实现，有源面积为 0.015 mm^2；ADC 核心总功耗为 29.7 mW（其中 ADC 电路消耗 26.9 mW，其余由时钟、抽取器与解码器消耗），电源电压为 1.0 V。采用片外基于正弦波 LUT 的线性度校准以及片内通道间时间偏斜（time-skew）校准。

## 已核证据范围

经测试验证（如图 8 所示），在 10 GS/s 采样率、5.001 GHz 近奈奎斯特输入下，经校准后 TI-ADC 的 SNDR 从 24.4 dB 提升至 32.5 dB（单通道可达 34.0 dB），Walden FOM 为 86 fJ/c-step。静态线性度及不同 R_T 下的 TDC 传输特性见图 7。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Simplified proposed time-based folding ADC architecture with passive pulse shrinking TDC*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. Proposed passive pulse shrinking TDC concept and design*

