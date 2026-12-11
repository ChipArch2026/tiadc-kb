---
review_stage: "selected_original_PDF_circuit_and_measurement_pages_verified"
channels: 8
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2014
author: "Sunghyuk Lee; Anantha P. Chandrakasan; Hae-Seung Lee"

pdf_page: "PDF p.2 Fig1, p.3 Fig2–3 clocks, p.8 Fig15–18 before/after, p.9 Fig19–23"
architecture: "TI-SAR with full-rate flash timing reference"
fs_gss: 1
resolution_bits: 10
sndr_db: 51.4
sfdr_db: 59.1
power_mw: 18.9
process: "65 nm CMOS"
power_scope: "18.9mW@1V includes clock3.34, 4b flash5.04, SAR9.18, reference1.35mW; excludes OFF-CHIP digital timing-skew estimation energy, external 1V reference source"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 053 2014 核心图文文献卡", "TI-SAR 053 2014 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "交织时钟与时偏调节", "数字校准与失配修正", "时间域VTC/TDC与时量化"]
mismatch_focus: ["timing_skew"]
paper_id: TI053
---
# A 1 GS/s 10b 18.9 mW Time-Interleaved SAR ADC With Background Timing Skew Calibration

## 原论文图文核查
> [!info] JSSC2014 PDF **p.2–3/7–9** 已直接查看系统 Fig.1/2 时钟、Fig.15–18 校准频谱及 Fig.22/23；以关键页为单位，非全文晶体管细读。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- **8路 TI-SAR×125MS/s + full-rate 1GS/s 4-bit flash ADC**：flash 给全速 MSB 粗码，也因无 TI sampling skew 充当**时间参考**；各子 SAR 再取7 bit（含1bit redundancy）合成10b。不是另加一个纯参考 ADC 通道；flash 自身贡献数字码。
- 时偏算法利用 flash 输出与各 SAR coarse code 误差估计 skew；**timing skew estimator 计算在片外**，得到系数后通过 chip 中 **programmable clock delay** 调节各通道采样沿。注意论文称可 background 运作，但不能说整个估计算法都在芯片上。
- Fig.2–3 p.3：clock divider/H-tree/global delay 负责 flash vs SAR 均值对齐，local delay 各通道调 skew；实际频率可从 clock tree 读，不要把 local trim 功耗当所有逻辑校准功耗。

## 实测与功耗边界
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- p.8 Fig.15–18 展示 single-lane 与 8-channel TI 的 FFT 对照；校准前后必须分开，作者多处用同一 near Nyquist 输入，但不同频点不能混合。
- p.9 Fig.20–22：硅片 measured SNDR/SNR/HD2/HD3 vs input frequency、三颗芯片之间的曲线；near Nyquist @1GS/s **SNDR51.4dB/SFDR59.1dB**，INL/DNL约±1LSB；剩余 timing skew 约 **0.55ps rms** 是从 residual spur tone **估算**，约0.3ps RMS的项来自低/高频SNR推导，不是单独的 jitter analyzer。
- p.9 正文：**18.9mW**=clock **3.34mW**+flash **5.04mW**+TI SAR **9.18mW**+reference **1.35mW**；外部供给1V reference；**不包括 off-chip digital timing-skew estimator power**。作者称估算可按启动/PVT事件间歇运行，不能把“功耗可忽略”理解为已测为0。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- 图中 flash ADC 的高输入负载和参考时钟额外模拟功耗是此方案的重要权衡，尤其对低功耗 background LMS 设计具有启发，但尚未完成 Spectre+RTL 模拟估计。

## 原始来源
[[TI-SAR结构 053 2014 已核对核心图文]] · [[TI053 JSSC 2014 Lee 1GSps 10b 8路 TI-SAR#TI053|TI053]]

> [!warning] 原文差异：摘要 59.1dB Nyquist SFDR；Fig.18 于 fin≈479MHz 的实测频谱为 60.0dB。两种原始报告均保留，不擅自统一。
