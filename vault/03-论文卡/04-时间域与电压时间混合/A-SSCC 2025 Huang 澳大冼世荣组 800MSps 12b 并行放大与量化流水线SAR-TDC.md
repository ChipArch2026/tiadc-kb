---
type: paper
paper_id: S031
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2025"
year: 2025
author: "Baolong Huang; Hongjiang Chen; Jingxiang Wang; Yutao Peng; Zhifei Lu; Xizhu Peng; He Tang; Liang Qi; Yawei Guo; Sai-Weng Sin; Rui P. Martins; Mingqiang Guo"
doi: "10.1109/ASSCC58763.2025.10000000"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["交织时钟与时偏调节", "比较器与异步SAR", "CDAC与参考网络", "流水线、残差与噪声整形", "时间域VTC/TDC与时量化", "数字校准与失配修正"]
mismatch_focus: ["timing_skew", "offset_mismatch"]
calib_mode: "foreground"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
architecture: "A 12-bit 800MS/s single-channel two-stage pipelined-SAR/TDC ADC featuring parallel amplification and quantization, where the 1st stage uses a 6-bit CDAC1 and an auxiliary 8-bit SAR ADC for coarse quantization, an open-loop floating inverter amplifier (FIA) provides a 10× inter-stage gain, and the 2nd stage employs a 5-bit time-domain (TD) ADC (VTC/TDC) with CDAC2 acting as V2T charging capacitance."
channels: 1
fs_gss: 0.8
resolution_bits: 12
process: "28nm CMOS"
sndr_db: 62.3
sfdr_db: 78
power_mw: 3.4
power_scope: "total_chip"

tags: [paper, ti-adc, a-sscc, ti-pipeline-sar, timing-skew, macau-zhang-minglei]
---
# A-SSCC 2025 Huang 澳大冼世荣组 800MSps 12b 并行放大与量化流水线SAR-TDC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 3.4mW 64.5dB SNDR 800MS/s 12b Pipelined-SAR/TDC ADC with Parallel Amplification and Quantization*
- **作者与团队**：Baolong Huang; Hongjiang Chen; Jingxiang Wang; Yutao Peng; Zhifei Lu; Xizhu Peng; He Tang; Liang Qi; Yawei Guo; Sai-Weng Sin; Rui P. Martins; Mingqiang Guo（归属分组：`澳大_张明磊_陈知行_诸嫣_冼世荣`）
- **出处与编号**：`IEEE A-SSCC 2025` · 题录号 `S031`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、12-bit、总采样率 0.8 GS/s，在输入频率 0.4 GHz条件下测得 SNDR 为 62.3 dB、SFDR 为 78 dB，整机/核心功耗为 3.4 mW（total_chip），采用 28nm CMOS 工艺。

补充原文字面记录：该原型ADC在800 MS/s采样率下，低频输入时测得SNDR/SFDR为64.5/79.9 dB，在Nyquist频率（输入频率约0.4 GHz）下测得SNDR/SFDR为62.3/78.0 dB，总功耗仅为3.4 mW， Schreier FoMo 为 173 dB， Walden FoM 为 4 fJ/conv-step（工艺节点为28nm CMOS）。

## 电路结构与关键方法

提出了一种具有并行放大与量化技术的12-bit 800MS/s单通道两级流水线-SAR/TDC ADC（Fig. 1、Fig. 2）。结构上将VTC置于残差放大器（RA）之后，并解耦了VTC充电电容与第一级主CDAC；第一级MDAC采用6-bit CDAC1，并配合辅助8-bit SAR ADC进行粗量化，使得最后两位LSB的量化与RA残差放大同时进行（并行放大与量化技术）。残差放大器采用简化的开环浮动反相器放大器（FIA，Fig. S1），提供10×的级间增益。第二级采用基于PVT跟踪电流源的5-bit时间域ADC（VTC/TDC），其中CDAC2兼作V2T过程的充电电容。

## 实现边界与校准口径

采用28nm CMOS工艺制造，核心面积为0.016 mm2（Fig. 7），总功耗为3.4 mW（供电电压0.9V/1V）。功耗分布为：SAR ADC占42%、基准源占23%、编码器占15%、FIA占11%、时间域ADC占6%、时钟生成占3%（Fig. S2）。片上边界包含针对8bit SAR ADC的foreground前台比较器失调校准、针对FIA的失调校准以及由2级码分布与输入信号斜率符号生成的采样时钟可调延迟链。

## 已核证据范围

经IEEE A-SSCC 2025原文（Paper 19.3）实测验证：在800 MS/s下，低频与Nyquist频率测得SNDR分别为64.5 dB与62.3 dB，SFDR分别为79.9 dB与78.0 dB（Fig. 4）；在最高900 MS/s采样率下SNDR保持在62 dB以上，且在±5%电源波动及温度变化下表现出良好的鲁棒性（Fig. 5）。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Comparison of pipelined-SAR, TDC-Assisted Pipelined-SAR, and proposed TDC-Assisted Pipelined-SAR with parallel amplification and qua*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 5. Measured SNDR and SFDR with power supply, temperature, input frequency and sampling frequency sweep.*

