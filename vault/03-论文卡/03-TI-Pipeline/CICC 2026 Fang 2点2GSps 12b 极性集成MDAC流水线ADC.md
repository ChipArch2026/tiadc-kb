---
type: paper
paper_id: S014
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "CICC"
venue: "IEEE CICC 2026"
year: 2026
author: "Hao Fang; Zhiyang Li; Xuehao Guo; Fuli Tian; Zhizhi Cai; Zhiyu Chen; Tingting Han; Chunyi Song; Zhiwei Xu"
doi: ""
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["流水线、残差与噪声整形", "CDAC与参考网络", "比较器与异步SAR", "数字校准与失配修正"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "hybrid_fg_bg"
research_group: "其他高校与工业界"
architecture: "采用12位3.5b+4b级联流水线结构（共三级3.5b及末级4b），引入极性基集成MDAC（将比较器与CDAC合并并采用局部电荷中和电容降低参考驱动要求）与跨导比（gm-ratio）基残差放大器（结合自适应开关负载放大ASLA与自匹配非线性补偿SMNC），实现单通道高速高精度。"
channels: 1
fs_gss: 2.2
resolution_bits: 12
process: "28nm CMOS"
sndr_db: 60.8
sfdr_db: 76.1
power_mw: 25
power_scope: "core"

tags: [paper, ti-adc, cicc, ti-pipeline]
---
# CICC 2026 Fang 2点2GSps 12b 极性集成MDAC流水线ADC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 25mW 2.2GS/s 12b Pipelined ADC with Polarity-Based Integrated MDAC and Gm-Ratio-Based Residue Amplifier*
- **作者与团队**：Hao Fang; Zhiyang Li; Xuehao Guo; Fuli Tian; Zhizhi Cai; Zhiyu Chen; Tingting Han; Chunyi Song; Zhiwei Xu（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE CICC 2026` · 题录号 `S014`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、12-bit、总采样率 2.2 GS/s，在近奈奎斯特频率输入条件下测得 SNDR 为 60.8 dB、SFDR 为 76.1 dB，整机/核心功耗为 25 mW（core），采用 28nm CMOS 工艺。

补充原文字面记录：在 2.2 GS/s 采样率、奈奎斯特输入频率下，该 12 位流水线 ADC 实测 SNDR 为 60.8 dB，SFDR 为 76.1 dB，功耗仅为 25 mW，工艺为 28nm CMOS。

## 电路结构与关键方法

该论文提出了一种基于28nm CMOS工艺的12位 2.2 GS/s 流水线 ADC（如图 1 所示）。核心架构采用极性基集成MDAC（如Fig. 2、Fig. 4所示），将闪烁量化器与电容式数模转换器（CDAC）合并，减少了一半的比较器数量，并通过局部 neutralization 电容和断开主参考去耦电容（如Fig. 3所示）来抑制参考电压扰动。残差放大器（RA）采用基于 gm-ratio 的两级反相器结构（如Fig. 6、Fig. 7所示），结合自适应开关负载放大（ASLA，如Fig. 9、Fig. 10所示）与自匹配非线性补偿（SMNC，如Fig. 8所示），在降低带宽需求的同时保证了PVT鲁棒性。

## 实现边界与校准口径

工艺为 28nm CMOS，芯片核心面积为 0.0256 mm²，在 1.0 V 电源供电下整机功耗为 25 mW（其中 MDAC 消耗 10.2 mW，RA 消耗 9.4 mW，时钟生成 2.8 mW，参考缓冲器 1.8 mW，数字对齐 0.8 mW）。电容权重采用片外前台校准，比较器与残差放大器失调采用片上前台校准（校准系数保持冷冻），级间增益采用基于抖动注入的片外后台校准。

## 已核证据范围

在室温及 1.0 V 电源下对原型芯片进行了全面测试（如图 12–15 所示），低频输入时实测 SNDR 为 63.3 dB、SFDR 为 80.3 dB，奈奎斯特输入时实测 SNDR 为 60.8 dB、SFDR 为 76.1 dB，DNL 最大值为 -0.44/+0.30 LSB，INL 最大值为 -1.18/+0.89 LSB；在 ±5% 电源波动下 SNDR 变化在 1.5 dB 以内，在 -40 °C 至 125 °C 温度范围内 SNDR 变化在 2.3 dB 以内。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. (a) Conventional pipelined ADC architecture. (b) Proposed pipelined ADC architecture with corresponding timing diagram.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 4. Proposed polarity-based comparator.*

