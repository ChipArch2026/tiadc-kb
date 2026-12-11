---
type: paper
paper_id: TI065
title: "A 0.8-mW 5-bit 250-MS/s Time-Interleaved Asynchronous Digital Slope ADC"
authors:
  - Pieter J. A. Harpe
  - Cui Zhou
  - Kathleen Philips
  - Harmke de Groot
venue: JSSC
year: 2011
doi: 10.1109/JSSC.2011.2164031
status: 核心图文已读
architecture: "2-way TI asynchronous digital-slope ADC; 5-bit 125-MS/s per channel; 44-cell delay-line ramp"
channels: 2
fs_gss: 0.25
resolution_bits: 5
enob_bits: 4.6
process: "90 nm CMOS"
sndr_db: 27.8
sndr_conditions: "fin=121.9375 MHz, fs=250 MS/s; Fig. 18"
sfdr_db: null
power_mw: 0.8
power_scope: "Measured total includes clock divider and thermometer-to-Gray encoders; simulated block percentages are reported separately"

pdf_pages: "1-8; key circuit/measurement evidence on PDF pp.3-7 (print pp.2452-2456)"
tags: [ti-adc, time-interleaved, digital-slope, asynchronous, non-ti-sar, jssc]
venue_group: "JSSC"
arch_family: "single_channel_building_block"
signal_domain: "time"
primary_category: "时间域VTC/TDC与时量化"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["时间域VTC/TDC与时量化", "TI-ADC整机与交织组织"]
mismatch_focus: ["none_or_single_channel"]
---

# A 0.8-mW 5-bit 250-MS/s Time-Interleaved Asynchronous Digital Slope ADC

> [!abstract] 一句话结论
> 用**异步延迟链自身的状态**同时生成斜坡 DAC 电平和温度计码；连续时间比较器在输入与斜坡交叉时冻结延迟链。每路 125 MS/s、两路 0°/180° 交织成 250 MS/s。论文报告 90 nm CMOS、5 bit、ENOB 4.6 bit、总功耗 0.8 mW。它是低分辨率 TI-ADC 的数字斜坡方案，**不是 TI-SAR**。

> [!warning] 分类边界
> TI065 属于 TI-ADC 论文，但不属于 TI-SAR。阅读 SAR 主线时可用它比较“数字异步斜坡 + 电容 DAC + 单比较器”的极低功耗路线；不要把它归为 SAR 子 ADC，也不要将它与后续 SAR 论文连成技术继承关系。

## 论文入口与证据范围

- 正式条目：[[TI065 JSSC 2011 Harpe 250MSps Asynchronous Digital-Slope ADC#TI065|TI065]] · 结构与指标总表 · TI-ADC 原始80条待二次核验队列 2026-11-04
- JSSC, vol. 46, no. 11, Nov. 2011, pp. 2450–2457；DOI: 10.1109/JSSC.2011.2164031。
- 本卡核对原 PDF 全文文字及物理 pp.3–7 的关键架构、时序、电路、布局和测量原图。以下区分“原文报告”“原图可观察”和“阅读推断”；数字以论文原图标注和 Table II 为准。
- 关键原图裁片、PDF 物理页和 PDF-point bbox：原图来源索引。

## 架构：异步延迟链既是计数器，也是斜坡发生器

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

原文 Fig. 3–4（PDF p.3，印刷 p.2452）给出的单通道转换过程：

1. **采样**：时钟边沿把差分输入采样到电容阵列，节点记为 $V_a,V_b$。
2. **电平搬移**：通过可编程 $C_1$ 做电荷重分配，把双极性输入映射到单极性转换区间。
3. **异步斜坡**：采样时钟启动延迟链。各延迟单元逐个翻转，像 domino 一样传播；其输出同时推进温度计码，并经 $C_0$ 阵列产生差分阶梯斜坡。
4. **比较与冻结**：连续时间比较器检测斜坡与采样电平的交叉，输出 latch 信号冻结延迟链；冻结的位置就是与输入幅度对应的温度计码。
5. **数字输出**：温度计码经 thermometer-to-Gray 编码后输出。

**图上可观察到** Fig. 3 中一个比较器位于延迟链末端；每个 delay cell 对应电容耦合到 $V_a/V_b$ 两条斜坡线；$C_1$ 位于电平搬移支路。作者的要点是：斜坡台阶数与数字码来自同一条链，避免传统斜坡 ADC 在高速过采样时钟下反复执行“计数器—DAC—比较器”闭环。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### 理论边界与公式

原文 Eq. (4)（PDF p.3）给出理想上限：

$$f_s < \frac{1}{2^N\tau_u}$$

其中 $N$ 为分辨率，$\tau_u$ 为单个延迟单元的延迟。作者说明该估算忽略了 DAC、比较器和采样器等其他部件。延迟单元数随分辨率约按 $2^N$ 增长，因此该方案更适合低分辨率；论文指出每增加一位，最大采样率约减半。这是架构适用范围，不是对本芯片达到 GHz 的测量结果。

## 电路细节：电容阵列、delay cell 与比较器

### 采样与斜坡 DAC

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

PDF p.4（印刷 p.2453）给出：差分输入范围为 $\pm0.25$ V，5 bit 时

$$LSB=\frac{2V_{max}}{2^N}=16\text{ mV}$$

总采样电容 $C_s=2^N C_0+C_1+C_p=62$ fF；单位 DAC 电容 $C_0=0.5$ fF，名义 $C_1=8$ fF。$C_1$ 可编程为 6–10 fF，提供约 $\pm4$ LSB、半 LSB 步进的 offset/delay 校正范围。未用于搬移的部分仍接地，使总电容基本保持不变。论文的 Eq. (7) 估算采样热噪声为 0.37 mV$_{rms}$；Cadence 仿真的总热噪声为 0.45 mV$_{rms}$，作者称其比量化噪声低约 20 dB。满幅、119 MHz 输入的采样开关线性度是**仿真值** 39 dB，不是芯片测量。

### 延迟单元与连续时间比较器

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

PDF p.5（印刷 p.2454）显示：

- **Delay cell**：动态节点电容由连接晶体管和布线寄生形成；RESET 先把节点预置为低，前级 falling edge 经 DN 使节点翻转，产生斜坡的一阶台阶并触发下一级。论文实现 44 个单元，每级 110 ps；全链斜坡持续时间近 5 ns。单元尺寸含对应 DAC 电容为 $1.12\times22\ \mu m^2$。
- **单元失配**：晶体管级 Monte Carlo 仿真得到延迟相对失配标准差 2.6%；作者据 3$\sigma$ 小于约 0.1 LSB 判断该设计精度够用。它是仿真分析，不是硅上逐单元测量。
- **Comparator**：两级连续时间结构；前级由两个反相器构成，后级为交叉耦合反相器。转换后关断前置级、复位后级以减小记忆效应。仿真 latency 为 420 ps，约等于 4 个 delay cell；模拟输入噪声 0.19 mV$_{rms}$。Fig. 11 的 offset 均值 0.66 LSB、标准差 0.27 LSB，作者将均值归因于第二级迟滞。上述均为作者仿真结果。

## TI 组织与时钟

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 13 是 Gray encoder 输入的动态存储单元。论文用 31-bit register 暂存延迟链温度计码；Enable 拉低时，节点依靠寄生电容保持状态，以便编码和下一转换的延迟链复位并行。这是输出数字链路的低功耗实现，不是 ADC 比较器或采样核心。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

PDF p.6–7（印刷 pp.2455–2456）：两路 5-bit ADC 各以 125 MS/s 工作，相位为 0° 和 180°，交织后总采样率 250 MS/s。外部 250 MS/s master clock 经 ÷2，并在分频器后与原 master clock 后同步，以减小两路输出时钟的 skew。片上寄存器允许通过串行接口调 $C_1$，但它是可选的 offset/delay 校正接口，不代表测量时启用了校准。Fig. 15 标注两路 ADC 各约 80×150 μm、分频器 60×70 μm；正文给整 ADC 160×300 μm²，排除去耦与输出驱动。Fig. 16 展示单通道版图中的采样/时钟 buffer、可编程电平搬移、电容阵列、44-cell delay line、比较器、thermo-Gray encoder 和 5-bit register 的分区。图中布局尺寸是原文标注，不等价于完整芯片版图面积分摊。

## 实测结果与功耗边界

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

| 指标 | 论文数据 | 证据与边界 |
|---|---:|---|
| 工艺 / 面积 | 90 nm CMOS / 0.05 mm$^2$ | Table II；正文给 160 × 300 $\mu m^2$，不含去耦电容和输出驱动 |
| 供电 / 共模 / 差分输入范围 | 1.0 V / 0.5 V / 0.5 Vpp | Table II；输入范围为 differential peak-to-peak |
| 采样率 / 分辨率 | 250 MS/s / 5 bit | 两通道各125 MS/s；Fig. 12 |
| ENOB | 4.6 bit 低频；4.32 bit @ 121.9375 MHz | Fig. 19 / Fig. 18；$f_s=250$ MS/s |
| SNDR | 27.8 dB @ 121.9375 MHz | Fig. 18；近 Nyquist 单音 |
| 谐波 / offset spur | HD2 −37 dB；HD3 −34 dB；offset spur −38 dB | Fig. 18；论文没有另行给出独立 SFDR 数值，故 SFDR 留空 |
| INL / DNL | INL −0.18/+0.18 LSB；DNL −0.12/+0.14 LSB | Fig. 17 实测曲线标注 |
| 功耗 / FoM | 0.8 mW / 130 fJ/conv.-step | Table II；总功耗包含时钟分频器及 thermometer-to-Gray 编码器 |

作者称 ERBW 超过 Nyquist；随输入频率上升，ENOB 下降主要由三阶失真增加导致。测量时作者观察到 offset mismatch 很小，因此**关闭了** $C_1$ offset calibration。近 Nyquist FFT 没有可见的 skew/gain mismatch 谱线，但存在 −38 dB 的 offset spur；作者认为其对 5-bit 指标可忽略。这只描述本样片和论文测试条件，不代表该架构普遍无需失配控制。

功耗拆分需区分测量和仿真：0.8 mW 是论文报告的整机实测值；18% 时钟分频/clock buffers、8% delay line、11% DAC、55% comparator、8% Gray encoder 是作者基于仿真的估算。Comparator 占比较高，作者认为仍有优化空间。

## 创新、局限与对 TI-SAR 研究的价值

**作者实际贡献**：把传统斜坡 ADC 的同步高倍过采样计数器换成异步延迟链，并复用链状态形成模拟斜坡及温度计码；由此允许较慢比较器和较低速采样时钟触发高速转换。论文给出 2 通道、5-bit、250 MS/s 的硅验证。

**优势**：比较器数量少、逻辑路径简单、低功耗、采样电容仅 62 fF；延迟单元的系统性 PVT 延迟变化会同时改变模拟 ramp 和数字 thermometer code，作者认为因此不会直接破坏线性映射。offset 或静态 latency 的单点变化可用 $C_1$ 调整。

**局限**：分辨率增加会使延迟单元数量指数增长；连续时间比较器迟滞、器件失配和斜坡线性仍影响精度；单端比较器更敏感于供电和输入共模，动态变化可能引入噪声或失真。测量仅为 5 bit；论文没有报告独立 SFDR，也没有验证后台 skew 校准。面积还排除了去耦和输出驱动。

**与 TI-SAR 的关系（分析推断）**：它适合作为“极低功耗、低分辨率、异步斜坡”的对照基线，而不是 TI-SAR 的直接前驱。可与[[TI064 JSSC 2012 Ku 2.2GSps Time-Interleaved Subranging ADC]]作非SAR TI-ADC架构对照；二者都采用时间交织，但并无证据表明TI065直接演化为TI064或反之。可借鉴的验证问题是：多通道时钟相位误差、通道间 offset、延迟单元随机失配如何出现在 FFT 和 ENOB 曲线中；不能把该论文中“本样片未见明显 skew spur”外推成通用结论。论文参考文献 [5]–[6] 是先前斜坡 ADC，[7] 是异步 SAR，[8] 是异步 binary-search ADC；文中用作背景/比较，本文不将其升级成技术继承边。

## 复现路线

1. **MATLAB 行为模型**：建立 5-bit 差分输入、$C_1$ 双极性到单极性搬移、44 级异步步进、$C_0$ 电容 DAC、比较器 420 ps latency/迟滞、两路 0°/180° 时钟及 thermometer-to-Gray 编码；逐项注入 delay-cell mismatch、通道 offset 和 clock skew，复现 Fig. 17–19 类型的 INL/DNL、FFT、ENOB 曲线。
2. **Cadence 分块复现**：先单独验证 Fig. 8 delay cell 与动态节点保持、Fig. 10 continuous-time comparator，再连 44-cell chain 和 switched-capacitor array；核对 ramp 步进、比较器冻结时刻、reset 周期以及功耗组成。
3. **复现限制**：论文给了部分晶体管 W/L、单位电容和版图 pitch，但没有提供可直接运行的完整网表、完整器件模型或代工 PDK。换工艺时必须重新评估延迟、寄生和比较器 latency，不能把原文 110 ps/420 ps 当作跨工艺常数。

## 来源索引

18 个 300-dpi 原 PDF point-bbox 裁图都在本卡嵌入，并逐张与原 PDF 页面核对：原图来源索引。

## 相关入口

[[00-从这里开始|TI-ADC 文献库首页]] · [[TI065 JSSC 2011 Harpe 250MSps Asynchronous Digital-Slope ADC#TI065|TI065 正式总表记录]] · 结构与指标总表 · TI-ADC 调研进度与后续交接