---
type: paper
ti_id: TI032
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2021
author: "Benjamin Hershberg; Davide Dermit; Barend van Liempd; Ewout Martens; Nereo Markulić; Jorge Lagos; Jan Craninckx"
architecture: "四路交织流水 ADC；每路 ringamp MDAC；后台监测失真"
channels: 4
channel_scope: "四路完整 TI ADC，每通道 1 GS/s"
fs_gss: 4.0
resolution_bits: 13
enob_bits: 10.0
process: "16 nm CMOS"
sndr_db: "64.1 dB @ 100 MHz; 61.9 dB @ 2 GHz (Nyquist)"
sfdr_db: "78.5 dB @ 100 MHz; 75.2 dB @ 2 GHz (Nyquist)"
power_mw: 75.0
power_scope: "包括 1.8-V 输入缓冲；核心 0.9 V；片上 clock buffer 等计入"

pdf_pages: "70–82"
evidence_level: 核心图文已读（非逐页全文精读）
tags: [paper, ti-adc, literature-review]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "流水线、残差与噪声整形", "数字校准与失配修正"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI032
---
# A 4-GS/s 10-ENOB 75-mW Ringamp ADC in 16-nm CMOS With Background Monitoring of Distortion

> [!success] 原 PDF 关键架构、校准/时序和测量图已渲染并目视核对；本文按物理 PDF 页码引用。这是核心图文级分析，不代表逐页全文或逐晶体管核验。

## 文献信息

- **TI 编号**：TI032
- **作者**：Benjamin Hershberg; Davide Dermit; Barend van Liempd; Ewout Martens; Nereo Markulić; Jorge Lagos; Jan Craninckx
- **刊物/年份**：JSSC / 2021
- **原 PDF**：（PDF 物理页 70–82）
- **架构**：四路交织流水 ADC；每路 ringamp MDAC；后台监测失真
- **通道口径**：四路完整 TI ADC，每通道 1 GS/s
- **测量指标主记录**：SNDR 64.1 dB @ 100 MHz; 61.9 dB @ 2 GHz (Nyquist)；SFDR 78.5 dB @ 100 MHz; 75.2 dB @ 2 GHz (Nyquist)；功耗 75 mW
- **相关入口**：[[JSSC 2021 Hershberg Ringamp Pipeline SDR监测#TI032|逐篇总表]] · TI-ADC 论文总表：结构与指标 · [[00-从这里开始]]

## 架构与每通道流水

Fig. 1（原 PDF p.71）给出四通道顶层、输入/时钟缓冲。每通道 1 GS/s，四路合成 4 GS/s；数字流水量化为 13 bit，Nyquist 输入下 ENOB 为 10.0。Fig. 3（同页）中每通道包括九级 1.5-bit MDAC，后接 1.5-bit 与 3-bit 后端。首级采用 passive-hold 以减少子 ADC 采样路径，早期量化与跟踪/残差建立时间重叠。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 7（p.74）显示自复位差分 ringamp、数字控制的 trapped-charge 偏置与共模反馈，以及事件触发控制。该图支持这些块级连接和时序关系；本文卡不据此臆测版图寄生或未标明的晶体管尺寸。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 芯片测量

| 输入 | SNDR / SFDR | ENOB | 证据/条件 |
|---|---:|---:|---|
| 100 MHz | 64.1 / 78.5 dB | 10.4 bit | Fig. 13，p.80；−1 dBFS，N_DEC=929 |
| 2 GHz（Nyquist） | 61.9 / 75.2 dB | 10.0 bit | Fig. 13，p.80；−1 dBFS，N_DEC=929 |

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 背景监测与校准边界

ADC$_{vx}$ SDR 监测器放在每通道第 1–3 级，较后级省略。它以随机/比较器判定和宏区间统计估计 ringamp 的 SDR。Fig. 15（p.80）把估计 SDR 与通道 FFT 的 THD 随数字 ringamp bias code 的变化进行对照；曲线相关，但作者指出 THD 还包含其他误差源，所以二者不相等。宽广的近最优区间说明偏置可用较粗的 code 搜索。论文证据支持“后台监测”，本次核对未见闭环自适应更新偏置的实测结果，不能写成自动后台校准。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

通道交织 spur 的 delay/gain 设置通过前台确定，系数由片外求得后固定；这和 SDR 背景监测是两件不同的事。Fig. 16（p.81）比较 under/critical/over-damped bias 的分箱数据与动态 INL。

## 功耗、面积与复现路线

- 75 mW 总功耗包括输入缓冲；其中输入缓冲 11.9 mW、clock buffer 2.4 mW、每通道 15.2 mW，4×15.2 + 11.9 + 2.4 ≈ 75.1 mW（四舍五入）。core 0.9 V，输入缓冲 1.8 V；36 个 ringamp。
- active area 0.194 mm²，不含 decoupling capacitors。Table I p.81 给出 18 fJ/conv-step、Schreier FoM 166 dB。
- 复现顺序：建 4 路采样时序与 pipeline MDAC 行为模型；再实现自复位 ringamp 的瞬态/记忆模型；最后单独评估 SDR 监测器与 FFT-THD 的相关性。需要把“监测器读数”“外部评估的 THD”和“bias 更新动作”分成三个模块。

## 证据与边界

架构 Fig. 1、3 p.71；ringamp Fig. 7 p.74；实测 Fig. 13 p.80；监测 Fig. 15 p.80；Table I p.81。页码为 PDF 物理页。本卡是关键图文级分析，非逐页全文精读。

## 关系与研究定位

本卡把原文明确的结构、可见图中信息和测量边界分别记录；没有证据表明该工作是库中其他设计的直接技术继承，因此不新增 `derived_from` 关系。可通过 TI-ADC 论文总表：结构与指标 与其他架构按指标条件对照。
