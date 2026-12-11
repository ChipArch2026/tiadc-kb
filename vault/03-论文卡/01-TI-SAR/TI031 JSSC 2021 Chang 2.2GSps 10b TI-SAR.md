---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2021
author: "Dong-Jin Chang; Michael Choi; Seung-Tak Ryu"

pdf_page: 89
architecture: "Relative-prime time-interleaved sub-ranging SAR ADC"
fs_gss: 2.2
process: "28 nm CMOS"
power_scope: "总功耗 18.2 mW；on-chip skew+slope calibration 占比约 4.5%；113 fs 为估算。"
tags: [paper, ti-sar, core-reviewed]
sndr_db: 44.9
power_mw: 18.2
resolution_bits: 10
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织"]
mismatch_focus: ["timing_skew"]
paper_id: TI031
---
# A 28-nm 10-b 2.2-GS/s 18.2-mW Relative-Prime Time-Interleaved Sub-Ranging SAR ADC With On-Chip Background Skew Calibration

> [!info] 阅读范围
> 已由 Luna 渲染并视觉检查关键原图与测量图；以下记录是核心图文阅读，不代表每个器件、所有公式均已核验。

- **作者**：Dong-Jin Chang; Michael Choi; Seung-Tak Ryu
- **年份／来源**：2021 / JSSC
- **结构／通道**：Relative-prime time-interleaved sub-ranging SAR ADC / 18（细路）+5（粗路）
- **采样率／位数／工艺**：2.2 GS/s / 10 bit / 28 nm CMOS
- **SNDR／SFDR／功耗**：44.9 dB / 52.6 dB（图） / 18.2 mW
- **输入条件／范围**：1 GHz；输出抽取 163 倍；图中 SFDR 52.6 dB 与摘要 &gt;52.8 的口径分别记录
- **功耗口径与备注**：总功耗 18.2 mW；on-chip skew+slope calibration 占比约 4.5%；113 fs 为估算。
- **原文**：PDF 第 89 页。

## 摘要定位证据

PDF p.89 摘要：18-channel TI 10-bit 2.2-GS/s SAR ADC，28-nm CMOS；SFDR &gt;52.8dB、SNDR &gt;44.9dB、功耗18.2mW；near Nyquist input。作者 Dong-Jin Chang, Michael Choi, Seung-Tak Ryu。

## 结构入库与后续

[[TI-SAR结构 031 2021 核心图文]] · [[TI031 JSSC 2021 Chang 2.2GSps 10b TI-SAR#TI031|总表 TI031]]。已核查核心图文；其他图表和完整校准条件仍需继续复核。


## 原始 PDF 关键页面

**PDF 第 91 页（整页，含 Fig. 3、9–10 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**PDF 第 95 页（整页，含 Fig. 3、9–10 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*


## Luna 图文阅读记录

# TI031 图文阅读草稿：Relative-prime TI sub-ranging SAR

> 状态：已对原 PDF 架构、校准电路及测量页面进行高分辨率渲染，并用图像查看工具实际核对。此文件是独立草稿，不代表全文精读。

## 文献信息

- 题名：A 28-nm 10-b 2.2-GS/s 18.2-mW Relative-Prime Time-Interleaved Sub-Ranging SAR ADC With On-Chip Background Skew Calibration
- 作者：Dong-Jin Chang、Michael Choi、Seung-Tak Ryu
- 来源：IEEE Journal of Solid-State Circuits, vol. 56, no. 9, Sep. 2021, pp. 2691–2700；DOI: 10.1109/JSSC.2021.3073976
- 
- 摘要报告 28 nm CMOS、10-bit、2.2 GS/s、18.2 mW。设计有 18 个 fine channels；另有 5 个 time-interleaved coarse channels。论文把 18-channel 指主 TI ADC 的 F-ADC 通道数，并非将 5+18 写成 23 个等价 full-resolution 通道。

## 一句话概括

这篇工作以 5 路 2.5-bit coarse SAR 和 18 路 7.5-bit fine SAR 构成 sub-ranging TI-SAR。由于 5 与 18 互质，各 coarse channel 可以轮流与全部 fine channels 配对；选定 C-ADC1 作 timing reference，每个 F-ADC 与它同采样时利用 F-SAR 的冗余判决位探测采样差异，再由输入斜率符号决定 VCDL 延迟修正方向。这样无需单独高速 ADCREF，也避免复杂数字减法。

## 原图核验记录

### Fig. 3 — relative-prime TI-SAR 架构和采样时序（PDF p.91，印刷 p.2693）

- **实际可见事实：**图内清楚标出 C-ADC1–5、F-ADC1–18、C-ADC1 作为 timing reference、C 输出的 DC[2:0] 到 F 通路、skew calibrator 及斜率检测。下方时序标出 C-ADC1 依次遇到 F-ADC1、F-ADC6、…、F-ADC14，对应 CAL[1]、[2]、…、[18]。
- **结合正文机制：**5 路 C-ADC、18 路 F-ADC 互质；每个 C ADC 为 2.5-bit SAR coarse，提供 MSBs；每个 F ADC 完成 7.5-bit SAR conversion（含冗余）。正文称经过 90 个样本后，每路 C-ADC 已与每路 F-ADC 相遇一次。C-ADC1 在配对时成为时间参考，校准最终把每个 F-ADC 的采样时刻对齐到 C-ADC1。
- **边界：**Fig. 3 不是单一 C ADC 对应单一 F ADC 的固定配对。5 路 C 的 2.5-bit 输出通过 bus 共享给 18 路 F。

### Fig. 4–5 — skew 检出和修正电路（PDF p.92–93，印刷 p.2694–2695）

- **Fig. 4 实际可见事实：**两个子图分别画输入斜率正/负时 C/F 两路 DAC transient 与冗余决策区。图示在无 skew 时 DF[8] 与 DF[7] 符号关系应相反；若同号，冗余被利用，说明 C 与 F 的采样值存在偏差。表 I 与式 (1)(2) 将输入斜率和差分符号映射成 skew 与 correction 方向。
- **Fig. 5 实际可见事实：**可见 C 的 3-bit MSB bus、FlagC/FlagF、F-ADC1 中的 skew calibrator、7-bit 和 10-bit up/down counters、RDAC 与 VCDL；时序图演示 C-ADC1 与 F-ADC1、F-ADC6 相遇时 CAL 被触发。图 (c) 展示 VCDL delay/jitter 随 bias 变化，标出约 6.2-ps delay span、约 50–80-fs jitter 图值。
- **机制：**F-ADC 冗余位 DF[7] 表示相对采样误差符号；输入 slope calculator 提供 dVin/dt 符号。一个 7-bit counter 累积以增强噪声免疫，达到边界后更新 10-bit delay code；10-bit RDAC 控制 VCDL，调节 F-ADC 的采样沿。正文给出约 40-fs step、约 6-ps delay range。F offset calibration 是 background；C offset calibration 用 RDAC foreground。
- **边界：**该 sign-sign LMS 依赖有效输入斜率及冗余判决；不代表对恒定 DC 或所有输入激励都同速收敛。作者估计 skew convergence 约 3×10⁶ samples。

### Fig. 6–8 — coarse/fine SAR 与版图（PDF p.94，印刷 p.2696）

- **实际可见事实：**Fig. 6(a) 中 C-ADC 画出 3 个 coarse decision capacitor weights，标为 3C、2C、3C；F-ADC 含 96C、64C、32C …，以及与 C 冗余关系有关的 32C 与末端冗余决策位。Fig. 6(b) 画 C tracking/3-cycle decision，以及 F tracking、数据接收、9-cycle decision、offset calibration 和 MSB transfer 时序。Fig. 7 的 top layout 图标出中央 C-ADC 阵列、对称布置的 F-ADC 阵列、clock、input、MSB 与 output routing；Fig. 8 是 F-ADC die/layout 图，标出 SAR logic/switches、CDAC、bootstrap cap、DEC 与 skew calibrator/RDAC。
- **正文补充：**C/F 两类 converter 用 non-binary CDAC 与 monotonic switching；F-ADC offset background calibration、C-ADC offset foreground RDAC calibration；bottom-plate sampling 用于减小通道 gain error。
- **边界：**版图图确认相对位置和走线示意，不是制造后金属层寄生/实际 skew 数值的直接测量。

### Fig. 9–12 / Table II — 测量表现与功耗（PDF p.95–96，印刷 p.2697–2698）

- **Fig. 9：**实测 Fs=2.2 GS/s、Fin=50 MHz（low-frequency，decimated by 163）的 FFT 标注 offset+skew calibration 后 SNDR=48.1 dB、SFDR=59.6 dB。DNL 范围 (−0.53, 0.75) LSB；INL 范围 (−1.84, 0.76) LSB。正文称 offset calibration 将 SFDR 从 44.8 dB 改善至 59.6 dB。
- **Fig. 10：**Fs=2.2 GS/s、Fin=1 GHz（near Nyquist，decimated by 163）时，图标注未校准 SNDR=32.3 dB / SFDR=41.0 dB；仅 offset 校准 SNDR=34.1 dB / SFDR=42.4 dB；offset+skew 校准 SNDR=44.9 dB / SFDR=52.6 dB。作者据此报告 skew spur 从 −40 dB 降至 −63 dB（改善 23 dB），残余 skew 由 1.6 ps 降至估算 113 fs。
- **Fig. 11：**在输入频率 sweep 中分别比较 single-channel 参考、TI with offset+skew calibration、TI with offset-only、TI without calibration。1-GHz 输入附近图中可见 skew calibration 相对 offset-only 显著改善；正文给出 SNDR 在 1 GHz 比 50 MHz 低 3.2 dB。图线上点值不另行估读。
- **Table II：**This work：28 nm、1.0 V、0.18 mm²、2.2 GS/s、18 channels、SNDRlow 48 dB、SNDRNyq 45 dB、18.2 mW、Walden FoM 57.6 fJ/conversion-step；残余 skew 113 fs（−63 dBc @1 GHz），fully on-chip calibration = Yes。摘要报告 FoM 57.8 fJ/step，与表中 57.6 fJ/step 略有差异，保留两处原文值，不自行统一。摘要 SFDR >52.8 dB；Fig. 10 在 1-GHz 点标为 52.6 dB，作为特定频点结果分别记录。
- **Fig. 12 与功耗边界：**正文称 2.2 GS/s、1.0-V supply 下总功耗 18.2 mW；整个 on-chip calibration engine（skew+slope）占总功耗 4.5%。Fig. 12 同页同时展示 measured block breakdown 与 simulated block ratios；不要把右侧 simulated DEC/Deci/Skew/Slope 百分比误写成测得的 calibration-only power breakdown。

## 机制推演（与图对应）

1. 每个输入由一组粗量化 C-ADC 与一组细量化 F-ADC 同时采样；C-ADC 给出粗结果并把 3-bit MSB 经总线交给 F-ADC。
2. 利用 C/F 的互质通道数，让 C-ADC1 周期性与不同 F-ADC 同时采同一输入。粗结果也作 timing reference，因此无需独立 ADCREF。
3. F-ADC 的冗余决策让 DF[7]/DF[8] 的关系暴露粗细两路采样差。结合数字斜率符号推断早/晚方向。
4. 7-bit 累积器形成更新事件，10-bit delay code 控制 RDAC/VCDL，逐步移动 F-ADC sample edge；其他 C/F 对的通道 skew 由该 reference sharing 与 fine-stage overrange 覆盖。

## 未确认与测量边界

- 113 fs 是作者依据 FFT tone 的估算残余 skew，不是直接 time-domain 示波器测量。
- 50-MHz 和 1-GHz 的 SNDR/SFDR 是不同输入频率的测试点；不能把 peak/low-frequency 与 near-Nyquist 数据混作一组。
- 测量功率 18.2 mW 是完整 TI ADC 原型总功耗（含片上 skew/offset calibration）；Table II 的 0.18 mm² 也包含 calibration engine。功率 breakdown 中具体测量与仿真项须区分。
- 启动/收敛的统计分布、不同输入斜率/幅度下的收敛稳态误差以及温度/电压下的 113-fs 残差，目前这些查看页未给出完整数据。
