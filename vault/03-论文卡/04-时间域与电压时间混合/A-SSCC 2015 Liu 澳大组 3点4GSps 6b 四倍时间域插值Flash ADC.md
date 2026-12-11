---
type: paper
paper_id: S023
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2015"
year: 2015
author: "Jianwei Liu; Chi-Hang Chan; Sai-Weng Sin; Seng-Pan U; Rui Paulo Martins"
doi: ""
arch_family: "single_channel_building_block"
signal_domain: "voltage_time"
primary_category: "比较器与异步SAR"
circuit_modules: ["采样与自举开关", "比较器与异步SAR", "数字校准与失配修正"]
mismatch_focus: ["offset_mismatch", "timing_skew"]
calib_mode: "foreground"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
architecture: "A 6-bit 3.4 GS/s Flash ADC utilizing a 4x time-domain latch interpolation technique in 65nm CMOS. The architecture reduces the number of dynamic comparators from 63 to 16 by inserting interpolating SR-latches with built-in time offsets between adjacent comparator outputs."
channels: 1
fs_gss: 3.4
resolution_bits: 6
process: "65 nm CMOS"
sndr_db: 34.2
power_mw: 12.6
power_scope: "total_chip"

tags: [paper, ti-adc, a-sscc, single-channel-building-block, timing-skew, macau-zhang-minglei]
---
# A-SSCC 2015 Liu 澳大组 3点4GSps 6b 四倍时间域插值Flash ADC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 89fJ-FOM 6-bit 3.4GS/s Flash ADC with 4x Time-Domain Interpolation*
- **作者与团队**：Jianwei Liu; Chi-Hang Chan; Sai-Weng Sin; Seng-Pan U; Rui Paulo Martins（归属分组：`澳大_张明磊_陈知行_诸嫣_冼世荣`）
- **出处与编号**：`IEEE A-SSCC 2015` · 题录号 `S023`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、6-bit、总采样率 3.4 GS/s，在输入频率 1.7 GHz条件下测得 SNDR 为 34.2 dB，整机/核心功耗为 12.6 mW（total_chip），采用 65 nm CMOS 工艺。

补充原文字面记录：在 1.0 V 电源电压、3.4 GS/s 采样率及近奈奎斯特输入频率（1.8 GHz 输入内 SNDR 保持在 32 dB 以上）下，实测奈奎斯特频率下的 SNDR 为 34.2 dB（对应 ENOB 为 5.39），SFDR 受到第三谐波限制，总功耗为 12.6 mW，工艺为 65 nm CMOS， Walden FoM 为 89 fJ/conv-step。

## 电路结构与关键方法

提出了 4x 时间域锁存器内插技术（4x time-domain latch interpolation），如 Fig. 1 与 Fig. 3 所示，通过在第 1 阶段 16 个动态比较器（CMP）输出之间插入带有固定时间偏移（±δt）的第 2 阶段 NAND 型 SR-锁存器，将 6-bit 闪存 ADC 所需的比较器数量从传统 63 个减少至 16 个。第 1 阶段采用带有片上失调校准的 StrongArm 比较器，第 2 阶段内插 SR-锁存器无需额外的时钟控制或校准（见 Section II 与 Section IV）。

## 实现边界与校准口径

采用 65 nm 1P7M 数字 CMOS 工艺制造，总功耗为 12.6 mW（其中模拟部分 9.1 mW，数字部分 3.5 mW），供电电压为 1.0 V，核心有效面积为 0.034 mm²（片上失调校准电路占 0.025 mm²），输入电容为 120 fF（见 Section V 与 Fig. 7）。

## 已核证据范围

经过实测验证（见 Section V 与 Table I）：片上失调校准将 DNL 从 +3.75/-1 LSB 改善至 +0.48/-0.37 LSB，INL 从 +4.21/-6.34 LSB 改善至 +0.64/-0.48 LSB；校准后近奈奎斯特输入下的 SNDR 从 18.6 dB 提升至 34.2 dB。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig.1. Overall ADC architecture.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig.3. Proposed architecture 4x time-domain latch interpolation*

