---
type: paper
status: 核心图文已读
created: 2026-12-01
updated: 2026-12-01
venue: IEEE TMTT
year: 2026
author: Sebastian Linnhoff et al.
doi: 10.1109/TMTT.2025.3622376
architecture: 18路 SAR 与额外参考 ADC，随机通道选择及数字校正
channels: "18 + 1参考ADC"
fs_gss: 6
resolution_bits: 12
process: 28 nm CMOS
power_mw: 2500
power_scope: 含输入缓冲、参考、时钟、数字校准和 JESD204B；数字部分约1W包含在内

tags: [paper, ti-adc, ti-sar, reference-adc, calibration]
venue_group: "TCAS_TMTT_OJSSCS"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "数字校准与失配修正"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["数字校准与失配修正", "TI-ADC整机与交织组织"]
mismatch_focus: ["timing_skew"]
paper_id: S002
---
# TMTT 2026 Linnhoff 18路与片上失配校正

[[08-TI-ADC校准入门与新增文献|← 校准阅读入口]] · [[TI-ADC 时偏校准方法对照 2026-12-01|方法对照]] · [IEEE 题录](https://ieeexplore.ieee.org/document/11222843)

**结构与校准**：18 条 12-bit、375 MS/s SAR 支路，另有一条用于校准的参考 ADC；系统用通道随机选择和数字校正共同处理失配。原文 Fig. 1、3，PDF pp.2、4。不要把“18条物理支路”简单等同于同一时刻均匀工作的18相，论文说明同时需要的有效转换路数及随机选择机制。

**已核证据**：参考 ADC 辅助更新片上校正参数，正文称每条支路约每 36,000 个时钟周期更新一次（PDF p.4）。Fig. 13–14 是实测结果，输出经片上 JESD204B 送至 FPGA 后处理；因此要区分片上校准功能与输出后处理。图 13 的频谱使用 32,768 点（PDF p.9）。

**功耗边界**：论文结论报告包括输入缓冲、参考生成、时钟、数字校准和 JESD204B 的总功耗约 **2.5 W**；其中数字核心约 1 W 已包含在内（PDF p.11）。不要把它与未计数字校准或接口的 ADC 核心功耗直接比较。

**已核范围**：检查摘要、Fig. 1、3、13–14 及相关正文，未逐项核验全部电路图、滤波器系数和测量条件。
<!-- 2026-12-10-DEEP-UPGRADE -->
## 全文深度拆解（2026-12-10 补充核验）

### 1. 核心痛点与方案定位
本文旨在解决宽带毫米波雷达、无线通信和仪器仪表应用中高采样率（6-GS/s）、高分辨率（12-bit）Time-Interleaved (TI) SAR ADC 面临的严重通道失配（增益、失调、采样相位/时偏）和电容负载带宽恶化问题。传统方案在面对多通道交织时，往往因非理想估计和滤波器长度限制而导致杂散恶化，或单纯依赖随机通道选择将 TI 杂散转化为噪声但未消除总体误差功率。

### 2. 数学模型与算法收敛机理
系统通过引入附加参考 ADC 辅助更新片上校正参数，每条支路约每 36,000 个时钟周期更新一次（PDF p. 4）。采用随机通道选择和数字校正共同处理失配，将交织杂散（TI-spurs）进行去相关化（decorrelation）或滤波校正。实测表明，在整个 3-GHz Nyquist 带宽内，输入 1 $\mathrm{V_{ppd}}$ 正弦信号时测得 SNDR 和 SFDR 分别为 50 dB 和 62.8 dBc（PDF p. 1）。其 FoMs 达到 143/141 dB（PDF p. 1）。

### 3. 电路结构与硬件开销
本文采用 18 条 12-bit、375-MS/s SAR ADC 支路交织，外加一条专用于校准的参考 ADC（共 19 路），系统总采样率达 6 GS/s（原文 Fig. 1、3，PDF pp. 2、4）。前端（FE）采用两级伪差分推挽输入缓冲器，结合分布式采样开关（隔离型 T-switch）与完全环路展开（fully loop-unrolled）比较器架构，以实现宽带宽和线性度，并抑制反冲噪声。片上配备数字校准引擎，可联合处理 CDAC 失配及通道间的增益、失调与采样相位（时偏）失配。

### 4. 工程实现边界与复现启示
片上（On-Chip）集成了 19 路 SAR ADC、前端推挽缓冲器、参考电压发生器、时钟分配、数字校准引擎以及 JESD204B SerDes（PDF pp. 1, 11）。输出经片上 JESD204B 发送至片外 FPGA 进行后处理（PDF p. 9）；功耗共计约 2.5 W，包含输入缓冲、基准、时钟、数字校准与 JESD204B 接口，其中数字核心约 1 W（PDF p. 11）。测量条件使用 1 $\mathrm{V_{ppd}}$ 输入信号，频谱分析基于 32,768 点（PDF p. 9）。

在 MATLAB/Python 行为级仿真或 T28 芯片设计中，可借鉴“随机通道选择 + 参考 ADC 辅助片上背景校准”的联合架构以抑制交织杂散；同时注意区分片上硬件校准（约每 36,000 周期更新一次）与片外 FPGA 接口后处理的边界。仿真与测试时需注意输入信号的平稳性和 Nyquist 带宽内的完整噪声与杂散评估。
