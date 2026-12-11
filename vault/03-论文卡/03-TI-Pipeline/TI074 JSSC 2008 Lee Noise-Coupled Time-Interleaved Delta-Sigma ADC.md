---
type: paper
paper_id: TI074
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2008
author: "Kyehyung Lee; Jeongseok Chae; Mitsuru Aniya; Koichi Hamashita; Kaoru Takasuka; Seiji Takeuchi; Gabor C. Temes"
doi: "10.1109/JSSC.2008.2006311"

architecture: 2-channel noise-coupled TI delta-sigma ADC (non-SAR)
channels: 2
fs_gss: 0.2
fs_b_gss: 0.12
resolution_bits:
quantizer_bits: 4
process: 0.18 um CMOS
sndr_db: 79
sfdr_db: 101
power_mw: 28
power_scope: "Prototype A: 13 mW analog + 15 mW digital (Table I); Fig.18 breakdown excludes output buffers. Prototype B: 10 mW analog + 5 mW digital."
tags: [paper, time-interleaving, delta-sigma, noise-coupling, non-sar]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["none_or_single_channel"]
---

# TI074 · Noise-Coupled Time-Interleaved Delta-Sigma ADC

> [!info] 阅读范围
> IEEE JSSC 2008, vol.43, no.12，印刷 pp.2601–2612；本地 PDF 共12页，正文 PDF pp.1–10，参考文献 p.11，作者简介 p.12。已渲染核验正文关键原图、公式、Table I 和测量图，属于“核心图文已读”，不等于逐段全文精读或版图级复现。原 PDF SHA-256：f91be5ee66fcdc27c57253f25c219be7d00b4301691c1451bfb1e20d84a05cfc。

## 定位与方法

这是双通道、过采样、离散时间 noise-coupled ΔΣ ADC，**不是 TI-SAR**，也不是高速宽带 Nyquist TI-ADC。两条二阶 ΔΣ 环路交叉耦合量化噪声；作者推导 TI 后出现额外噪声整形因子，并利用两路量化噪声去相关缓解基带噪声/杂散问题。图中4 bit 是内部量化器位数，系统输出名义分辨率在本轮核验内容中未明确，元数据留空。

Eq.(18)，PDF p.4（印刷 p.2604）：
$$
V=U+NTF(1-z^{-1/2})Q
$$
相较非交织 NCS 的 $1-z^{-1}$，NCTI 得到 $1-z^{-1/2}$。作者称基带附近约有6 dB SQNR改善（Fig.2、4、5，PDF pp.2–4）；这是推导/理论解释，不是独立硅上测得的增益。Fig.3 展示两路量化噪声去相关；Fig.6 的5%通道绝对增益差结果是仿真，作者报告相对传统结构 SNDR 提升超过17 dB，不能写成实测 mismatch 容忍度。

原图显示的电路：Fig.7–9（PDF pp.3–5）为系统框图、开关电容实现及 A/B 首级输入结构。Fig.8 标出 CS1=3.5 pF、DAC单位元×14。A 的输入采样电容与 DAC 电容分离，B 共用。Fig.10（PDF p.6）为望远镜式共源共栅 OTA 与 SC CMFB；正文参数 DC gain 50 dB、PM>70°、GBW 1.2 GHz、偏置2.6 mA、供电1.5 V。Fig.11（PDF p.7）显示两级前置放大、track-and-latch、SR latch、输入失调采样组成的4-bit内部量化器。Fig.12 是四级对数移位器 DWA，Fig.13 是时钟脉冲发生器。

## 指标：Prototype A/B 分开记录

Table I，PDF p.10（印刷 p.2610）；频谱条件对应 Fig.15–16（PDF p.9）。

| 指标 | A：分离采样/DAC电容 | B：共用采样/DAC电容 |
|---|---:|---:|
| 采样率 | 200 MS/s | 120 MS/s |
| ΔΣ 时钟 | 100 MHz | 60 MHz |
| 带宽 / OSR | 4.2 MHz / 12 | 2.5 MHz / 12 |
| 差分输入满幅 | 1.44 Vpp | 未列，待核 |
| 参考电压 | 0.72 V | 未列，待核 |
| DR / SNDR / THD | 81 / 79 / −98 dB | 83 / 81 / −104 dB |
| SFDR | 101 dB（Fig.15） | 105 dB（Fig.16） |
| FoM | 0.48 pJ/conversion-step | 0.33 pJ/conversion-step |
| 模拟 / 数字功耗 | 13 / 15 mW | 10 / 5 mW |

A 的 Fig.15 输入47.3 kHz、−1.45 dBFS，ΔΣ时钟100 MHz、FFT 131072点；B 的 Fig.16 输入200 kHz、−1.37 dBFS、时钟60 MHz、FFT 131072点。不能把 B 的81 dB SNDR与 A 的4.2 MHz带宽拼成同一工况。

> [!warning] 原型时钟归属
> 60 MHz 对应共用电容的 B；分离电容的 A 使用100 MHz ΔΣ时钟。勿把 B 的时钟限制套给 A。

Fig.17/20 是幅度扫描，报告 A/B 的 DR 分别81/83 dB；Fig.19 是 A 约10 kHz–4 MHz 频率扫描。Fig.18 的 A 功耗分布为积分器33.9%、量化器12.7%、bootstrap switches 2.6%、clock 与 DEM 50.8%，但该模块分布不含 output buffers。Table I 的功耗是 A 13+15 mW、B 10+5 mW，不能把 Fig.18 百分比解释成全芯片功耗边界。

工艺为0.18 µm 2P4M CMOS。Table I 列面积3.67 mm²；Fig.14 标注约1965×1870 µm，乘积约3.67 mm²。正文指出 pad 数影响 die 尺寸，故不称作纯有源核心面积，也不拆分成 A/B 各自面积。低于200 kHz 使用 Audio Precision；200 kHz–4 MHz 使用单端 RF 源、带通滤波和板上差分缓冲。FFT窗函数未明确，不猜测。

## 全部原图裁片

附件均从原 PDF 按 bbox 裁剪，300 dpi。页码/图号见下列标题；bbox 与 SHA-256 见 原图来源索引 和目录 manifest。

### Fig.2 NCTI 推导（PDF p.2，印刷 p.2602）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Eqs.1–6 分路/噪声耦合（PDF p.2，印刷 p.2602）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.3 量化噪声相关性（PDF p.3，印刷 p.2603）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.4 NCTI 框图（PDF p.3，印刷 p.2603）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.5 NTF 响应（PDF p.3，印刷 p.2603）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.6 5%增益差仿真（PDF p.3，印刷 p.2603）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.7 芯片系统框图（PDF p.3，印刷 p.2603）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.8 开关电容实现（PDF p.4，印刷 p.2604）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Eqs.8–18 TI推导（PDF p.4，印刷 p.2604）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.9 A/B首级电容（PDF p.5，印刷 p.2605）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.10 OTA/CMFB（PDF p.6，印刷 p.2606）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.11 4-bit量化器（PDF p.7，印刷 p.2607）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.12 DWA（PDF p.7，印刷 p.2607）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.13 时钟发生器（PDF p.8，印刷 p.2608）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.14 芯片显微照片（PDF p.9，印刷 p.2609）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Table I 性能（PDF p.10，印刷 p.2610）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.15 A实测频谱（PDF p.9，印刷 p.2609）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.16 B实测频谱（PDF p.9，印刷 p.2609）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.17 A动态范围（PDF p.9，印刷 p.2609）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.18 A功耗分解（PDF p.9，印刷 p.2609）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.19 A频率扫描（PDF p.10，印刷 p.2610）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.20 B动态范围（PDF p.10，印刷 p.2610）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.21 FoM比较（PDF p.10，印刷 p.2610）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 关系边界与对 TI-SAR 的价值

本地 ISSCC 2008 Digest Paper 27.4（印刷 pp.494–495；合订 PDF pp.678–679）题名、作者与 JSSC 版一致，JSSC References p.2611 Ref.[29] 指向该会议稿，因此备注为同一设计的会议版/期刊扩展版，不另建 TI ID，不建立技术继承边。Ref.[9]、[10] 仅是作者引用的背景工作，不从普通引用推定电路继承。

对 TI-SAR 的价值在于跨架构理解“交织如何改变噪声/误差通路”；本文没有 SAR CDAC 位权、逐次逼近或 TI-SAR 后台时序偏斜校准，不计入 TI-SAR 统计，也不加入其结构演化链。

## 复现路线

**MATLAB：** 按 Fig.2、4 与 Eqs.(1)–(18) 建两路二阶离散时间 ΔΣ 模型，分开实现 NCS/NCTI、STF/NTF、量化器与通道合并。固定 OSR、输入幅度及 FFT 规则比较带内噪声、SNDR 和杂散；复核约6 dB解释。再加入5%增益差复核 Fig.6，并将仿真数与论文图读数分开记录；时钟误差、热噪声、有限 OTA 增益逐项添加。

**Cadence：** 按 Fig.8–13 建 SC 积分器、采样开关、DAC/量化器、DWA 和时钟；A/B 分开。已知起点为 CS1=3.5 pF、OTA DC gain 50 dB、PM>70°、GBW 1.2 GHz、2.6 mA、1.5 V。器件尺寸、完整电容矩阵、全部相位细节、比较器噪声、寄生和 PVT 条件仍待原文/设计补足。先验证建立、稳定、FFT和功耗边界；无法用相同工艺和版图时只能称结构级或行为级复现。

## 待核

- 系统输出名义分辨率和完整编码/抽取边界。
- Prototype B 输入满幅与参考电压。
- FFT 窗函数、含 output buffer 的全芯片功耗精确边界。
- 3.67 mm² 是否对应 A/B 独立实现：没有证据拆分。

## 索引

- [[TI074 JSSC 2008 Lee Noise-Coupled Time-Interleaved Delta-Sigma ADC#TI074|总表 TI074]]
- [[TI074 JSSC 2008 Lee Noise-Coupled Time-Interleaved Delta-Sigma ADC#TI074|结构与指标总表]]
- TI-ADC 调研总览
- 文献主题地图
- 原图裁切来源与校验
