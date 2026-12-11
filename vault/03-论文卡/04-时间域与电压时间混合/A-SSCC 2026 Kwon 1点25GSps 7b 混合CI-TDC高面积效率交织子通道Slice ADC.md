---
type: paper
paper_id: S027
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2026"
year: 2026
author: "Youngwoo Kwon; Soeun Lee; Hyungil Chae"
doi: "10.1109/ASSCC56557.2026.XXXXXXX"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["采样与自举开关", "比较器与异步SAR", "CDAC与参考网络", "时间域VTC/TDC与时量化", "数字校准与失配修正"]
mismatch_focus: ["gain_mismatch", "offset_mismatch"]
calib_mode: "foreground"
research_group: "其他高校与工业界"
architecture: "A hybrid-domain slice ADC employing a 2-bit common-current SAR (CI-SAR) for MSBs in the voltage domain and a 6-bit pipelined SAR time-to-digital converter (TDC) for LSBs in the time domain, utilizing a voltage-to-time converter (VTC) with a 30-fF sampling capacitor and an 80-fF CVTC."
channels: 1
fs_gss: 1.25
resolution_bits: 7
process: "28nm CMOS"
sndr_db: 38.98
sfdr_db: 51.77
power_mw: 1.95
power_scope: "core"

tags: [paper, ti-adc, a-sscc, ti-pipeline-sar]
---
# A-SSCC 2026 Kwon 1点25GSps 7b 混合CI-TDC高面积效率交织子通道Slice ADC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 21.5-fJ/conv-step FoMW 7-bit 1.25-GS/s area-efficient slice ADC with a Hybrid CI-TDC Structure*
- **作者与团队**：Youngwoo Kwon; Soeun Lee; Hyungil Chae（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE A-SSCC 2026` · 题录号 `S027`

## 核心指标与测试条件

在 28-nm CMOS 工艺下，该 7 位片上 slice ADC 在 1.25 GS/s 采样率、输入频率为 200.3 MHz / 611.3 MHz（Nyquist）时，测得的最大 SNDR 分别为 38.95 / 38.98 dB，SFDR 分别为 51.25 / 51.77 dB，动态范围为 43 dB，在 1.1-V 电源下的总功耗为 1.95 mW。

补充原文字面记录：在 28-nm CMOS 工艺下，该 7 位片上 slice ADC 在 1.25 GS/s 采样率、输入频率为 200.3 MHz / 611.3 MHz（Nyquist）时，测得的最大 SNDR 分别为 38.95 / 38.98 dB，SFDR 分别为 51.25 / 51.77 dB，动态范围为 43 dB，在 1.1-V 电源下的总功耗为 1.95 mW。

## 电路结构与关键方法

论文提出了一种用于 TI-ADC 应用的基于 CI–TDC 的混合域 ADC 架构，如 Fig. 1 所示，采用 2 位 MSB CI-SAR ADC 与 6 位 LSB TDC（含 1 位冗余，即 2+6 结构）以平衡速度与时间域开销。如 Fig. 2 所示，CI-SAR 采用共模电平提升（VCM shifting）技术改善线性度并防止电压降至 VTC 阈值以下；如 Fig. 3 所示，VTC 采用 30-fF 采样电容与 80-fF CVTC 稳定电压，配合长沟道器件提供恒定偏置电流 IVTC，而 SAR TDC 采用基于 SDT 单元的差分延迟生成结构（TLSB = 2.5 ps），实现了紧凑的面积和良好的抖动容限。

## 实现边界与校准口径

采用 28-nm CMOS 工艺制造，核心版图面积为 9.1 um × 72.57 um；功耗为 1.95 mW（在 1.1-V 电源电压及 1.25-GS/s 采样率下），其中开关占 1.4%、TDC 占 25.8%、VTC 占 25.6%、CI-DAC 占 3.4%、比较器占 9%、CI-SAR 逻辑占 10.6%、数据对齐占 24.2%；校准方面，CI-SAR ADC 与 TDC 之间的增益失配通过调节 CI 单元的外置偏置电压 VB,EXT 和 VTC 电流 IVTC 在启动时仅进行一次片外/前台校准。

## 已核证据范围

在 1.25 GS/s 采样率、1.1-V 电源电压下，对单通道 slice ADC 进行了实测验证，给出了输出功率谱密度（PSD）、微分非线性（DNL -0.87/+0.7 LSB）、积分非线性（INL -0.55/+0.72 LSB）、SNDR/SFDR 随采样频率与输入频率的变化曲线、动态范围以及详细的功耗分解占比。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Proposed Hybrid ADC’s overall architecture and its timing diagram*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 5. SNDR vs input frequency/sampling frequency, Measured Dynamic Range and Power Breakdown*

