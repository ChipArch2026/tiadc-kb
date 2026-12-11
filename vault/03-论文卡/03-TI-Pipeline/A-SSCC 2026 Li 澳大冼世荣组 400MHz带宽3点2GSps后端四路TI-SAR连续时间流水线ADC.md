---
type: paper
paper_id: S028
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2026"
year: 2026
author: "Ke Li; Jingxiang Wang; Jixuan Li; Haoyu Gong; Biao Wang; Liang Qi; Mingqiang Guo; Rui P. Martins; Sai-Weng Sin"
doi: ""
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["TI-ADC整机与交织组织", "流水线、残差与噪声整形", "CDAC与参考网络", "数字校准与失配修正"]
mismatch_focus: ["dac_or_interstage_nonlinearity", "timing_skew"]
calib_mode: "foreground"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
architecture: "采用连续时间流水线(CTP)架构，第1级包含具有2阶无源-有源混合DAC镜像滤波器的残差放大器，第2级为9位4通道时间交织SAR ADC。"
channels: 4
fs_gss: 3.2
resolution_bits: 12
process: "28nm CMOS"
sndr_db: 69
sfdr_db: 80.6
power_mw: 78.9
power_scope: "包括ADC核心、片上参考缓冲器以及数字噪声抵消滤波(DNCF)和DAC失配前台校准的估计功耗"

tags: [paper, ti-adc, a-sscc, ti-pipeline, timing-skew, macau-zhang-minglei]
---
# A-SSCC 2026 Li 澳大冼世荣组 400MHz带宽3点2GSps后端四路TI-SAR连续时间流水线ADC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 78.9mW 400MHz-BW Continuous-Time Pipelined ADC with Hybrid Passive-Active DAC-Image Filtering and RDAC-Current-Reuse Reference Buffer*
- **作者与团队**：Ke Li; Jingxiang Wang; Jixuan Li; Haoyu Gong; Biao Wang; Liang Qi; Mingqiang Guo; Rui P. Martins; Sai-Weng Sin（归属分组：`澳大_张明磊_陈知行_诸嫣_冼世荣`）
- **出处与编号**：`IEEE A-SSCC 2026` · 题录号 `S028`

## 核心指标与测试条件

整机实测指标核验锚点：4 通道/支路、12-bit、总采样率 3.2 GS/s，在输入频率 0.116 GHz条件下测得 SNDR 为 69 dB、SFDR 为 80.6 dB，整机/核心功耗为 78.9 mW（包括ADC核心、片上参考缓冲器以及数字噪声抵消滤波(DNCF)和DAC失配前台校准的估计功耗），采用 28nm CMOS 工艺。

补充原文字面记录：在 28nm CMOS 工艺下，该 3.2 GS/s、400MHz-BW 连续时间流水线 ADC 计时钟 3.2GHz，输入 116MHz、-0.8dBFS 信号时，实测峰值 SNDR 为 69 dB，SFDR 为 80.6 dB，动态范围 DR 为 73.5 dB，小信号 NSD 为 159.5 dBFS/Hz，总功耗为 78.9 mW，有源面积为 0.1 mm²。

## 电路结构与关键方法

论文提出3项关键技术优化DAC处理路径：1) 引入2阶混合无源-有源DAC镜像滤波器，仅用1个OTA实现Q=0.7的Butterworth响应，在残差放大器前衰减DAC镜像电流并降低带宽/压摆率需求（见 Fig. 1 及 Fig. 2）；2) 提出RDAC与其串联输出电阻ROUT的阻抗感知分区策略（RDAC > ROUT），降低对参考端阻抗Rsupply的敏感度并改善单位电阻匹配（见 Fig. 3）；3) 提出片上参考缓冲器复用RDAC电流以增强gm和宽带本地反馈环路增益，降低输出阻抗（见 Fig. 3）。数字输出结合片外DAC失配前台校准与1级数字噪声抵消滤波器(DNCF)。

## 实现边界与校准口径

芯片采用 28nm CMOS 工艺实现，有源面积为 0.1 mm²（见 Fig. 7）。ADC核心由 1V 供电，参考缓冲器由 1.2V 供电。总功耗为 78.9mW，包含了片上参考缓冲器以及DNCF和DAC失配前台校准的估计功耗。

## 已核证据范围

基于3颗芯片实测结果：在3.2GHz时钟和400MHz带宽下，输入116MHz、-0.8dBFS信号时，峰值SNDR为 69dB，峰值SFDR为 80.6dB（见 Fig. 4）。动态范围(DR)为 73.5dB，小信号NSD为 159.5 dBFS/Hz。SNDR在输入频率高达 355MHz 时仍保持 ≥67 dB（见 Fig. 5）。3颗芯片样品的 SNDR/SFDR 变化范围在 0.5/1.8dB 以内。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1: Previous works with DAC images filtering techniques, and the proposed hybrid passive-active filtering scheme.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 4: Measured output spectra of single-tone & two-tone test.*

