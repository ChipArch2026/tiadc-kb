---
type: paper
status: 核心图文已读
created: 2026-12-01
updated: 2026-12-01
venue: IEEE TCAS II
year: 2026
author: Fanshu Ye; Yechen Tian; Shuai Liu; Hao Xu; Na Yan
doi: 10.1109/TCSII.2025.3641796
architecture: 数字 FIR 时偏修正与 FPGA 校准引擎
channels: 8
fs_gss: 3.5
resolution_bits: 11
process: 28 nm CMOS
power_scope: ADC 原型与片外 FPGA 校准分开，算法功耗未并入ADC芯片功耗

tags: [paper, ti-adc, ti-sar, timing-skew, fpga]
venue_group: "TCAS_TMTT_OJSSCS"
arch_family: "ti_pipeline_sar"
signal_domain: "digital_or_theory"
primary_category: "数字校准与失配修正"
calib_mode: "foreground"
research_group: "清华_孙楠_揭路"
circuit_modules: ["数字校准与失配修正"]
mismatch_focus: ["timing_skew"]
paper_id: S001
---
# TCASII 2026 Ye 矩阵分解与FPGA时偏校准

[[08-TI-ADC校准入门与新增文献|← 校准阅读入口]] · [[TI-ADC 时偏校准方法对照 2026-12-01|方法对照]] · [IEEE 题录](https://ieeexplore.ieee.org/document/11284889)

**问题与方法**：用相邻通道样值差估计时偏，再用 FIR 微分和数字修正补偿；矩阵二进制分解降低系数估计开销，增量控制步长兼顾收敛与稳态误差。原文 Fig. 1–3、Eq. 3–18；PDF pp.2–3。其推导使用小时间误差和输入统计假设，不能概括为对任意信号均保证收敛。

**芯片与算法的边界**：作者使用已有 28 nm、8 路、3.5 GS/s、11 bit ADC 原型的数据，并在 **Kintex-7 FPGA** 上实现数字校准（PDF p.4 Fig. 7），不是将该引擎集成在 ADC 芯片中。原型设计见 [[TCASI 2025 Liu 3点5GSps ADC原型系统设计]]。矩阵系数估计采用移位与加法，不等于整个实现无需 DSP：Table II 仍列出 FPGA 的 DSP 资源。

**证据边界**：Fig. 5 的约 20 次迭代、1280 样本是特定 MATLAB 仿真条件下的收敛结果，不是所有输入的实测收敛时间。Fig. 8 给出 ADC 数据经处理后的频谱，分别为 169 MHz 与 1.74 GHz 输入，输出抽取 249 倍（PDF pp.4–5）。作者结论将窄带输入下的后台校准和宽带调制信号使用已知训练信号的前台校准区分开。

**已核范围**：核对摘要、方法、Fig. 1–2、5、7–8 及相关正文；未逐式复算、未复现 FPGA，也未核完全部图表。
<!-- 2026-12-10-DEEP-UPGRADE -->
## 全文深度拆解（2026-12-10 补充核验）

### 1. 核心痛点与方案定位
时间交织模数转换器（TI-ADC）由于模拟电路制造的固有局限，通道间存在失配（如失调、增益和时偏变化），其中时偏（time-skew）会导致输出频谱中出现交织寄生杂散（interleaving spurs）并恶化整体性能。传统的频域信号构造方法硬件开销随精度呈指数增长，多通道自适应滤波器组算法复杂度显著增加，而基于自相关的方法虽然降低了计算复杂度，但乘法运算仍是硬件成本的主要来源。本文提出一种全数字后台时偏校准技术，利用矩阵二进制分解显著降低计算复杂度，并通过增量自适应技术加速系数收敛。

### 2. 数学模型与算法收敛机理
时偏引起的交织误差通过一阶泰勒展开建模为加性误差项（additive error terms through first-order Taylor expansion），并由 FIR 微分器进行修正。系数估计过程利用矩阵二进制分解（matrix binary decomposition technique），使得估计过程仅需使用加法和位移操作（addition and bit-shift operations）。此外，结合了基于增量的自适应技术（increment-based adaption technique），通过动态检测估计的时偏误差增量来调整步长，实现在初始收敛时采用较大步长、接近稳态时进行更精细调整的自适应机制（如图 1 所示的自相关及自适应架构）。

### 3. 电路结构与硬件开销
本文基于一款采用 28-nm CMOS 工艺制造的 11-bit、3.5 GS/s、8 通道时间交织 SAR ADC 原型（8-channel time-interleaved SAR ADC fabricated in 28-nm CMOS）。模拟前端和采样时钟网络存在固有的采样时钟偏斜（sampling skew）以及等效于一阶传输函数中采样偏斜的带宽失配。系统利用有限冲激响应（FIR）微分器（FIR differentiators）在线路中进行数字补偿，同时整个数字后台校准和系数估计逻辑在 Xilinx Kintex-7 FPGA 上实现。

### 4. 工程实现边界与复现启示
校准算法和数字引擎部分在片外 Kintex-7 FPGA 上实现，而非完全集成在 ADC 芯片内部（原型设计基于已有的 28 nm 8 通道 3.5 GS/s 11-bit ADC 数据）。原文的理论推导和性能展示涵盖了低频及奈奎斯特频率下的 SFDR 和 SNDR 改善，并在特定仿真和实验条件下验证（如通过 FPGA 逻辑资源进行移位与加法运算替代复杂乘法）。数据输入和统计假设针对特定的平稳/窄带或训练信号场景，复现时需注意算法与 ADC 原型的数据接口与时序对齐。

在 MATLAB/Python 行为级仿真或 T28 芯片数字后端设计中，可采用矩阵二进制分解（Matrix Binary Decomposition）将复杂的乘法运算简化为纯粹的移位与加法操作，从而大幅降低硬件资源消耗。同时，引入增量自适应技术（Increment-based Adaption）动态调整步长，能够在初始收敛阶段实现大步长加速收敛，在稳态阶段保持极低的稳态误差。在实现中需合理权衡 FPGA 的 DSP 资源与逻辑资源配置。
