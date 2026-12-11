---
type: paper
paper_id: S018
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "CICC"
venue: "IEEE CICC 2026"
year: 2026
author: "Jiang Xu; Xuqiang Zheng; Zedong Wang; Hua Xu; Sai Li; Fangxu Lv; Mingche Lai; Xinyu Liu"
doi: ""
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["采样与自举开关", "交织时钟与时偏调节", "比较器与异步SAR", "CDAC与参考网络", "流水线、残差与噪声整形", "数字校准与失配修正"]
mismatch_focus: ["gain_mismatch", "offset_mismatch"]
calib_mode: "foreground"
research_group: "其他高校与工业界"
architecture: "A 12-bit 400-MS/s pipeline-SAR ADC featuring an optimized detect-and-skip (DAS) technique with compact LSC-based gain compensation and a co-integrated weighted-averaging correlated level shifting (WACLS) and DAS structure reusing capacitors, employing a current-biased ring amplifier without inter-stage gain calibration."
channels: 1
fs_gss: 0.4
resolution_bits: 12
process: "28-nm CMOS"
sndr_db: 63.16
sfdr_db: 80.1
power_mw: 2.58
power_scope: "total_chip"

tags: [paper, ti-adc, cicc, ti-pipeline-sar]
---
# CICC 2026 Xu 400MSps 12b 免增益校准Detect-and-Skip流水线SAR

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 175-dB FoMS 12-bit 400-MS/s Pipeline-SAR ADC With an Optimized Detect-and-Skip Technique and a High-Efficiency Gain-Calibration-Free Amplification Scheme*
- **作者与团队**：Jiang Xu; Xuqiang Zheng; Zedong Wang; Hua Xu; Sai Li; Fangxu Lv; Mingche Lai; Xinyu Liu（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE CICC 2026` · 题录号 `S018`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、12-bit、总采样率 0.4 GS/s，在近奈奎斯特频率输入条件下测得 SNDR 为 63.16 dB、SFDR 为 80.1 dB，整机/核心功耗为 2.58 mW（total_chip），采用 28-nm CMOS 工艺。

补充原文字面记录：实测在 400 MS/s 采样率、接近奈奎斯特频率输入下，SNDR 为 63.16 dB，SFDR 为 80.1 dB，总功耗为 2.58 mW（1-V 电源）， Schreier FoM 为 175.0 dB（Walden FoM 为 5.49 fJ/conv-step），工艺为 28-nm CMOS。

## 电路结构与关键方法

论文提出了一种基于环形放大器的 12-bit 400-MS/s Pipeline-SAR ADC。如图 2 所示，采用基于 2-bit 微型电容阵列（LSC）的 DAC 增益补偿技术，通过粗量化码动态切换底层电压，仅需 4 个单位电容即可补偿增益失配。如图 3 所示，通过将第二级电容阵列拆分为独立的粗/细子 DAC 并共用粗 DAC 实现加权平均相关电平移位（WACLS）与检测跳过（DAS）的协同设计，兼顾了放大器等效增益提升、第二级速度加快与开关功耗降低。如图 4 所示，采用电流偏置环形放大器及优化的 SAR 逻辑，实现了无增益校准的高效架构。

## 实现边界与校准口径

Fabricated in 28-nm CMOS, the ADC occupies 0.01 mm² core area and consumes 2.58 mW from a 1-V supply (including 0.14 mW reference buffer power). Characterization includes an initial foreground capacitor calibration, operating with an 800-mVpp differential full-scale input and 500-mV common-mode voltage.

## 已核证据范围

基于 28-nm CMOS 原型芯片的实测结果。在 400 MS/s 下测得低频 SNDR 为 64.85 dB、SFDR 为 84.21 dB，奈奎斯特频率下 SNDR 为 63.16 dB、SFDR 为 80.1 dB，DNL/INL 分别在 +0.54/-0.71 LSB 和 +0.74/-0.80 LSB 以内（如图 6 和图 7 所示）。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. (a) Proposed LSC-based gain compensation structure and its level-shifting decision logic. (b) Input voltage and residue voltage vers*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 4. Schematic of the ring amplifier and SAR logic. (a) Current-biased ring amplifier. (b) Biasing circuit. (c) SAR logic.*

