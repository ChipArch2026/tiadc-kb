---
type: paper
paper_id: S017
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "CICC"
venue: "IEEE CICC 2026"
year: 2026
author: "Mohammad Mahdi Ghahramani; Srujan Kumar Kaile; Gijin Park; Chiho Song; Yuanming Zhu; Il-Min Yi; Sebastian Hoyos; Samuel Palermo"
doi: ""
arch_family: "time_domain_adc"
signal_domain: "time"
primary_category: "时间域VTC/TDC与时量化"
circuit_modules: ["采样与自举开关", "交织时钟与时偏调节", "比较器与异步SAR", "时间域VTC/TDC与时量化", "数字校准与失配修正"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "foreground"
research_group: "其他高校与工业界"
architecture: "A 7-bit 3.5GS/s single-channel time-domain ADC employing a voltage-to-time converter (VTC), a 1-bit MSB folder, a linearity-enhanced time amplifier (TA), and identical coarse and fine unipolar flash time-to-digital converters (TDCs) with common delay metastability mitigation."
channels: 1
fs_gss: 3.5
resolution_bits: 7
process: "16nm FinFET"
sndr_db: 34.58
sfdr_db: 45.3
power_mw: 2.41
power_scope: "total_chip"

tags: [paper, ti-adc, cicc, time-domain-adc]
---
# CICC 2026 Ghahramani 3点5GSps 7b 折叠与时间放大时间域ADC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A 0.0012mm2 2.4mW 7-bit 3.5GS/s Single-Channel Time-Domain ADC with Folder, Time Amplifier, and Identical Coarse/Fine TDCs in 16nm FinFET*
- **作者与团队**：Mohammad Mahdi Ghahramani; Srujan Kumar Kaile; Gijin Park; Chiho Song; Yuanming Zhu; Il-Min Yi; Sebastian Hoyos; Samuel Palermo（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE CICC 2026` · 题录号 `S017`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、7-bit、总采样率 3.5 GS/s，在输入频率 1.75 GHz条件下测得 SNDR 为 34.58 dB、SFDR 为 45.3 dB，整机/核心功耗为 2.41 mW（total_chip），采用 16nm FinFET 工艺。

补充原文字面记录：该 7-bit 单通道时间域 ADC 在 3.5 GS/s 采样率、Nyquist 输入频率（约 1.75 GHz）下，实测 SNDR 为 34.58 dB，SFDR 为 45.3 dB，总功耗为 2.41 mW，工艺为 16nm FinFET，FoM 为 15.7 fJ/conv.-step。

## 电路结构与关键方法

如图 1 所示，该工作提出了一种基于折叠器（Folder）、线性增强型时间放大器（TA）以及相同粗/细 TDC 的时间域 ADC 架构。电压-时间转换器（VTC）将差分输入电压转换为脉冲对，随后 1-bit MSB 折叠器将其转换为单极性脉冲（图 2）。粗/细 TDC 采用完全相同的 3-bit 结构（图 3），并通过在输入端引入 6 个缓冲器的公共延迟路径以极低开销缓解比较器亚稳态。粗细 TDC 之间插入了一个标称增益为 8 的线性增强型时间放大器（图 4），用于放大残差并实现 TDC 电路的复用。

## 实现边界与校准口径

采用 16nm FinFET 工艺实现，芯片有源面积为 0.0012 mm²。功耗总计 2.41 mW。校准方面，ADC 的失调和增益在片外通过应用低频正弦波输入并采用简单的线性化直方图统计方法进行前台校准（Foreground calibration）。

## 已核证据范围

基于 3 个样片的实测结果。如图 6 所示，SNDR 在低频时为 36.85 dB，Nyquist 频率下为 34.58 dB；如图 9 所示，实测 DNL/INL 小于 ±0.8 LSB，功耗明细和频谱性能分别通过 Fig. 7、Fig. 8 及 Table I 进行了详细验证。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 4. (a) Linearity-enhanced time amplifier (nominal gain of 8), (b) principle of operation, (c) TA input delay matching circuit, and (d) *

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 6. Measured ADC SNDR and SFDR vs input frequency for 3 samples.*

