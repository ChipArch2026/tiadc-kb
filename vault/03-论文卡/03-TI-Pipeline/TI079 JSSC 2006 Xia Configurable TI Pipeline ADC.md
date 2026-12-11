---
type: paper
paper_id: TI079
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2006
author: "Bo Xia; Alberto Valdes-Garcia; Edgar Sánchez-Sinencio"
doi: "10.1109/JSSC.2005.864131"

architecture: "Configurable 2-way time-interleaved pipeline ADC; flash and 2x flash-interpolation sub-ADCs"
channels: 2
fs_gss: 0.044
sample_rate_modes: "44 MS/s 802.11b; 11 MS/s Bluetooth"
resolution_bits: null
resolution_note: "Title says 10-bit; Fig.4 labels 8-bit at 44 MS/s and 11-bit at 11 MS/s. Preserve as a source discrepancy/mode distinction."
process: 0.25 um BiCMOS
sndr_db: null
sfdr_db: null
snr_modes_db: "60 dB @44 MS/s 802.11b; 64 dB @11 MS/s Bluetooth"
power_mw: 20.2
power_scope: "Reported ADC power: 20.2 mW 802.11b and 14.8 mW Bluetooth at 2.5 V; precise I/Q inclusion is not separately itemized."
calibration: "Online first-stage MDAC error calibration using an extra reference pipeline branch, once per millisecond; front-end S&H OpAmp sharing is the authors' timing-skew remedy, not a digital skew estimator."
tags: [paper, ti-adc, time-interleaving, pipeline, flash, calibration, non-sar]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["dac_or_interstage_nonlinearity"]
---

# TI079 · 可配置双模 2-way TI 流水线 ADC（JSSC 2006）

> [!info] 阅读范围与证据边界
> 原始 JSSC PDF 共 10 页，印刷页码 530–539；直接核对架构、校准、电路、测量与表格所在页面，并逐图查看 Fig.1–15、Table I–II。本文卡为核心图文分析，不是全版图复现。源 PDF SHA-256：`9f215a41945931313ce21c6541e969c8aeaba3bd32dafef44d0661facacce9ab`。17 张裁图从原 PDF 页面按 PDF-point bbox 渲染为 300 dpi；来源和 SHA 见 图源索引。

## 一句话结论

这篇论文把一个双模接收机里的 TI ADC 做成可配置流水线：802.11b 模式启用两条 22-MS/s pipeline 支路交织，达到 44 MS/s；Bluetooth 模式只开一条支路，以 11 MS/s 工作。它的 TI 失配处理分成两件事：共享前端 S&H 运放来处理作者所说的支路采样时偏问题；另外用第五条参考 pipeline 支路，对 I/Q 两路的第一阶 MDAC 轮流做在线数字误差校准。测得的是 SNR、DNL/INL 和功耗，文中没有给 SNDR 或 SFDR。

## 先区分三种证据

| 结论 | 证据类型 | 原文定位 |
|---|---|---|
| 44-MS/s WLAN 模式由两条 22-MS/s pipeline 支路交织；BT 模式只运行一条 11-MS/s 支路 | 作者陈述 | PDF p.3 Fig.4 及正文；印刷 p.532 |
| Fig.4 标注 WLAN 为 8 bit、BT 为 11 bit；论文题名却为 10 bit | 原文题名和图中文字并存，存在标称/模式口径差异 | PDF p.1 题名；p.3 Fig.4 |
| 4-bit 和 3-bit 阶段均含 0.5-bit 数字冗余；4-bit 级采用 2× flash interpolation | 作者陈述并由框图/比较器图支持 | PDF pp.4、7 Fig.6、11；印刷 pp.533、536 |
| 两个并行采样支路由一只运放交替服务 | 图中可见结构，作者说明用于解决 timing skew | PDF p.5 Fig.8 及正文；印刷 p.534 |
| 在线校准增加一条参考支路，I/Q 四个功能支路仍保持可用 | 作者陈述且与 Fig.7 的 5 支路图相符 | PDF pp.5–6 Fig.7 及正文；印刷 pp.534–535 |
| 测得 SNR 为 60/64 dB，功耗为 20.2/14.8 mW | 作者测量报告；SNR 不等于 SNDR | PDF pp.8–9 Fig.14、Table II；印刷 pp.537–538 |
| 由 2.5 V × Table II 的 8.1/5.9 mA 得 20.25/14.75 mW | 对表格数字做的乘法一致性检查 | PDF p.9 Table II；精确功耗以正文报告值为准 |

## 设计动机与系统规格

论文面向 802.11b/Bluetooth 双模 direct-conversion 接收机。Fig.1 把共享 RF 前端、I/Q 混频器、低通滤波器、可编程基带和 ADC 画在一起；设计目标是复用接收机硬件，同时让 ADC 在不同信号带宽和动态范围之间切换（PDF p.1 Fig.1）。

Table I 给出系统规格而非 ADC aperture-jitter 实测结果（PDF p.2）：

| 项目 | Bluetooth | IEEE 802.11b |
|---|---:|---:|
| 调制 / 数据率 | GFSK / 1 Mb/s | DBPSK、DQPSK、CCK / 1、2、5.5、11 Mb/s |
| ADC 采样率 | 11 MS/s | 44 MS/s |
| 信号带宽 | 550 kHz | 5.5 MHz |
| 输入差分摆幅 | 2 Vpp | 2 Vpp |
| 表列动态范围 | 66 dB | 46 dB |
| 表列 clock jitter | 14.1 ps | 1.7 ps |

作者用 MATLAB 和 SystemView 的非相干解调模型评估量化位数（Fig.2，PDF p.2），称 5-bit 量化对两个基带信号的 BER 已足够；这只是系统级量化仿真，不是芯片 ADC 只有 5 bit。正文又把 ADC 的动态范围目标设为 46 dB / 64 dB，而 Table I 的 Bluetooth 接收机动态范围是 66 dB。报告时分别保留，不把接收机范围、ADC 设计目标和测得 SNR 合并为一个数。

正文的动态范围预算为：

$$
DR_{ADC}=SNR_{DEM}+DR_{SIG}+DM
$$

其中 $SNR_{DEM}$ 是解调器所需信噪比，$DR_{SIG}$ 是 ADC 前的信号动态范围，$DM$ 是为输入变化预留的设计裕量。原文将该关系用于系统规格推导；BT 单步 AGC 使 ADC 看到的动态范围增大，802.11b 则通过 VGA 多步调节限制输入变化（PDF pp.1–2，Eq.(1) 附近正文）。

## 架构：每个工作模式怎么走

**Fig.4 可配置 pipeline 模式图**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.3 是一般 TI-ADC：多个低速 ADC 支路按相位采样，再由数字端复用/重组（PDF p.2）。Fig.4 给出本文配置（PDF p.3）：

- **802.11b / 44 MS/s**：每个 I 或 Q ADC 使用两条 22-MS/s pipeline 支路。图中前级依次为 4-bit flash 插值级、3-bit flash 级、4-bit flash 插值级；最末 3-bit flash 级以虚线标为 inactive。正文称可关闭该末级而保留所需 8-bit 分辨率。
- **Bluetooth / 11 MS/s**：每个 I 或 Q ADC 只启用一条支路，完整使用 4-bit、3-bit、4-bit 和末级 3-bit flash。
- **I/Q 与校准支路数**：Fig.7 画出 I/Q 四条功能 pipeline 支路，再加一条校准/参考支路。不要把图中 5 个 MSB block 读成五路并行输出 ADC。

图文里有一个值得保留的模式差异：Fig.4 用虚线表示 WLAN 最末 3-bit 级 inactive，正文说这是可选省电设置；但测量段明确说 60-dB SNR 是在“未关闭最后 3-bit pipeline stage”时取得（PDF p.8）。因此该关闭状态是作者提出的低功耗配置能力，不能直接记为 Fig.14/Table II 的测量条件。

## 逐图看机制与电路

### 接收机、量化和一般 TI 架构

**Fig.1 双模接收机框图**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.1 的可见信号链是天线/LNA 到正交混频、低通滤波、VGA，再进入可配置 ADC；RF 前端在 I/Q 两路间共享。图是整机定位图，不表示本文只实现了图中某个 ADC 核。

**Table I 双模规格**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Table I 把调制格式、数据率、BER、采样率、带宽、差分输入摆幅和系统 clock jitter 放在同一张系统规格表里。clock jitter 列是接收机规格输入，论文没有在这里报告芯片的实测采样抖动。

**Fig.2 量化误差对 BER 的系统级影响**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.2(a)/(b) 分别对应 Bluetooth 与 802.11b：曲线比较 3/4/5-bit 量化和无量化基线对 BER-SNR 的影响。作者从系统仿真得出 5-bit 量化已足够；这为后续多级 pipeline 留出冗余和动态范围，不应当作 ADC 硅片的输出位数。

**Fig.3 通用时间交织 ADC**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.3 可见 M 个子 ADC 以 $f_s/M$ 采样，经 MUX 合成 $f_s$ 输出；本文随后把这种并行度用于模式切换和功耗调节。

### 流水级数、MDAC 和功耗模型

**Fig.5 两级放大器 MDAC 模型**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.5 将 MDAC 表示为采样电容 $C_S$、两级放大器、级间补偿电容和负载 $C_L$。它是电流/建立时间分析模型，不是完整晶体管网表。

**Fig.6 不同 pipeline 组织的估算电流**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.6 横轴是目标采样频率，纵轴是估算电流；比较单支路/双支路/四支路和不同每级位数的方案。作者据 Eq.(2)–(4) 的 MDAC slewing/线性建立模型，认为本应用中双支路、3/4-bit 混合级的电流折中较好。曲线是系统级架构估算，不是 Table II 的实测功耗分解。

正文设置总采样周期 $T_S=1/f_S$，每支路的可用建立时间取决于交织路数 $M$；MDAC 的 slew 和线性 settling 分别受输出摆幅、二级电流、负载电容、反馈因子、放大器 GBW 和目标误差影响（PDF p.4，Eq.(2)–(4)）。论文提出的“3/4-bit”指每级输出位数中含 0.5-bit 冗余，不等于每级无冗余有效位数。

### 第一阶 MDAC 在线校准与共享 S&H

**Fig.7 在线数字校准支路**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.7 画出 I/Q 四个功能支路和一条额外 reference LSB pipeline。作者在各支路第一阶 MDAC 上轮流校准：被校支路的 MSB/第一阶 MDAC 暂时换到参考支路，校准误差按参考低位级作比较并存到数字逻辑；正常转换时数字端按第一阶输出对误差项修正。校准每 1 ms 轮转一次，作者称功耗开销可忽略，面积因额外支路增加约 20%（PDF pp.5–6）。

**Fig.8 共用运放的差分采样保持电路和时钟**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.8 中差分输入经开关和采样电容进入一个共享 OpAmp；两个 pipeline 输入电容组由 $φ_1$、$φ_2$ 交替接收采样，图下方时钟显示两个非同时的相位。作者用共享前端 S&H 运放来处理支路间 timing skew；这是采样结构的效果主张，不是一个数字 skew estimator/校准环路。论文同时讨论有限运放增益和未复位寄生 $C_{IN}$ 造成相邻样本相关，可能形成低通效应和非线性；作者称其对本应用的低通影响小，但非线性可能损害 SFDR（PDF pp.5、7）。

### OpAmp、MDAC 开关电容和 flash 子 ADC

**Fig.9 BiCMOS 运放与 CMFB**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.9 可见差分放大器级与共模反馈（CMFB）网络。作者描述其为两级 Miller 补偿 BiCMOS OpAmp：输入级用 pMOS，第二级采用 NPN，以提高跨导并降低输入电容；没有插入 emitter follower。仿真数据是 DC gain 77 dB、GBW 165 MHz、phase margin 67°，不是硅片测量（PDF p.7）。S&H 使用 continuous-time CMFB，MDAC 使用 switched-capacitor CMFB。

**Fig.10 MDAC 电容阵列与两个相位**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.10 左边把 pipeline stage 分成 sub-ADC、DAC、S&H 和 residue amplifier；右侧分开画 input sampling phase 与 residue detection/amplification phase，电容阵列由参考电压产生残差。作者说 MDAC 使用 thermometer control code，以避免 thermometer-to-binary encoder 的同步延迟；温度计阵列的 DNL 优于二进制阵列的统计结果属于论文分析，不是 Table II 单独对照测量。

**Fig.11 子 ADC 前置放大器/比较器及锁存时序**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.11 可见 4-bit 插值前端的双路径/2× interpolation 与 preamp、latch 的时钟关系。正文说明：普通 3-bit flash 使用 6 个 preamp 和 6 个 comparator；末级完整 3-bit flash 使用 7+7；4-bit 插值级用 8 个 preamp 驱动 14 个 comparator（PDF p.7）。

**Fig.12 preamp、低 offset 输入级、再生比较器和 SR latch**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.12 的电路分区标为 preamp、low-offset input stage、regenerative comparator 和 S-R latch。正文称 preamp 输入 nMOS 工作在 weak inversion 以降低 offset 和偏置电流，比较器采用双极器件以降低静态电流并满足速度，preamp 可减轻 kickback 对前级的影响（PDF pp.7–8）。器件尺寸和完整偏置表没有提供，不能从示意图反推版图级参数。

## 实测结果与指标口径

**Fig.13 接收机芯片照片**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.13 的标注区包括 I、Q ADC channel、calibration branch、digital circuitry、clock 和 shared RF front-end。正文给单个 time-interleaved pipeline ADC 面积 2.1 mm²；Table II 的 10.92 mm² 明确是 I/Q 两通道总面积且包含 pads，测量边界不同，不作直接替换。

**Fig.14 实测 SNR 随输入功率和采样率变化**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

测量采用 550-kHz BT 输入、5.5-MHz 802.11b 输入；文中 0-dB input power 对应 2.0-Vpp 正弦输入。Fig.14(a) 显示 SNR 随输入幅度变化，Fig.14(b) 显示 SNR 随采样率上升而下降。正文/Table II 报告 Bluetooth 11 MS/s 的 64 dB SNR、802.11b 44 MS/s 的 60 dB SNR（PDF p.8 Fig.14、p.9 Table II）。

**Fig.15 校准关闭/开启时 DNL 与 INL**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.15(a)/(b) 分别为 calibration off/on 的码域曲线；作者报告在 44 MS/s 下 peak DNL 由 1.34 降到 0.68 LSB，peak INL 由 1.14 降到 0.86 LSB。论文未在此给出 DNL/INL 的完整统计定义，因此将其保留为原表命名，不自行改成 ±峰值。

**Table II 实测性能汇总**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

| 指标 | Bluetooth | 802.11b | 证据/口径 |
|---|---:|---:|---|
| 采样率 | 11 MS/s | 44 MS/s | Table II, PDF p.9 |
| 信号带宽 | 550 kHz | 5.5 MHz | Table II, PDF p.9 |
| SNR | 64 dB | 60 dB | Table II；不是 SNDR |
| 电流 | 5.9 mA | 8.1 mA | Table II；2.5-V supply |
| 作者报告 ADC 功耗 | 14.8 mW | 20.2 mW | 正文 PDF p.8；与表电流×电压取整一致 |
| Peak DNL @44 MS/s, 校准前→后 | — | 1.34→0.68 LSB | Table II / Fig.15 |
| Peak INL @44 MS/s, 校准前→后 | — | 1.14→0.86 LSB | Table II / Fig.15 |
| 工艺 / 电源 | 0.25-µm BiCMOS / 2.5 V | 同左 | Table II |
| 面积 | — | — | 2.1 mm² per TI pipeline ADC（正文）；10.92 mm² for I+Q including pads（Table II） |

**未报告项**：没有可引用的 SNDR、SFDR、ENOB、FoM、温度点、采样 aperture jitter 实测值或独立的数字校准功耗。摘要/正文的 “dynamic range” 与 Table II 的 SNR 不等同于 SNDR/SFDR。20.2/14.8 mW 是论文报告的 ADC 功耗，但功耗行是否覆盖完整 I/Q 对、是否包括接收机其他基带电路，文中没有逐项分解，比较时需保留边界注记。

## 校准、前作和关系判定

- **明确的校准对象**：第一阶 MDAC 的误差项和支路匹配；Fig.7 的在线算法用额外参考 pipeline 轮换，不是每个 channel 的独立时偏估计器。校准周期约 1 ms，论文未给收敛曲线、残余误差或数字逻辑的单独功耗。
- **时偏处理**：作者把 timing skew 归于共享前端 S&H OpAmp 技术（PDF p.5，Ref.[12]），并在 Fig.8 给出共享运放/交替时钟电路；不能把它误标为 Fig.7 的背景 skew 校准。
- **会议稿线索**：Ref.[7] 是同作者、同题名的 ESSCIRC 2004 论文，pp.259–262。它是明显的会议前稿线索；当前本地未找到该会议 PDF，尚未对比正文、图和测量，所以只记书目关系候选，不建立已确认同设计边或另分论文编号。
- **方法先例**：Ref.[12] 明确被作者用于 shared-OpAmp S&H/timing-skew 说明，但该前作当前没有被确认成正式 TI-ADC TSV 内的论文卡；保留在笔记中，不擅自加到技术关系网。
- TI079 是 pipeline + flash/interpolation 架构，不是 SAR；不新建 SAR 结构卡，也不加入 TI-SAR 主结构 Canvas。该判断以 PDF p.3 Fig.4、pp.7–8 Fig.11–12 为据。

## 复现路线（候选，不代表已仿真）

### Cadence Virtuoso

1. 先搭一个差分共享运放 S&H：两组 pipeline 采样电容由互补非重叠相位交替采样，同一 OpAmp 输出接不同 MDAC 输入；测 $\phi_1/\phi_2$ 交接时的保持误差、记忆效应和两支路等效 aperture skew。
2. 搭两级 Miller BiCMOS 放大器模型，先用论文仿真指标做目标约束（77-dB DC gain、165-MHz GBW、67° PM），不要把这些值当实测；再验证 2.5-V 下 2-V differential swing 的 MDAC settling。
3. 建 3-bit flash、4-bit 2× interpolation 两种 sub-ADC 和 thermometer-coded MDAC；按论文的 0.5-bit redundancy、200-fF unit capacitor 与 0.25% 宏模型 mismatch 条件做灵敏度/Monte Carlo。0.25% 是论文 MATLAB 宏模型所需的匹配条件，不是论文给出的硅片实测统计分布。
4. 用 I/Q 四支路 + 第五 reference branch 建立轮换校准时序模型，确认任一第一阶 MDAC 被校时仍保留四条功能支路；测算额外面积和数字校正延迟。

### MATLAB / 系统级模型

- 分别建 802.11b 44-MS/s 和 Bluetooth 11-MS/s 交织时序，输入带宽取 5.5 MHz / 550 kHz，数字模式切换到两路 / 单路。
- 加入共享 OpAmp 的有限增益和未复位输入寄生电容状态，测试连续样本相关与 SFDR 退化；将此效应与独立通道 skew 区分。
- 按 Fig.7 实现参考支路轮换校准，检查 1-ms 更新时序、量化误差、误差存储和输出减法；这些实现细节仍需根据完整原文图/作者定义继续核对。
- 与论文对照时先看 SNR、DNL/INL 和 mode power；本文没有可用的 SNDR/SFDR 数据作直接验收目标。单音频率和幅度按文中测量 setup，FFT 点数/窗函数/抽取链未报告，必须作为复现记录单独写明。

## 仍需留意的未决项

1. 题名的 10-bit 与 Fig.4 的 8-bit/11-bit mode labels 如何对应，正文没有给统一输出码宽定义。
2. Fig.4 的 optional final-stage disable 与 60-dB WLAN 实测“未关闭末级”应分别记录。
3. Table I 的 Bluetooth 66-dB system dynamic range 与正文 64-dB ADC target/测得 64-dB SNR 口径不同。
4. Table II 的功耗是否涵盖完整 I/Q 对、单 ADC 面积 2.1 mm² 与 I/Q 含 pads 总面积 10.92 mm² 的层级边界需原文更细说明。
5. ESSCIRC 2004 前稿与本 JSSC 版本尚未直接比对；缺本地 PDF。

## 相关入口

- [[TI079 JSSC 2006 Xia Configurable TI Pipeline ADC#TI079|逐篇总表定位]] · TI-ADC 论文总表：结构与指标 · TI-ADC 总调研表与入门总结 · TI-ADC 原始80条待二次核验队列 2026-11-04
- [[TI076 JSSC 2007 Lee 15b 125MSps Shared SHA Pipeline ADC]]：共享前端采样的架构对照；相似性不代表继承关系。
- [[TI078 JSSC 2006 Gupta 1GSps 11b Scalable TI ADC]]：双采样主采样前端与软件 gain/offset 修正的对照。