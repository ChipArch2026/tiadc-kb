---
type: paper
paper_id: S015
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "CICC"
venue: "IEEE CICC 2026"
year: 2026
author: "Guo Wei; Rui Zhang; Peng Wang; Fule Li; Hanjun Jiang; Zhihua Wang"
doi: ""
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["流水线、残差与噪声整形", "比较器与异步SAR", "CDAC与参考网络", "交织时钟与时偏调节"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "foreground"
research_group: "清华_孙楠_揭路"
architecture: "A 14-bit 1-GS/s single-channel pipelined-SAR ADC featuring a 4-bit/cycle sub-quantizer via intra-stage amplification and a reconfigurable Miller ring amplifier (MRA)."
channels: 1
fs_gss: 1
resolution_bits: 14
process: "28-nm CMOS"
sndr_db: 64.1
sfdr_db: 81.6
power_mw: 18.28
power_scope: "core_only"

tags: [paper, ti-adc, cicc, ti-pipeline-sar, tsinghua-sun-nan]
---
# CICC 2026 Wei 1GSps 14b 四位每周期子量化器流水线SAR

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 14b 1GS/s Single-Channel Pipelined-SAR ADC with a 4-bit/cycle Sub-Quantizer and a Reconfigurable Miller Ring Amplifier*
- **作者与团队**：Guo Wei; Rui Zhang; Peng Wang; Fule Li; Hanjun Jiang; Zhihua Wang（归属分组：`清华_孙楠_揭路`）
- **出处与编号**：`IEEE CICC 2026` · 题录号 `S015`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、14-bit、总采样率 1 GS/s，在输入频率 0.467 GHz条件下测得 SNDR 为 64.1 dB、SFDR 为 81.6 dB，整机/核心功耗为 18.28 mW（core_only），采用 28-nm CMOS 工艺。

补充原文字面记录：在 1 GS/s 采样率、1.4 Vpp,diff 输入摆幅及 1-V 电源下，实测奈奎斯特输入（467 MHz）下的 SNDR 为 64.1 dB，SFDR 为 81.6 dB，功耗为 18.28 mW，工艺为 28-nm CMOS。

## 电路结构与关键方法

论文提出了一种 14 位 1-GS/s 单通道流水线-SAR ADC（如图 3 所示），采用具有级内放大方案的 4 位/周期子量化器，复用了片内级间残差放大器（RA）以节省面积和功耗。同时，提出了一种可配置的密勒环形放大器（MRA，如图 4 所示），可通过配置密勒电容和开环增益灵活支持多工作模式，并结合浮动顶极采样（FTS，如图 6 所示）抑制共模变化。

## 实现边界与校准口径

ADC核心面积为 0.026 mm²，采用 28-nm CMOS 工艺实现；在 1-V 电源电压下，ADC 核心功耗为 18.28 mW。芯片采用一次性前端校准（One-time foreground calibration）补偿 MDAC 失配与级间增益，无需复杂的后台增益校准。

## 已核证据范围

基于 28-nm CMOS 原型芯片的实测结果，在 1 GS/s 采样率下给出了 113 MHz 和 467 MHz 输入频率的输出频谱、不同采样率、输入频率、温度以及多颗芯片间（共 3 颗）的动态性能测试结果（如图 9 和图 10 所示）。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. Proposed 4-bit/cycle sub-quantizer and the timing comparisons.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 3. Schematic and timing of the proposed 14b 1GS/s pipelined-SAR ADC.*

