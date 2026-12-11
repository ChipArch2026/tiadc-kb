---
type: paper
status: 核心图文已核
created: 2026-12-01
updated: 2026-12-01
venue: IEEE TCAS II
year: 2025
author: Qitong Pu; Zhifei Lu; Xizhu Peng; He Tang; Boyuan Zhang
doi: 10.1109/TCSII.2025.3620351
architecture: 加窗自相关时偏估计与 FPGA 校正
channels: 4
fs_gss: 3
resolution_bits: 12
power_scope: 商用ADC芯片与FPGA分开；算法电路功耗为综合估计

tags: [paper, ti-adc, timing-skew, autocorrelation, fpga]
venue_group: "TCAS_TMTT_OJSSCS"
arch_family: "ti_pipeline_sar"
signal_domain: "digital_or_theory"
primary_category: "数字校准与失配修正"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["数字校准与失配修正"]
mismatch_focus: ["timing_skew"]
paper_id: S007
---
# TCASII 2025 Pu 加窗自相关与FPGA校准

[[08-TI-ADC校准入门与新增文献|← 校准阅读入口]] · [[TI-ADC 时偏校准方法对照 2026-12-01|方法对照]] · [IEEE 题录](https://ieeexplore.ieee.org/document/11201925)

**为什么补**：Ye 2026 将本论文列为相关时偏校准工作。作者用加窗处理有限样本自相关，并将算法部署于 FPGA，对接 12-bit、3-GS/s、四通道商用 ADC（PDF p.1 摘要）。

**证据边界**：原文既有算法仿真，也有商用 ADC 与 FPGA 的验证；不可把 FPGA 校准写成已集成进商用 ADC。文中给出的估计电路功耗和面积是综合结果，需要结合工艺、时钟和约束再作比较（PDF p.5）。

**已核范围**：核对摘要和 FPGA、综合结果相关文字；图表与输入频率、窗口和采样长度的对应关系仍需逐一视觉复核。相关：[[TCASII 2026 Ye 矩阵分解与FPGA时偏校准]]。
<!-- 2026-12-10-DEEP-UPGRADE -->
## 全文深度拆解（2026-12-10 补充核验）

### 1. 核心痛点与方案定位
本文针对时间交织模数转换器（TI-ADC）中由通道间时钟歪斜（Time Skew）引起的杂散与性能退化问题，指出了传统自相关校准算法在有限采样点下会引入显著估计误差、导致收敛速度缓慢以及计算复杂度高的痛点。为此，作者提出了一种基于加窗自相关（Windowed Autocorrelation）算法的背景校准技术，在仅略微增加硬件复杂度的同时，大幅提升了时偏测量的收敛速度与准确度。

### 2. 数学模型与算法收敛机理
设两通道 ADC 模型中第 2 通道存在时偏 $\Delta t$，输出为 $x_1[k]=x(2kT_s)$ 及 $x_2[k]=x(2kT_s+T_s+\Delta t)$（见式(1)）。自相关函数定义为 $R(\tau)=E[x(t)x(t+\tau)]=E[x_1[k]x_2[k]]$（式(3)），对应的相关差为 $\overline{D_{\Delta t}} = R(T_s+\Delta t) - R(T_s-\Delta t) = E[V[k]]$，其中 $V[k]=x_2[k](x_1[k]-x_1[k+1])$（式(4)）。针对单音输入 $x(A\sin(\omega t+\varphi))$（式(5)），传统算法因有限样本平均引入误差；引入加窗技术（Windowing Technique）后，可有效抑制有限样本导致的自相关估计误差（详见摘要及 II-B 节），从而通过 $\overline{D_{\Delta t}}$ 快速准确判断 $\Delta t$ 的极性与大小并实现高速收敛。

### 3. 电路结构与硬件开销
本文研究四通道（4-channel）12-bit 3-GS/s 时间交织模数转换器（TI-ADC），其片上模拟前端包含多通道采样与交织结构；数字校准模块则基于 Xilinx FPGA 硬件平台实现，利用自相关与加窗算法对时钟歪斜（Timing Skew）进行测量与补偿。

### 4. 工程实现边界与复现启示
本研究的算法仿真在 MATLAB 模型中完成，而硬件验证则通过将算法部署于 Xilinx FPGA 板卡，并将其作为校准模块外接至 12-bit 3-GS/s 4通道商用 ADC 芯片进行联合测量；严格划清了算法/FPGA数字处理与商用ADC芯片模拟前端的边界。测试输入通常涉及特定频段信号（如第一奈奎斯特区单音信号），且需满足平稳性及采样要求。功率范围包含商用 ADC 芯片与 FPGA 的功耗，其中算法电路功耗为综合估计结果。

在 MATLAB/Python 行为级复现时，应对有限样本下的自相关函数施加适当的窗函数（Windowing Technique）以抑制截断误差；在基于 FPGA 或 T28 等工艺进行数字后端电路设计时，应注意权衡加窗带来的微弱硬件开销与收敛速度提升之间的效益。实验表明校准后 SFDR 和 SNDR 显著提升（模拟仿真中 SFDR/SNDR 从 55.21dB/53.84dB 改善至 92.67dB/64.64dB，实测中 SFDR 提升 9.67dB）。
