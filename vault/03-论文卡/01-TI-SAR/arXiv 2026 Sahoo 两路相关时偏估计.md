---
type: paper
status: 核心图文已核
created: 2026-12-01
updated: 2026-12-01
venue: arXiv 预印本 v1
year: 2026
author: Bibhu Datta Sahoo; Gabriele Manganaro
architecture: 两路交织 ADC 时偏估计
channels: 2

tags: [paper, ti-adc, timing-skew, preprint]
venue_group: "Other_Preprint"
arch_family: "ti_sar"
signal_domain: "digital_or_theory"
primary_category: "数字校准与失配修正"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["数字校准与失配修正"]
mismatch_focus: ["timing_skew"]
paper_id: S011
---
# arXiv 2026 Sahoo 两路相关时偏估计

[[08-TI-ADC校准入门与新增文献|← 返回校准阅读入口]]

**文献**：*Timing Skew Estimation of Time-Interleaved ADC based on Inter-Channel Correlations without Computing Derivative of Input Signal*，[arXiv:2610.25974v1](https://arxiv.org/abs/2610.25974)，2026。

**为什么值得补**：分析两通道的相邻互相关，用于与既有相关类时偏算法比较；摘要分别讨论正弦及特定宽平稳输入。

**证据与边界**：这是预印本，摘要报告的是模型与仿真验证，不能当成流片实测或已证实适用于任意输入（PDF p.1）。无需计算输入导数不代表无硬件代价；论文第 V 节还讨论 Hilbert 变换（PDF p.6 起），需核实适用条件和代价。未逐图精读。

**接下来要查**：低频和接近 Nyquist 的退化、输入频谱假设、有限样本及滤波器长度；与 JSSC 2025 Gu 相邻自相关时偏校准 做同输入、同数据长度比较。
<!-- 2026-12-10-DEEP-UPGRADE -->
## 全文深度拆解（2026-12-10 补充核验）

### 1. 核心痛点与方案定位
时间交织模数转换器（TI-ADC）中通道间微小的时钟偏斜（Timing Skew）在高频输入下会引入严重的杂散、镜像分量及 SNDR/SFDR 恶化，对于多载波 OFDM 和高阶 QAM 系统还会导致严重的载波间干扰（ICI）与比特误码率上升。传统的后台时偏估计方法严重依赖于计算输入信号导数的资源密集型 FIR 微分滤波器（例如接近 Nyquist 频率时需要 28 阶以上 FIR 滤波器），这极大地限制了输入信号带宽并增加了硬件功耗。本文提出了一种无需计算输入信号导数的创新后台时偏估计算法，分别针对正弦波输入和宽平稳（WSS）输入（带通滤波宽带噪声、OFDM 信号）推导出了闭式时偏表达式。

### 2. 数学模型与算法收敛机理
对于正弦输入，采样信号建模为 $y_k[n] = s_k[n] - \delta t_k \omega_0 c_k[n]$，其中零阶互相关为 $R_{ij} = \frac{A^2}{2}\cos(\omega_0 \tau_{ij}) + \frac{A^2}{2}\omega_0(\delta t_i - \delta t_j)\sin(\omega_0 \tau_{ij})$（式 9）。通过归一化相关量 $x_1 = R_{01}/R_{00}$ 与 $x_2 = R_{10}/R_{00}$，利用三角恒等式与小角度近似，推导出相对时偏的闭式解为 $\frac{\Delta}{T_S} = - \frac{x_1 - x_2}{2 \sqrt{1 - \left(\frac{x_1 + x_2}{2}\right)^2}} \cdot \left[ \cos^{-1} \left(\frac{x_1 + x_2}{2}\right) \right]^{-1}$（式 25）。对于宽平稳（WSS）带通信号（如中心频率 $f_c$、带宽 $B$ 的 OFDM），自相关函数表达为 $R_x(\tau) = R_L(\tau)\cos(2\pi f_c \tau)$（式 38），在 $B \ll f_c$ 条件下结合 Bedrosian 定理和希尔伯特变换，可绕过高阶导数计算直接从包络与载波相位差中估计时偏。

### 3. 电路结构与硬件开销
本文聚焦于两通道（$M=2$）TI-ADC系统，通道采样率为 $f_s/2$，总体采样率为 $f_s$（如仿真采用 $f_s = 1\text{ GSPS}$、12-bit量化器、$\pm 1\text{ V}$ 全量程）。核心硬件结构包含多路并行交织采样保持/ADC通道、用于数字后台校准的累加乘法器（用于计算 $R_{00}$、$R_{01}$、$R_{10}$ 相关量），以及避免了传统复杂高阶微分滤波器（如需要 28 阶以上的 FIR 微分器）的无导数估计硬件。通过分层、分治策略（Hierarchical, divide-and-conquer approach），该架构也可推广至 $M=2^k$（如 4 或 8 通道）的多通道 TI-ADC 系统。

### 4. 工程实现边界与复现启示
本方案属于数字后台校准（Background Calibration），全部时偏估算与校正逻辑可在片上数字信号处理器（DSP）或 FPGA/ASIC 后台实现。测试输入需满足特定频段或平稳性要求：对于正弦波输入，其频率必须严格保持在 Nyquist 带宽的 10% 到 90% 之间（$0.1(f_s/2) < f_{in} < 0.9(f_s/2)$），以避免低频量化噪声底淹没时偏杂散或高频时小角度近似失效；对于宽平稳（WSS）带通/OFDM 信号，需满足窄带包络假设（$B \ll f_c$）以应用 Bedrosian 定理。系统功耗主要取决于相关器（乘法累加单元）以及数字校准滤波器的开销。

在 MATLAB/Python 行为级复现时，可通过计算相邻通道互相关 $R_{01}$、$R_{10}$ 及单通道自相关 $R_{00}$，利用公式直接解算出相对时偏 $\Delta/T_S$，无需实现复杂的 Parks-McClellan 微分器。在 T28 或更先进工艺的 ADC 数字后端设计中，该算法大幅降低了高频采样下的硬件乘法器与 FIR 面积开销，但需注意在低频段（$<0.1 f_{Nyq}$）和接近 Nyquist 边界（$>0.9 f_{Nyq}$）时估计误差会急剧增大，工程上应配合输入信号活性检测与自适应频段切换机制。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1: (a) Time-interleaved ADC with M channels and (b) its timing relationship.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 4: Non-uniform sampling timing mismatch diagram with adjusted intervals.*
