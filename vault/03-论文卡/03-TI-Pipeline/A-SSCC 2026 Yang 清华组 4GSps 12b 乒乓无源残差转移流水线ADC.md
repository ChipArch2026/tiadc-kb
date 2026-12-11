---
type: paper
paper_id: S025
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2026"
year: 2026
author: "Shuoxiong Yang; Fule Li; Lirun Zhang; Zhihua Wang"
doi: ""
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "输入缓冲与宽带接口", "交织时钟与时偏调节", "比较器与异步SAR", "CDAC与参考网络", "流水线、残差与噪声整形", "数字校准与失配修正"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "calibration_free_or_uncalibrated"
research_group: "清华_孙楠_揭路"
architecture: "A 12-bit 4-GS/s pipelined ADC employing a ping-pong passive residue transfer (PRT) scheme, a high-speed flash ADC in stage 1, floating top-plate sampling to block CM propagation, a three-stage inverter-based amplifier with preamplification technique, and a ping-pong backend architecture."
channels: 2
fs_gss: 4
resolution_bits: 12
process: "28-nm CMOS"
sndr_db: 56
sfdr_db: 67
power_mw: 200
power_scope: "total_chip"

tags: [paper, ti-adc, a-sscc, ti-pipeline, tsinghua-sun-nan]
---
# A-SSCC 2026 Yang 清华组 4GSps 12b 乒乓无源残差转移流水线ADC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 12-bit 4-GS/s Pipelined ADC with Ping-Pong Passive Residue Transfer and Inverter-Based Amplifier*
- **作者与团队**：Shuoxiong Yang; Fule Li; Lirun Zhang; Zhihua Wang（归属分组：`清华_孙楠_揭路`）
- **出处与编号**：`IEEE A-SSCC 2026` · 题录号 `S025`

## 核心指标与测试条件

整机实测指标核验锚点：2 通道/支路、12-bit、总采样率 4 GS/s，在输入频率 1.815 GHz条件下测得 SNDR 为 56 dB、SFDR 为 67 dB，整机/核心功耗为 200 mW（total_chip），采用 28-nm CMOS 工艺。

补充原文字面记录：Fabricated in 28-nm CMOS, the prototype ADC occupies a 0.3-mm2 core area and consumes 200 mW at 4 GS/s from a 1-V supply. At a 385.57-MHz input, the measured SNDR and SFDR are 58.5 dB and 71.8 dB, respectively; at a 1.815-GHz input, the SNDR and SFDR are 56 dB and 67 dB.

## 电路结构与关键方法

论文提出了一种 12-bit 4-GS/s 流水线 ADC，采用乒乓式无源残差传输（PRT）方案和基于反相器的闭环残差放大器（RA）。如图 1 和图 2 所示，第一级利用高速 Flash ADC 和 CDAC 直接在传输电容上生成残差，消除了专用残差传输阶段；采用浮动顶板采样方案（见图 3）阻断级间共模传播；引入预放大技术（见图 4）将放大阶段拆分为预放大和精细放大，减少了关键路径时间预算。后端采用双通道乒乓结构降低设计复杂度。整机无需非线性校准。

## 实现边界与校准口径

原型芯片采用 28-nm CMOS 工艺制造，核心面积为 0.3 mm²，在 1-V 电源电压下、4 GS/s 采样率时总功耗为 200 mW。功耗口径包含整机电路与输入缓冲。

## 已核证据范围

在 28-nm CMOS 工艺下进行了实测验证。在 4 GS/s 采样率、385.57 MHz 输入下实测 SNDR 为 58.5 dB、SFDR 为 71.8 dB；在 1.815 GHz 输入下实测 SNDR 为 56 dB、SFDR 为 67 dB（如图 5 所示）。静态性能测得 DNL 为 -0.71/+0.89 LSB，INL 为 -1.77/+1.52 LSB。 Walden FoM 为 97 fJ/conv.-step，Schreier FoM 为 156 dB。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Comparison of the proposed and conventional passive residue transfer schemes.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 3. Circuit implementation and transient simulation of the proposed inverter-based amplifier with floating top-plate sampling.*

