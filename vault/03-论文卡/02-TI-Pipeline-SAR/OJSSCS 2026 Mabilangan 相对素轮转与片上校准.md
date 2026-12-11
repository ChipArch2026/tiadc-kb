---
type: paper
status: 核心图文已读
created: 2026-12-01
updated: 2026-12-01
venue: IEEE Open Journal of the Solid-State Circuits Society
year: 2026
author: Raymond Mabilangan et al.
doi: 10.1109/OJSSCS.2026.3666164
architecture: 相对素轮转与 MAD 平均，片上时偏校准
channels: "8 + 1"
fs_gss: 1.1
resolution_bits: 10
process: 28 nm FDSOI
power_mw: 9.5
power_scope: 作者报告含核心ADC、参考电路、时钟和校准引擎；条件见原文

tags: [paper, ti-adc, ti-sar, timing-skew, on-chip]
venue_group: "Other_Preprint"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "交织时钟与时偏调节"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["交织时钟与时偏调节"]
mismatch_focus: ["timing_skew"]
paper_id: S004
---
# OJSSCS 2026 Mabilangan 相对素轮转与片上校准

[[08-TI-ADC校准入门与新增文献|← 校准阅读入口]] · [[TI-ADC 时偏校准方法对照 2026-12-01|方法对照]] · [IEEE 题录](https://ieeexplore.ieee.org/document/11398118)

**结构与方法**：论文采用 8+1 通道的相对素轮转（RPR）采样组织与平均绝对差（MAD）估计，配合片上后台时偏校准。Fig. 15 显示采样顺序与校准引擎；额外通道带来面积和调度代价，不能与无需额外支路的方法只按“通道数”比较（PDF p.8）。

**测量和口径**：28 nm FDSOI 原型，1.1 GS/s、524.2 MHz 输入，Fig. 19 的频谱抽取 127 倍；全关校准与 offset + skew 校准分别为 29.8/36.0 和 49.7/61.4 dB SNDR/SFDR。前后同时改变了多项校准状态，不应将全部改善都归给时偏校准（PDF p.10）。

论文报告总功耗 9.5 mW，其中校准引擎约占 17%；该功耗分解依原文 Fig. 17 与正文。文章讨论通过采样结构和随机化减轻增益失配，而非单独声明实现了完整的增益后台校准。

**已核范围**：检查摘要、Fig. 15、19–20 和相关正文；其他图表及 PVT 条件尚未逐一复核。相关已有基线：JSSC 2025 Gu 相邻自相关时偏校准。
<!-- 2026-12-10-DEEP-UPGRADE -->
## 全文深度拆解（2026-12-10 补充核验）

### 1. 核心痛点与方案定位
高采样率时间交织 ADC（TI-ADC）普遍受到通道间失配（特别是时偏 skew 误差）的严重制约，且随输入频率升高而急剧恶化。传统后台校准方案多依赖多步或复杂的统计估计，易导致残余时偏累积、收敛缓慢及带宽受限。本文旨在消除多步校准与残余时偏累积，实现直达奈奎斯特频率的高速、快速收敛全片上后台时偏校准。

### 2. 数学模型与算法收敛机理
本文核心基于相邻通道间的平均绝对差（MAD）估计来提取时偏误差。通过相对素轮转（RPR）采样组织，使 acting reference ADC 与其相邻通道进行相减与 MAD 平均运算（参见文中所述 MAD-Averaging 机制）。在数学上，利用差分信号的统计特性在全频段（直到奈奎斯特频率）无偏估计并调整对应通道的采样时刻，从而实现单步快速收敛。

### 3. 电路结构与硬件开销
本文采用 8+1 通道的相对素轮转（RPR）采样组织与平均绝对差（MAD）估计，配合全片上后台时偏校准。片上架构包括 8 个常规通道与 1 个参考通道，基于 10-bit 1.1-GS/s 的时间交织连续近似寄存器（TI-SAR ADC）。关键模块包含可变延迟线（VDL）用于时偏调节、片上差分采样开关、用于提取时偏的后台校准引擎及相关数字累加/平均逻辑。

### 4. 工程实现边界与复现启示
该原型芯片完整包含核心 TI-SAR ADC、参考通道、时钟与片上后台校准引擎，在 28-nm FDSOI 工艺下实现完全片上运行。功耗包含核心 ADC、参考电路、时钟和校准引擎（其中校准引擎约占总功耗 1.7mW / 17%）。测试输入支持接近奈奎斯特频率的高频信号，未对输入信号类型（如平稳性）施加苛刻限制，但也未单独声明实现完整的增益后台校准。

对 MATLAB/Python 行为级仿真及 28nm 电路设计的具体启发在于：采用相对素轮转（RPR）结合 MAD 平均可以有效绕过传统多通道交织的残余误差累积痛点；设计中应注意额外引入的参考通道（如 8+1 结构）在面积与调度上的代价，并合理分配校准引擎的功耗（约占 17%）以平衡硬件开销与校准精度。
