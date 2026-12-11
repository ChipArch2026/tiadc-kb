---
type: paper
status: 核心图文已核
created: 2026-12-01
updated: 2026-12-01
venue: Electronics Letters
year: 2026
author: Qiang Yu; Qiang Li
architecture: 共享全速 T/H 与 4 路两级流水 SAR
channels: 4
fs_gss: 5
resolution_bits: 10
process: 28 nm CMOS
sndr_db: 51.8
sfdr_db: 67.9
power_scope: "核心、输入缓冲和数字校准分别报功耗；见原文"

tags: [paper, ti-adc, ti-sar, background-calibration]
venue_group: "TCAS_TMTT_OJSSCS"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "采样与自举开关"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["采样与自举开关"]
mismatch_focus: ["offset_mismatch"]
paper_id: S009
---
# Electronics Letters 2026 Yu 共享采样与后台失调校准

[[08-TI-ADC校准入门与新增文献|← 返回校准阅读入口]]

**文献**：*A 10-b 5-GS/s Passive T/H Assisted Time-Interleaved Pipelined-SAR ADC With Pre-Quantization and Background Offset Calibration*，Electronics Letters 62，e70603，2026；[DOI](https://doi.org/10.1049/ell2.70603)。

**为什么值得补**：论文用全速共享无源 T/H 组织采样，并讨论预量化、比较器和残差放大器的后台失调校准；适合和独立各路采样加时偏校准的方案对照。

**证据与边界**：摘要称 28 nm 硅原型在 Nyquist 输入下 SNDR 51.8 dB、SFDR 67.9 dB（PDF p.1）。p.2 区分后台校准与 TI gain/offset 系数的前台提取；p.3 分别报告核心 57.4 mW、输入缓冲 22.8 mW、数字校准 107.2 mW，电源不同，不能只引用其中一项作总功耗。原图与完整测试条件尚未逐项核对。

**接下来要查**：共享采样如何影响时偏可观测性、驱动和建立；哪些系数前台提取、哪些在运行中持续更新。相关已有论文：[[CICC 2026 Cao 单采样四路MDAC与后台位权校准]]。
<!-- 2026-12-10-DEEP-UPGRADE -->
## 全文深度拆解（2026-12-10 补充核验）

### 1. 核心痛点与方案定位
传统时间交织（TI）ADC 存在严重的时偏（Skew）校准难题，且高速下级联流水线 SAR 第一级面临极紧的比较与建立时间约束。此外，在先进工艺中，比较器和余量放大器（RA）的失调对 PVT 变化敏感且随器件老化漂移，而传统后台失调校准在直流或特定频率输入（$nF_S/N$）时失效。本文通过共享无源 T/H 消除了时偏，结合预量化与基于斩波（Chopping）的后台失调校准，实现了稳健的 10-b 5-GS/s 转换。

### 2. 数学模型与算法收敛机理
为了消除直流或特殊输入频率（$nF_S/N$）下输出均值偏离比较器真实失调的缺陷（见 Fig. 4a-b），系统引入了斩波技术将输入信号调制为零均值信号（见 Fig. 4c）。片上后台校准（BOC）通过计算连续 $2^{16}$ 个样本输出码字的统计平均值来反映失调，其调整控制字根据平均值的符号进行增减，当绝对值超过阈值（第一级与第二级均设为 4 LSB）时启用校准。TI 增益与失调失配系数在则前台提取，而差分增益误差（IGE）通过注入占约 $12.5\text{ mV}_{\text{PP}}$ 的抖动进行后台校准。

### 3. 电路结构与硬件开销
本文采用了 4 通道交织的两级流水线 SAR 架构，总采样率达 5 GS/s，其中单通道运行于 1.25 GS/s，并通过局部交织将转换速度降至 625 MS/s（见 Fig. 1）。前端包含一个全速共享无源采样保持电路（Passive T/H），采用底板采样，省去了传统通道间的时偏（Skew）校准。第一级解析 4 位并引入预量化（Pre-Quantization），第二级为 7 位 SAR ADC（第一位作为级间冗余），并在放大阶段后通过数模转换器（DAC）注入消去电压以补偿余量放大器（RA）及第二级比较器的失调。

### 4. 工程实现边界与复现启示
片上集成电路包含：无源 T/H 网络、抖动发生器（Dither Generator）、4 个子 ADC（含第一级 4-bit 预量化与第二级 7-bit SAR）、余量放大器（RA）以及片上数字校准电路。片外或接口部分：采用 LVDS 接口进行数据输出；TI 增益与失调失配系数在片外/前台进行提取，而比较器和 RA 的失调以及 IGE 校准在片上后台进行。测试时对输入信号无特殊盲区频率限制，斩波技术可将任意输入信号及直流调制为零均值信号。

在 MATLAB/Python 行为级建模或 28nm CMOS 电路设计中，可借鉴“全速共享无源 T/H + 第一级 4-bit 预量化”以彻底避开通道时偏校准并放松第一级时间预算。在后台失调校准设计中，引入斩波开关（Chopping Switches）将输入和残差调制为零均值信号，通过连续 $2^{16}$ 个样本的输出码字平均值，可有效实现对比较器和开环 RA 失调的自适应检测与补偿。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*FIGURE 1 Top-level 10-b 5-GS/s TI Pipelined-SAR ADC architecture.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*FIGURE 2 (a) Schematic of the passive T/H and the first stage ADC. (b) Timing diagram of passive transfer and pre-quantization.*
