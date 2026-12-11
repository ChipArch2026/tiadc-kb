---
type: paper
status: 核心图文已核
created: 2026-12-01
updated: 2026-12-01
venue: IEEE TCAS II
year: 2022
author: Gabriele Bè et al.
architecture: 可配置 2 至 6 路 TI-SAR
channels: "2–6"
fs_gss: 0.9
resolution_bits: 12
process: 28 nm CMOS

tags: [paper, ti-adc, ti-sar, background-calibration]
venue_group: "TCAS_TMTT_OJSSCS"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "数字校准与失配修正"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["数字校准与失配修正"]
mismatch_focus: ["offset_mismatch", "gain_mismatch", "timing_skew"]
paper_id: S008
---
# TCASII 2022 Be 可配置交织与片上校准

[[08-TI-ADC校准入门与新增文献|← 返回校准阅读入口]]

**文献**：*A 900-MS/s SAR-Based Time-Interleaved ADC With a Fully Programmable Interleaving Factor and On-Chip Scalable Background Calibrations*，IEEE TCAS II 69(9)，3645–3649，2022；[DOI](https://doi.org/10.1109/TCSII.2022.3182217) · [作者机构的全文版本](https://re.public.polimi.it/handle/11311/1218501)。本地是作者接受稿，PDF p.1 为机构封面。

**为什么值得补**：虽然不新，但它以 28 nm、12 位标称分辨率 SAR 实现可配置 2–6 路交织，并讨论片上 offset、gain、timing skew 后台校准，适合研究路数扩展（PDF p.2 摘要）。

**证据与边界**：作者在摘要报告 900 MS/s 工作点；正文 p.3 说 CDAC 权重系数由片外正弦拟合估计，因此不能说所有校准环节均在片上闭环。p.6 写六通道时子 ADC 42.96 mW、校准 8 mW，且不含 buffer 和 LDO；摘要的功耗表述较简略，比较时应保留正文分项。未逐图复核。

**接下来要查**：比较任意路数的差分时偏检测、校正位置、更新速率和信号条件；与 JSSC 2025 Ricci 参考串扰与后台校准 对照参考网络和校准边界。
<!-- 2026-12-10-DEEP-UPGRADE -->
## 全文深度拆解（2026-12-10 补充核验）

### 1. 核心痛点与方案定位
本文解决了传统时间交织（TI）ADC在实现多标准无线接收机时难以在变采样率下保持高效能、且传统时间偏斜校准受限于2的幂次方（power-of-2）交织因子的痛点。传统相关性校准方法需要大量乘法器导致面积和功耗惩罚，而传统的差分时偏校准方法传统上仅适用于2的幂次方交织因子，限制了交织的可重构性。为此，本文提出了一种可完全编程交织因子（2至6路）的SAR型TI-ADC，并实现了片上offset、gain和timing skew后台校准（Abstract, Sec. I）。

### 2. 数学模型与算法收敛机理
失配校准与误差估计机制如下：1) 偏置（offset）和增益（gain）失配分别通过比较每个通道的均值和绝对值在数字域进行检测与消除，其中增益检测利用通道输出的绝对值，每个通道仅需单个乘法器（Sec. II-A）。2) 时钟偏斜（timing skew）校准基于相邻样本间平均绝对差（Mean Absolute Value Difference, MAD）与其时间距离的比例关系（Sec. III）。各子ADC并行独立地对其MAD相对于前一通道和后一通道进行迭代最小化，以估计并调整DTC的控制字，从而补偿时偏（Sec. III）。3) 如图4所示，失调、增益和时偏校准算法同时工作，其中前两者的收敛速度快于时偏校准，以避免不同控制环路之间的相互干扰（Sec. III）。

### 3. 电路结构与硬件开销
系统由多达6个异步SAR子ADC通道并行交织构成，采样率在2至6路下可配置（300-900 MS/s），每个通道采样率为150 MS/s（Sec. II-A, Fig. 1）。采用定制0.5-fF单位电容、单端采样电容约1 pF、具有13个冗余步骤的子2底数CDAC，并结合单调开关算法（Monotonic switching scheme）与异步逻辑以降低功耗（Sec. II-B）。时钟网络包含一个共享输入时钟缓冲器、各通道可编程相位发生器（含分频器、移位寄存器、多路复用器和带漏电流补偿的分离输出TSPC触发器）（Sec. II-C, Fig. 2），以及用于调节采样边沿的数模转换器（DTC，通过控制作为反相器可编程负载的精细和粗调电容组实现，分辨率约25 fs，总延迟范围±12.8 ps）（Sec. III, Fig. 3）。

### 4. 工程实现边界与复现启示
CDAC电容权重的估计采用片外正弦拟合（off-line sine fitting），然后在启动时加载到片上，用于样本校正；而offset、gain及timing skew的后台校准则完全在片上进行（Sec. II-A, II-B）。六通道模式下的总功耗为42.96 mW（子ADC）加8 mW（校准逻辑），不含外部buffer和LDO（Sec. IV, Fig. 10）。测试输入采用单音信号（如40 MHz及427.5 MHz等），未提及对输入平稳性的特殊超常规限制，但高频性能受限于输入键合线的感抗及无片上输入缓冲器带来的振铃效应（Sec. IV, Fig. 6, 7）。

在MATLAB/Python行为级仿真或T28电路设计中，可采用基于均值绝对差（MAD）的差分时偏估计方法，以实现不限于2的幂次方的任意通道数可扩展后台时偏校准（Sec. III）。同时，设计时需注意通道间通过电源和参考电压网络的串扰以及输入引线键合感抗对高频SNR/SFDR的限制，合理分配异步SAR逻辑、比较器和DTC/相位发生器的功耗比例（Sec. IV）。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Figure 1. Block diagram of the presented TI-ADC and SAR slice details.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Figure 2. Schematic of the programmable phase generator and details of the resampling TSPC flip-flops with leakage compensation.*
