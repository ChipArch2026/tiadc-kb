---
type: paper
paper_id: TI078
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2006
author: "Sandeep K. Gupta; Michael A. Inerfield; Jingbo Wang"

architecture: 1-GS/s time-interleaved pipeline ADC; 4 physical Sub-ADCs with double sampling, 8 effective output phases
channels: 8
physical_subadcs: 4
resolution_bits: 11
process: 0.13 um dual-gate digital CMOS
sndr_db: 55
sfdr_db: 58.5
power_mw: 250
power_scope: "ADC core; includes reference buffers and clock generator; external software correction/readout boundary not specified"
calibration: "No phase-skew correction required by the proposed sampling architecture; measured gain and offset corrections were applied in software"
tags: [paper, ti-adc, time-interleaving, pipeline, double-sampling, sampling-network, non-sar]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "采样与自举开关"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["采样与自举开关"]
mismatch_focus: ["none_or_single_channel"]
---

# TI078 · 1-GS/s 11-bit scalable double-sampled TI pipeline ADC

> [!info] 阅读范围与证据边界
> IEEE JSSC, vol. 41, no. 12, Dec. 2006，印刷 pp.2650–2657；本地 PDF 共 8 页。正文与关键图表逐页核对，Fig.1–17、Table I 的裁片均从原 PDF 渲染后逐张回看。源 PDF SHA-256：e0a55081035dfff9b5c9c1232c16e8a21c661c5f81c70a941b37f0a9271d06dd。此卡属于核心图文分析，不是版图级复现。

## 一句话结论

作者用一个 1-GS/s Nyquist 采样开关先捕获输入，再以四个物理 Sub-ADC 的双采样网络形成八个等效输出相位。子采样时钟在主采样开关关闭期间切换，使这些子时钟的相位偏差不再改变输入的实际采样时刻；因此作者称无需做通道时偏校正。流水子 ADC 的增益和偏置仍要校正，而论文报告的测量数据是读出原始子 ADC 向量后在软件中完成这两项修正。

## 先分清三类证据

| 结论 | 证据性质 | 定位 |
|---|---|---|
| 使用 Nyquist 速率主采样开关、随后接子采样双采样 TI S/H；目标是免时偏校正且可扩展 | 作者明确陈述 | 摘要；PDF p.4 Fig.6–7 附近正文 |
| N=8，因而配置四个双采样 Sub-S/H 和四个物理 Sub-ADC | 作者明确陈述；图中也画出重复级 | PDF p.4 Fig.6–7 附近正文 |
| 1-GS/s 总速率由八个等效输出相位交织而成 | 根据 N=8 架构和总采样率解释 | PDF pp.3–4 Fig.4–7；不要误写成八个物理 ADC |
| 每个物理 Sub-ADC 以 125-MHz 时钟双采样，对应 250-MS/s 等效转换率 | 作者明确陈述 | PDF p.5，Sub-ADC implementation |
| 输入开关关闭后，子采样时钟边沿发生在保持区间内，所以子时钟偏斜不构成输入采样时刻误差 | 作者的工作原理说明；不是对所有时钟误差的普遍免疫保证 | PDF p.4 Fig.6–7 及正文 |
| Fig.13 的 INL 图与正文给出的约 ±2-LSB 描述不容易直接对应 | 原文文字与可见曲线存在读数口径疑点 | PDF p.6 Fig.13；PDF p.7 正文 |

## 设计动机与架构演进

论文面向 10GBASE-T 接收端，关注最高约 500-MHz 有效分辨率带宽。作者把采样开关非线性、量化/器件噪声和输入损耗后的信号谱一起讨论（Fig.1，PDF p.1）。这决定了设计重点不是只把子 ADC 的标称位数做高，还要让输入采样网络、交织时序和高频线性度一起满足带宽要求。

Fig.2 的常规结构用全速 S/H 隔离输入，但多个 Sub-ADC 会同时加载这一级；交织路数增加时，主 S/H 的负载随之增加。Fig.3 去掉全速 S/H、改为每个 Sub-ADC 配子采样 S/H，负载更容易扩展，但各子采样时钟之间的偏斜会直接改变采样时刻。作者提出 Fig.4 的缩短占空比子采样器：占空比小于 1/N，使任一时刻只有一路子采样器加载前级；其关断沿落在高速主采样时钟的 off 区间。Fig.5 显示 Fig.4 仍有 track-and-hold 输出形态，且不适合直接构成双采样网络，因此最终采用 Fig.6 的开关电容实现。

### Fig.6 的可见电路路径

原图左侧是带 bootstrap circuit 的主 SH 开关，受 1-GS/s Fs clock 控制。图中两组 Cping/Cpong 电容和 p1_s、p2_s、p1e、p2e 等相位开关实现交替采样；采样电荷送到运放的求和节点与双采样开关电容负载，随后驱动 3-stage pipeline Sub-ADC。虚线框标出第 1、第 i 和第 N/2 级的重复关系。这里仅按 Fig.6 的方框、开关和电容连线描述图面，不从示意图推断晶体管尺寸或版图实现。

Fig.7 给出 1-GS/s 主时钟、第一组 Sub-SH 时钟以及其余 Sub-SH 首级开关时钟。短脉冲的子采样开关只在限定窗口内加载前级。作者的解释是：主输入开关先关断，求和节点相位随后切换，子采样开关最后动作；因此子时钟边沿偏差主要发生在主采样器已经保持输入的区间。论文实测声称由这些子时钟偏斜产生的 spur 不显著，并据此说本架构不需要 phase-skew correction（PDF p.4）。

### 为什么使用双采样和高每级分辨率

每个物理 Sub-ADC 的 pipeline 有三段：前两级各解析 3.5 bit，末级 5-bit flash；Fig.8 图面把两级 residue stage 标成 4-bit stage/8× gain，并画出 4-bit flash 判决和数字 correction logic，正文则明确称前两级各解析 3.5 bit。应保留正文的有效解析度表述，不把图中的判决器标签误当成无冗余的净输出位数。

Fig.9 对比 3.5-bit、8× residue gain 和 2.5-bit、4× residue gain。作者指出在相同输入采样电容 C 下，前者反馈电容为 C/8、后者为 C/4；多解析一级可降低后级负载和 settling 要求。论文给出的估算是：11-bit ADC 中运放建立要求从 9 bit 降到 8 bit，带宽需求约降低 11%。代价是 flash 判决器功耗随位数快速上升，冗余/误差校正范围收窄后对运放 offset 和非理想因素更苛刻；作者认为本工艺下 3.5 bit/stage 是功耗折中点（PDF p.5 Fig.8–9）。

Fig.10 是 Sub-ADC 放大器晶体管级拓扑。图中可见差分输入 VIP/VIN、差分输出 VOP/VON、BiasP1/BiasP2、CMFB 和增益增强支路。正文说明其为两级 folded-cascode amplifier，首级 gain-boosted，并采用宽带补偿以兼顾相位裕度和高 UGF。论文未给出足以复刻器件尺寸和偏置的完整参数，因此该图可用于读拓扑，不能直接当成可投片网表。

## 校准与实测流程

论文区分了三件事：

1. **时偏**：作者称 Fig.6–7 的采样结构无需做子时钟相位偏差校正。论文没有展示一个时偏估计器，也没有报告残余 skew 的数值上限。
2. **增益和偏置**：测量段描述一个 DSP calibration engine；但实际测量中，Sub-ADC 原始数据被直接读出，八个有效向量分别在软件中减去均值并按 RMS 归一化，再按采样相位合并。不能据此写成“芯片内置数字后台 gain/offset 校准已实测”。
3. **校正前后结果**：Fig.11 是 5-MHz 输入。未校正约 41-dB SNDR、43-dB SFDR；软件增益/偏置校正后约 55-dB SNDR、58.5-dB SFDR（PDF pp.6–7 Fig.11 与测量正文）。

| 论文报告项 | 数值 | 条件/定位 |
|---|---:|---|
| 总采样率 / 分辨率 | 1 GS/s / 11 bit | Table I，PDF p.7 |
| 有效分辨率带宽 | 500 MHz | Table I，PDF p.7 |
| 峰值 SNR | 58.6 dB | Table I；Fig.14，PDF pp.6–7 |
| 峰值 SNDR | 55 dB（正文给 55.2 dB） | Table I 取整；低频峰值，Fig.14 |
| SFDR | 58.5 dB @ 5 MHz | Table I，PDF p.7 |
| 双音 IM3 | 53 dB @ 470 MHz；Fig.12 图注给 <−53 dB，图内标 53.1 dB | 两音输入 470/471 MHz，PDF p.6 Fig.12、p.7 Table I |
| DNL | 正文报告 ±0.7 LSB | PDF p.7 Fig.13 正文 |
| INL | 正文称约 ±2 LSB 量级 | 同一段正文；Fig.13 曲线视觉读数不完全吻合，见下方保留项 |
| ADC core power / area | 250 mW / 3.5 mm² | Table I；功耗和面积包含参考缓冲器、时钟发生器 |
| 工艺与电压 | 0.13-µm digital CMOS；core/I/O 1.2 V/2.5 V | Table I，PDF p.7 |
| FOM | 0.5 pJ/conversion-step | Table I，PDF p.7；不用于跨不同 ERBW/分辨率条件直接排名 |

Fig.14 显示 SNR 随输入频率缓慢下降，SNDR 低频约 55 dB，至 400 MHz 降至约 52 dB；作者将高频 SNDR 损失主要归因于交织开关电容网络中的残余电荷注入和 track-mode distortion。Fig.15 的 Signal/IMD 从 100 MHz 约 58 dB 下降到接近 500 MHz 的约 53 dB。Fig.16 给出的 5-MHz 输入动态范围约 60 dB。Fig.13 曲线可见 DNL 大致围绕零线，INL 有缓慢弯曲和高码端上升；原图呈现的纵向范围与正文“约 ±2 LSB”描述不易直接核对，因此这张卡不把曲线反算成新的精确 INL 指标。

### 功耗边界

Table I 的 250 mW 是 ADC core 功耗；正文明确说功耗和面积纳入可视作 ADC core 的电路，包括 reference buffers 和 clock generator。论文没有在该表拆分模拟、数字或各级 Sub-ADC 的功耗，也没有给出外部软件测量/校正环境是否计入，因此不延伸为“整套接收机功耗”或“含片外 DSP 的系统功耗”。

## 优点、代价与复现价值

**优点**
- 1-GS/s 主采样先确定输入采样时刻，再在保持期间轮流给多个低速支路取样；架构层面避免了独立输入采样器之间的 aperture skew 校正。
- 短占空比时钟限制同时加载主 sampler 的支路数，使输入采样器负载不随 N 成比例增长。
- Sub-ADC 用双采样提高物理电路的有效转换率；3.5-bit/stage 设计又降低 residue amplifier 的建立带宽和后级负载。

**代价与风险**
- 主采样开关、bootstrap、前置 source follower 和采样网络承担 1-GS/s 高线性度要求；作者指出刻意采用的关断顺序会增加 signal-dependent charge injection 和 track-mode distortion 风险。
- Fig.14–15 的高频 SNDR/IMD 下降，说明免除数字时偏校正不等于采样网络没有高频失真或所有时钟误差都不敏感。
- 双采样带来多相时钟、匹配和 gain/offset 校正需求；论文报告的 gain/offset 修正是在软件中完成，芯片上集成校准实现与功耗边界没有被测量结果证明。
- 250 mW 是含参考缓冲器和时钟发生器的 ADC core 功耗；没有细分功耗，不宜直接和边界不同的 TI-SAR 论文排功耗名次。

### MATLAB / 电路级复现路线

1. **先搭理想相位模型**：建立 1-GS/s 主采样序列，按 N=8 把样本映射到八个有效输出向量；再把它们映射到四个物理 Sub-ADC 的两个采样相位。每个 Sub-ADC 的物理时钟为 125 MHz、双采样等效 250 MS/s。
2. **建误差模型**：分别给八个有效向量加入 offset 和 gain mismatch，比较软件前后校正的 FFT；以论文 5-MHz 输入、约 41/43 dB 到 55/58.5 dB 作为定性校验锚点。论文未公开所有 mismatch 初值、采集长度和软件精确参数，不能期待逐位复现。
3. **正确建模时偏**：必须显式包含 1-GS/s 主采样保持窗口，以及 p/e/s 子时钟的相对位置。只对八路理想采样时刻加 skew 的普通 TI-ADC 模型会移除本文关键机制，因而不是本架构的公平模型。分别扫子时钟 skew 和主输入采样抖动，观测两者如何进入输出误差。
4. **再搭 pipeline 子 ADC**：按正文设置两级 3.5-bit residue stage（8×）和末级 5-bit flash，并对照 Fig.8 的 4-bit stage/flash 图面与数字校正块；对 Fig.9 的采样/反馈电容比例、后级负载及运放 settling 做参数扫描。
5. **电路验证重点**：在 Cadence 中先验证主采样开关的 bootstrap VGS、source follower 隔离、采样电容阵列切换、各相位非重叠和电荷注入。重点观察最高输入频率下的采样失真与保持期间子时钟偏差；原文 Fig.14–15 是高频线性度的检查锚点。论文缺少尺寸、偏置和版图寄生，不能据本文单独重建完整晶体管网表。

## 与其他文献的关系

- JSSC 参考文献 [10] 列出 S. Gupta、M. Choi、M. Inerfield、J. Wang 的 ISSCC 2006 论文 “A 1 GS/s 11b time-interleaved ADC in 0.13-µm CMOS,” pp.576–577。这是原文书目事实，提示存在会议版本；本地未取得该 ISSCC PDF，未能做逐图同设计比对，因此保留为“疑似会议前稿/同设计线索”，不新建独立论文 ID 或技术继承关系边。
- 与 [[TI076 JSSC 2007 Lee 15b 125MSps Shared SHA Pipeline ADC]] 可作架构对照：TI078 用全速主采样后分发保持样本；TI076 用共享 BP-SHA 交替服务两条 pipeline。这里只是机制对照，不表示引用或技术继承。

## 原图与逐图说明

原图来源、PDF 页、印刷页、裁剪 bbox 和 SHA-256 见 TI078 图源索引；所有裁片也有附件/TI078-JSSC2006/manifest.json。PDF 页码是本地 PDF 物理页，印刷页另行标出。

### 动机与架构演进

#### Fig.1 · 通信系统中的 ADC 误差频谱（PDF p.1，印刷 p.2650）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

图中把输入插损后的信号、量化/器件噪声和非线性误差随频率放在一起。它用于说明在接收带宽内，非线性会成为可见限制；曲线是设计动机示意，不是芯片测量结果。

#### Fig.2 · 常规全速 S/H 结构（PDF p.2，印刷 p.2651）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

一个 Fs 速率 S/H 把 Vin 保持给多个相位的 Sub-ADC；图中 N=4 示例显示跟踪期间有不止一路后级负载。扩展 N 会增加前级负载。

#### Fig.3 · 每个 Sub-ADC 独立 Sub-SH（PDF p.2，印刷 p.2651）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

各 Sub-SH 直接接输入并以相位错开的 Fs/N 时钟工作。结构去掉了共享高速 S/H，但不同采样相位的 skew 会转成通道间采样时刻差。

#### Fig.4 · 缩短占空比的可扩展子采样器概念（PDF p.3，印刷 p.2652）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

图面显示全速 SH switch 后分到各相位采样电容/缓冲器；下方时序展示 N=4。作者提出 duty cycle 小于 1/N，让主采样器任一时刻只被一路子采样器加载。

#### Fig.5 · Fig.4 的 track-and-hold 波形（PDF p.3，印刷 p.2652）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

上方波形在 T1 track 期间跟踪变化，T2 hold 期间保持。作者指出该输出形态不适合直接驱动所有后级 switched-capacitor / double-sampling 场景。

### 最终采样网络与时钟

#### Fig.6 · 提出的双采样 TI 结构（PDF p.4，印刷 p.2653）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

图中可见 bootstrapped 主采样开关、两组交替电容网络、运放求和节点、双采样负载与 pipeline Sub-ADC；虚线框表示随 N/2 扩展的重复级。这张图是结构分析的主要原图。

#### Fig.7 · Sub-SH 与 1-GS/s Fs 时序（PDF p.4，印刷 p.2653）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

时序图显示第一组 Sub-SH 时钟与其余 Sub-SH 首级开关脉冲。应结合 Fig.6 看各相位开关的开、关顺序；原图不提供可直接用于布局后仿真的完整时钟非理想规格。

### Pipeline Sub-ADC

#### Fig.8 · 11-bit pipeline Sub-ADC 框图（PDF p.5，印刷 p.2654）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

图中有两级 4-bit flash 判决、两级标为 4-bit stage/8× gain 的 residue 级、末级 5-bit flash 及 correction logic。正文把前两级的有效解析度称为 3.5 bit/stage，故图注和正文口径应并列保留。

#### Fig.9 · 3.5-bit 与 2.5-bit stage 的电容/负载比较（PDF p.5，印刷 p.2654）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

原图直接对比 C、C/8 与 C/4 反馈电容，以及 CL1 与后级等效负载。它支撑作者对电容匹配、建立带宽和每级解析位数折中的讨论；不代表整机功耗由此单独推算。

#### Fig.10 · Sub-ADC 放大器拓扑（PDF p.5，印刷 p.2654）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

可见全差分输入/输出、偏置标记、CMFB 和增益增强支路。结合正文识别为两级 folded-cascode、首级增益增强的放大器；器件尺寸和详细补偿值未在图中标出。

### 测量结果

#### Fig.11 · 5-MHz FFT：gain/offset correction 前后（PDF p.6，印刷 p.2655）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

上下两幅频谱一幅有较明显杂散、另一幅杂散较低。正文给出的校正前后指标为 SNDR/SFDR 约 41/43 dB 到 55/58.5 dB；增益/偏置修正由软件处理。

#### Fig.12 · 470/471-MHz 双音 FFT（PDF p.6，印刷 p.2655）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

图内标注 Signal/IM3=53.1 dB；图注写 IMD3 < −53 dB，Table I 汇总为 53 dB @470 MHz。这里按作者指标记录，不从频谱图重新估计更细数值。

#### Fig.13 · DNL 与 INL（PDF p.6，印刷 p.2655）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

上图 DNL 围绕 0 LSB，约在 ±0.7 LSB 内；下图 INL 曲线有明显缓变弯曲。正文称 INL 约 ±2 LSB，而图面纵向曲线呈明显正向偏移/端部抬升，二者口径需保留为待查，不能将视觉曲线反算替换正文值。

#### Fig.14 · SNR/SNDR 随输入频率变化（PDF p.6，印刷 p.2655）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

SNR 从约 58.5 dB 缓慢下降；SNDR 在低频约 55 dB，约 200 MHz 附近略高，随后降至 400 MHz 附近约 52 dB。作者将高频下降归因于采样网络的 charge injection 和 track-mode distortion。

#### Fig.15 · Signal/IMD 随双音最高频率变化（PDF p.6，印刷 p.2655）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

100 MHz 附近约 58 dB，输入频率上升后逐步下降至 500 MHz 附近约 53 dB。图中是频率趋势，不应外推到论文没有测量的更高频率。

#### Fig.16 · SNDR 随输入功率变化（PDF p.6，印刷 p.2655）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

曲线随输入功率增加进入量化/噪声受限线性段，接近满幅后达到约 55 dB 并快速压缩；正文将动态范围概括为约 60 dB。

#### Fig.17 · 芯片显微照片（PDF p.7，印刷 p.2656）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

标注区包括 “High Speed SH and 4 sub-SH” 与 “4 Sub-ADCs”。这与四个物理 Sub-ADC、四个双采样子采样网络的结构描述一致；版图面积以 Table I 的 3.5 mm² core 为准，不从照片边缘估算。

#### Table I · ADC 性能摘要（PDF p.7，印刷 p.2656）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

原表提供采样率、ERBW、位数、SNR/SNDR、SFDR、双音 IM3、core power/area、工艺、core/I/O 电压和 FOM。所有比较必须同时核对频率、ERBW、功耗边界与软件校正状态。

## 仍待核实

- ISSCC 2006 引用稿的原始 Digest PDF 尚未在本地找到，会议稿与 JSSC 版是否逐项同一设计、是否增加实现细节，未做视觉比对。
- INL 图形与正文 ±2-LSB 描述存在视觉/口径疑点；保留正文数据和疑点，不反推替代值。
- 测量数据采集长度、各向量 gain/offset mismatch 初值、软件校正完整参数、功耗模拟/数字分项、芯片内部 bootstrap 和放大器器件尺寸均未充分给出。
- 未建立技术继承关系、引用关系图边或 TI-SAR 结构卡；原始 PDF、OA 和网表保持只读。
