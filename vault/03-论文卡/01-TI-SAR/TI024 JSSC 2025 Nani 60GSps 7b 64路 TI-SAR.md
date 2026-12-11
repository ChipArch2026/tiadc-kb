---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-09
venue: "JSSC"
year: 2025
author: "Claudio Nani; Enrico Monaco; Nicola Ghittori; Alessandro Bosi; Domenico Albano; Claudio Asero; Nicola Codega; Alessio Di Pasquo; Ivan Fabiano; Marco Garampazzi; Fabio Giunco; Leonardo Daniel Herbas Burgos; Gabriele Minoia; Paolo Rossi; Marco Sosio; Leonardo Vignoli; Enrico Temporiti; Shawn Scouten; Stephen Jantzi"

pdf_page: 1
architecture: "64-way TI partial loop-unrolled SAR sub-ADC"
fs_gss: 60.0
process: "5 nm technology"
power_scope: "ADC+VGA 总功耗含 AFE、校准和辅助电路；VGA 不可旁路。"
tags: [paper, ti-sar, core-reviewed]
channels: 64
power_mw: 109.3
resolution_bits: 7
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织"]
mismatch_focus: ["timing_skew"]
paper_id: TI024
---
# A 5-nm 60-GS-s 7b 64-Way Time Interleaved Partial Loop Unrolled SAR ADC Achieving 35.2dB SNDR up to 32 GHz

> [!info] 阅读范围
> 已基于本地原始JSSC PDF直接渲染并目视核验PDF pp.3,6–10的Fig.4/5、11、13、18–21及Table II；关键局部原图已裁出并登记来源。以下仍是核心图文阅读，不代表器件级实现、全部公式和PVT均已核验。

- **作者**：Claudio Nani; Enrico Monaco; Nicola Ghittori; Alessandro Bosi; Domenico Albano; Claudio Asero; Nicola Codega; Alessio Di Pasquo; Ivan Fabiano; Marco Garampazzi; Fabio Giunco; Leonardo Daniel Herbas Burgos; Gabriele Minoia; Paolo Rossi; Marco Sosio; Leonardo Vignoli; Enrico Temporiti; Shawn Scouten; Stephen Jantzi
- **年份／来源**：2025 / JSSC
- **结构／通道**：64-way TI partial loop-unrolled SAR sub-ADC / 64
- **采样率／位数／工艺**：60 GS/s / 7 bit / 5 nm technology
- **SNDR／SFDR／功耗**：35.5 / 35.2 dB / — / 109.3 mW
- **输入条件／范围**：20/32 GHz；VGA 最大增益，ADC+VGA
- **功耗口径与备注**：ADC+VGA 总功耗含 AFE、校准和辅助电路；VGA 不可旁路。
- **原文**：PDF 页码待核实。

## 摘要定位证据

PDF p.1摘要：60-GS/s 7b 64-way TI ADC；non-binary partial loop-unrolled SAR subADC；5nm；AFE/ADC SNDR分别35.5/35.2dB至20/32GHz；109.3mW from 0.9V。题名写ADC 35.2dB up to32GHz，与摘要一致。

## 结构入库与后续

[[TI-SAR结构 024 2025 核心图文]] · [[TI024 JSSC 2025 Nani 60GSps 7b 64路 TI-SAR#TI024|总表 TI024]]。已核查核心图文；其他图表和完整校准条件仍需继续复核。


## 原始 PDF 关键页面

**PDF 第 6 页（整页，含 Fig. 11、18–19、Table II 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**PDF 第 9 页（整页，含 Fig. 11、18–19、Table II 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*


## Luna 图文阅读记录

# TI024 图文核验：5-nm 60-GS/s 64-way partial LU SAR ADC

## 文献信息

- **题名：** *A 5-nm 60-GS/s 7b 64-Way Time Interleaved Partial Loop Unrolled SAR ADC Achieving 35.2dB SNDR up to 32 GHz*
- **来源：** IEEE Journal of Solid-State Circuits, Vol. 60, No. 4, April 2025, pp. 1210–1221。
- **原始 PDF：** 
- **核验范围：** PDF 本地页 2–10；下方同时标注期刊印刷页码。

## 结论概述

该 ADC 是分层 TI：8 路 interleaved track-and-hold（TH）各自驱动 8 个 SubADC，总计 64 个 SubADC。每个 7-bit SubADC 采用 partial loop-unrolled SAR：前 4 个 MSB 决策用独立 coarse/LU comparators，后 4 个 LSB 决策回到单个 SAR comparator。TH 输入开关采用 NMOS 主采样管和交叉 dummy 器件；正文明确其低输入共模（250 mV）使其不需要 bootstrap。作者在 60 GS/s、VGA 最大增益、VGA 不可旁路的条件下测得 ADC+VGA SNDR 为 35.5 dB（20 GHz）和 35.2 dB（32 GHz）。109.3 mW 是 ADC+VGA 总功耗，包括 AFE、校准及辅助电路，不是裸 ADC core 的功耗。

## 架构与转换机制

### Fig. 4 — Partial LU SAR SubADC（PDF p.3，期刊 p.1212）

**实际可见：** 图中 differential `Vin_p/Vin_n` 经过 DAC/reference 网络后进入橙色虚线框 LU 部分；其内是若干串接的 `LU Comp` 与 `LU Logic`。蓝色虚线框 SAR 部分包含一个 `SAR Comp` 与 `SAR Logic`。两种 DAC/offset DAC 及 `Offset correction` 反馈线路横跨转换链。图注指出 LU 部分由 4 个 coarse LU comparators 构成。

**机制解释：** 正文称 7 bit 分 8 个 conversion steps：前 4 个 MSB 使用 loop-unrolled dedicated comparators，后 4 个 LSB 由传统 SAR 单 comparator 完成。LU comparator offset 由冗余 DAC 可容忍范围和决策序列检测；这不等于每个 comparator 的误差都被完全测量到零。图 5 的时序分成 track、LU MSB cycles 和 SAR LSB cycles。图只给概念结构，没有把全部开关级 DAC 细节和采样前端纳入同一图。


### Fig. 11 — AFE + ADC hierarchical TI 架构（PDF p.6，期刊 p.1215）

**实际可见：** 左侧 VGA 接到分支节点；图示 TH #1 至 TH #8，每个 TH 后接 follower，再进入标为 Array 1…Array 8 的 SubADC 组。Array 1 显示 SubADC 1、2、3…8；Array 8 示意另一个 8 路组。下方时钟链画出半速 CK 经 ÷4、STC Calib 和 SAR Clock Gen，并标出 SAR Clock 1…64、Timing Control 与 Gain/Offset Control。

**机制解释：** 正文说明每个 TH 是 8-way interleaved，驱动 8 个 SubADC，因此是 8×8=64 个子 ADC 的分层结构；TH 和 SubADC 相位由单一 PLL half-rate clock 衍生。AFE 包括 100-Ω differential termination 和可调 VGA。图中的 8 路 TH、8 组 SubADC、64 路 SAR clock 与正文相互吻合。该框图没有画出具体电压波形，也不能由箭头推导完整 clock non-overlap margin。


### Fig. 13 — TH sampling switch 与时序（PDF p.7，期刊 p.1216）

**实际可见：** (a) 中 `In_p/In_n` 两条差分输入各通过主采样开关送到 follower 输入；图中还有交叉连接的辅助开关支路以及灰色电容符号。开关由 `CK` 控制。(b) 画出 CK1、CK2…CK8 的周期时序；图标出每个 channel `2Ts` 的采样/track 窗口、`6Ts` 的后续 hold 窗口，以及 CK1 到 CK2 的 `1Ts` 相对偏移。

**与正文对应：** 八路 TH 中每路由一只 sampling switch 加 buffer 组成。正文明确主采样开关为 NMOS，由 CMOS logic drive；输入 common-mode 为 250 mV，因而不需要 bootstrapped switch。交叉 dummy devices 用于补偿 hold phase 中由寄生耦合造成的输入 feedthrough。tracking 为 `2Ts`、hold 为 `6Ts`；重叠 tracking 有利于线性，但会稍增输入电容。采样时间偏差由八条独立 delay line 校正，每条为 current-starved inverter + 7-bit 低速 current-steering DAC，延迟调节分辨率 100 fs。图中的 switch-level connection 已实际放大检查；没有可见 transistor sizing 或电容值。


### Fig. 18 / Fig. 19 / Table II — 实测 spectrum 与比较表（PDF p.9，期刊 p.1218）

**Fig. 18 实际可见：** 四个 spectrum panel 对比低频输入下 interleaving-artifact calibration 前（上）后（下）的输出。正文给出的测试输入为 `−0.7 dBFS`，full-scale `0.5 Vppd`；增益和 offset calibration 在 background 运行，timing-skew 用实际 application signal 做 foreground 校准，正弦测量期间校准系数保持不变。图中可见交织 spur 的变化；本稿不从图像像素估算 spur 电平。

**Fig. 19 实际可见：** 两列分别是 20-GHz（上）和 32-GHz（下）输入的输出谱。正文报告校准后的 ADC+VGA SNDR 分别 35.5 dB、35.2 dB。不能把这两个值标成裸 ADC 的 SNDR，因为 VGA 无法 bypass，失真、噪声也计入测量。

**Table II 可见值：** This work：5 nm、60 GS/s、7 b、109.3 mW；低频 SNDR 35.3 dB；高频 SNDR 35.5/35.2 dB；高频比较点 20/32 GHz；对应 FoM 37.7/38.75 fJ/conversion-step。表中 `AFE included?` 对 This work 标记 `yes (Power and SNDR)`。


### Fig. 20 / Fig. 21 — 输入频率和幅度依赖（PDF p.10，期刊 p.1219）

**实际可见：** Fig. 20 的横轴为输入频率 `Fin [GHz]`，纵轴为 dBc，分别画 SNDR/SNR/THD；Fig. 21 以 `Ain [dBFS]` 为横轴，分低频与高频 SNDR/SNR 曲线。图中可见 trend，不在没有数值标注处读取精确点值。正文称从 Fig. 20 测得数据外推的 jitter 约 `60 fs rms`。

**测试与功耗边界：** 测量在 60 GS/s、VGA maximum gain 下进行；VGA 不能旁路，所有测量都包含 VGA 的 distortion、power、noise。结论/正文明确 ADC+VGA（含 calibration）总功耗 109.3 mW，来自单一 0.9-V supply；包括 AFE、LU comparator calibration logic 和所有辅助块。它不是 ADC-only core 数字。


## 数值和条件汇总

| 项目 | 论文报告值 | 条件与边界 |
|---|---:|---|
| 采样率 / 分辨率 | 60 GS/s / 7 bit | 64-way TI，5-nm FinFET |
| SNDR | 35.3 dB (low frequency); 35.5 dB (20 GHz); 35.2 dB (32 GHz) | ADC+VGA；VGA 最大增益，不可旁路 |
| 输入幅度 | −0.7 dBFS | Fig. 18 低频 spectrum；0.5 Vppd full-scale |
| 功耗 | 109.3 mW | ADC+VGA at 60 GS/s；含校准、AFE、辅助块；0.9 V |
| FoM | 37.7 / 38.75 fJ/conversion-step | 对应 20 / 32 GHz 输入 |
| 时序校准延迟分辨率 | 100 fs | 八路独立 delay line；current-starved inverter + 7-bit DAC |
| TH sampling | 2Ts track，6Ts hold | 正文称低输入共模约250mV，不需要 bootstrap |

## 作者主张、图上证据与限制

- **作者主张：** partial LU 把较快的 MSB conversion 与 SAR LSB conversion 结合，降低比较器电荷/噪声代价；分层 8×8 TI 架构扩展采样率；数字校准补偿 LU comparator offset 与 TH/subADC 时间交织误差。
- **图上可确认：** Fig. 4 的 LU/SAR 分区和 offset correction 反馈；Fig. 11 的八路 TH、八组 8-subADC、VGA 和时钟/校准链；Fig. 13 的差分 sampling switch、辅助交叉支路及 2Ts/6Ts 时序；Fig. 18–21 中的测量图种类和坐标/输入标签；Table II 的列值及 AFE 统计边界。
- **正文补充而非图像读数：** 100-Ω termination、250-mV input common-mode、100-fs delay resolution、最大 VGA 增益、VGA 不可旁路、jitter 外推约60 fs rms，以及具体 SNDR/功耗说明。
- **测量局限：** SNDR 指标包含 VGA；数字 timing-skew calibration 在实际 application signal 下先做 foreground calibration，之后保持系数测 sinewave，不能据此称 timing-skew 校准在该正弦测试中持续 background 自适应。Fig. 18 的 low-frequency spectrum 未在正文片段给出确切输入频率。图上趋势不提供所有曲线点的可读数值。
- **未确认：** 100-Ω termination 的布局/校准误差、各 TH 的采样电容大小、输入带宽定义、FFT 窗口与采样点数、每一项辅助电路的独立功耗拆分，以及只对 ADC core、不含 VGA 的 SNDR。

