---
type: paper
status: 核心图文已核
created: 2026-12-01
updated: 2026-12-01
venue: arXiv 预印本 v2
year: 2026
author: Jérémy Guichemerre et al.
architecture: 多通道失配频谱分析

tags: [paper, ti-adc, mismatch, spectrum, preprint]
venue_group: "Other_Preprint"
arch_family: "ti_sar"
signal_domain: "digital_or_theory"
primary_category: "数字校准与失配修正"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["数字校准与失配修正"]
mismatch_focus: ["timing_skew"]
paper_id: S012
---
# arXiv 2026 Guichemerre 交织失配频谱与良率

[[08-TI-ADC校准入门与新增文献|← 返回校准阅读入口]]

**文献**：*Spectral Impact of Mismatches in Interleaved ADCs*，[arXiv:2603.24338v2](https://arxiv.org/abs/2603.24338)，2026。

**为什么值得补**：从 offset、gain、skew 导致的频谱分量出发，讨论杂散统计分布，并给出与目标良率相关的校准步长示例（PDF p.1 摘要）。适合从系统规格反推误差预算。

**证据与边界**：预印本；当前只核对摘要和文献身份，尚未验证公式推导或将示例推广到其他失配分布、输入和系统。不要把统计模型结果当成芯片实测。

**接下来要查**：误差独立性与分布假设、总采样率及输入约定、确定性 spurs 与随机误差的区别、步长和良率之间的关系。先结合 [[TI-ADC 技术地图]] 建立基本失配模型。
<!-- 2026-12-10-DEEP-UPGRADE -->
## 全文深度拆解（2026-12-10 补充核验）

### 1. 核心痛点与方案定位
传统文献多依赖单一音调（Tone-based）近似或仅给出平均 SNDR 期望值，无法满足良率导向（Yield-oriented）的系统规格设计与统计框架需求。本文旨在解决多通道时间交织 ADC（TI-ADC）中失调（Offset）、增益（Gain）和定时偏斜（Timing Skew）三种核心失配对输出频谱影响的精确建模与良率预测痛点。

### 2. 数学模型与算法收敛机理
定义 $N$ 点序列的离散傅里叶变换（DFT）矩阵 $\mathbf{F}$ 及归一化公式 $\tilde{u}_k = \{\mathbf{F}\mathbf{u}\}_k = \frac{1}{N} \sum_{n=0}^{N-1} \mathrm{e}^{-2\pi j \frac{kn}{N}} u_n$（原文式 1）。对于零均值独立同分布（i.i.d.）真实高斯失配序列（方差 $\sigma^2$），其 DFT 结果 $\tilde{\mathbf{x}} = \mathbf{F}\mathbf{x}$ 的统计特性满足：当 $k=0, N/2$ 时为实高斯 $\mathcal{N}(0, \sigma^2/N)$，当 $k=1,\dots,N/2-1$ 时为圆对称复高斯 $\mathcal{CN}(0, \sigma^2/N)$（原文引理 1 式 13）。在此基础上，通过推导失调、增益与定时偏斜（考虑输入微分 $2\pi j f X(f)$，原文式 12）引起的杂散与副本功率的累积分布函数（CDF，如原文式 16-21）以及多杂散约束下的联合 CDF（原文式 22-24），建立了将生产良率与校准步长关联的解析框架。

### 3. 电路结构与硬件开销
本文针对多通道时间交织 ADC（Interleaved ADC，通道数 $N$），分析了由片上子 ADC 及并行迹保持/采样保持（T/H）级引起的失配。关键硬件模块与非理想性包括：各子 ADC 的固定或缓慢漂移的直流失调（Offset，含比较器及并行 T/H 级失配）、增益误差（Gain Mismatch，如 SAR 中的电容比率失配与布线损耗）以及采样时刻误差（Timing Skew）。文中的实用算例考察了一个 12 位、$N=16$ 通道、面向 RF 采样的交织 ADC 架构。

### 4. 工程实现边界与复现启示
本文属于理论建模与统计分析范畴，具体算法与校准步长可部署于数字校准逻辑或片外/FPGA/MATLAB 中。测试输入无特定盲区频率限制，但针对定时偏斜的最坏情况评估需考虑频带受限信号的最大导数（单音输入 $f_{\mathrm{sig}}$ 或最大带宽 $f_{\mathrm{max}}$）。功耗未在文中具体展开模块划分。

在 MATLAB/Python 行为级复现中，可利用失配序列的 DFT 线性变换及高斯近似（或均匀分布下的中心极限定理，在 $N \ge 16$ 时误差小于 1 dB）快速生成杂散/副本功率的 CDF 分布。对 T28 电路设计的具体启发在于：为满足 $-80\text{ dBFS}$ 失调杂散与 $-65\text{ dBc}$ 增益/偏斜副本限制（12位、16通道），校准步长需分别达到约半个 LSB、0.27% 和 $35\text{ fs}$。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. Complementary CDF (CCDF) of the squared magnitude of DFT entries for i.i.d. uniform sequences (various N) normalized to unit varianc*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 3. Offset calibration step size that ensures the strongest offset spur remains below a specified power limit with 99% probability in a *
