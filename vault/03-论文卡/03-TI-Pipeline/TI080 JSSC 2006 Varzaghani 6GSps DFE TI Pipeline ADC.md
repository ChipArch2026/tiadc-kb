---
type: paper
paper_id: TI080
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2006
author: "Aida Varzaghani; Chih-Kong Ken Yang"
doi: "10.1109/JSSC.2006.870911"

architecture: "10-way TI closed-loop 1.5-bit/stage pipeline ADC with embedded adjustable single-tap multi-level DFE; stage-output ISI subtraction and code-overlap correction"
channels: 10
fs_gss: 6
sample_rate_per_channel_msps: 600
resolution_bits: 4
resolution_note: "Title/conclusion: 4-bit; Table II: >4-bit resolution; body: 3.4 ENOB. Different definitions retained."
process: 0.18 um CMOS
sndr_db: 22.5
sfdr_db: null
snr_modes_db: "Low-frequency SNDR 18.1 dB before and 22.5 dB after reference calibration; DFE coefficient set to zero during ADC calibration."
power_mw: 780
power_scope: "Total power reported for the ADC with embedded DFE at 1.8 V; DFE adds 3% per authors. Per-block and support-circuit boundary not itemized."
calibration: "Digital reference tuning per pipeline stage and interleaved path maximizes SNDR and corrects path gain mismatch; DFE is disabled during ADC reference calibration. DLL plus digital calibration/redundancy reduces static phase-position errors to ±2.3 ps. Digital error correction is processed off-chip."
tags: [paper, ti-adc, time-interleaving, pipeline, dfe, serial-link, non-sar]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "FFE/DFE与接收均衡"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["FFE/DFE与接收均衡"]
mismatch_focus: ["dac_or_interstage_nonlinearity"]
---

# TI080 · 6 GS/s 多电平 DFE 嵌入式 TI 流水线 ADC（JSSC 2006）

> [!info] 阅读范围与证据边界
> 本卡直接核对本地原始 JSSC PDF 的物理 pp.1–10（印刷 pp.935–944），逐页查看 Figs.1–17、Tables I–II，并核对关键方程与引用。卡片属于**核心图文已读**，不是晶体管尺寸、版图或完整硅后复现。原 PDF SHA-256：`c73231bee68d0bf420ecaf29c48576e4de829923c2816e6878d30237105e803b`。19 张 300-dpi 原页裁图的 PDF-point bbox、页码和 SHA-256 见 原图来源索引及本目录 `附件/TI080-JSSC2006/manifest.json`。

## 一句话结论

这篇工作把一个 4-bit、6-GS/s 低分辨率 ADC 与单抽头多电平 DFE 合在一起，采用 10 路、每路 600-MS/s 的闭环 1.5-bit/stage Pipeline。每级在流水输出端分步减去由前一符号决定的部分 ISI；1.5-bit 级间重叠和数字纠错容忍剩余误差。这样把 DFE 反馈窗口从约一个符号周期扩展到接近 1 ns。这里的“数字纠错”原型实现是片外低速处理；片上存 200 个样本供后续分析。

## 先把论文实际报告的内容分开

| 项目 | 原文值 | 证据 / 边界 |
|---|---|---|
| 标称分辨率 | 4 bit | 题名、摘要、结论；Table II 写 `>4 bits`，正文另报 3.4 ENOB，三种指标含义不同，不能合并成“实测 4 ENOB”。 |
| 交织和采样率 | 10 路 × 600 MS/s = 6 GS/s | 摘要、Fig.4、Fig.13、Table II；每路相位相差 36°，相邻路径采样时刻约 167 ps。 |
| 低频 SNDR | 校准前 18.1 dB，校准后 22.5 dB | Table II；6 GS/s，差分输入 400 mVpp，测量 DFE tap 设为 0。 |
| 输入带宽 | 实测 −3 dB 带宽 2.2 GHz | 作者归因于封装损耗；基于输入电容的模拟带宽估算约 6 GHz，不是同一实测值。 |
| 有效分辨率带宽 | 1.1 GHz | 正文称包含抖动、封装损耗与采样带宽影响，且 DFE tap=0。 |
| DFE 可调范围 | 0–0.25，6-bit 数字可编程 | Table II、Fig.11–12；作者分析剩余 ISI 需满足 `α < 0.25`。 |
| 面积 / 功耗 | 1.8 × 1.6 mm²；780 mW @ 1.8 V | Fig.17、Table II 与正文；作者说 DFE 功耗代价约 3%。功耗表没有逐项列出时钟、存储器及其他支持电路边界。 |
| SFDR | 未报告 | 全文及 Table II 没有独立 SFDR 数值。 |

### 作者主张、图中可见事实和我的解释

- **作者主张（摘要、PDF p.1）**：在 6-GS/s 多电平接收机中，将 DFE 的 ISI 分段放在流水级输出扣除，可把反馈延迟要求放宽 6 倍；1.5-bit 级的码重叠加数字纠错处理剩余 ISI。
- **图中可见事实（Fig.13，PDF p.8）**：图示多行并行的 pipeline，每行含 Stage 1–4 和末级量化块；各级间通过 DAC/参考支路形成反馈，左侧有 DLL 和数字调节存储，右侧有片上数据存储后送到片外校准与数字纠错。Fig.13 是系统框图，不给完整晶体管级实现或数字校正逻辑。
- **我的解释**：这是“用 Pipeline 的级间时间重叠实现模拟 DFE、用冗余码留出误差容限”的协同架构。其贡献重点是高速链路 ADC 的 DFE 时序预算，不是新的 TI-SAR 量化器，也没有在这颗芯片上证明完整的片上数字纠错闭环。

## 设计动机和理论关系

多电平（如 4-PAM）降低单位数据率下的 Nyquist 频率，但信道残余 ISI 会改变 ADC 的判决边界。普通单抽头 DFE 要在一个符号时间内完成前一符号判决、权重转换和减法；多 bit 接收机还需要把前一符号码变成模拟反馈量。论文因此把一个符号的 ISI 写成多个加权部分，并分散到 Pipeline 各级。

二进制 DFE 的基准关系为（Eq.1，PDF p.2）：

$$\hat{Y}(n)=Y(n)-\alpha\hat{Y}(n-1)$$

在 Pipeline 中，先前决定可拆成多级输出码的加权和，ISI 也可按同一权重拆分（Eq.5，PDF p.4）：

$$\operatorname{ISI}(\hat{Y}(n-1))=\alpha\hat{Y}(n-1)=\alpha\,\frac{2^{M-1}D_{M-1}+\cdots+2D_1+D_0}{2^M}V_{ref}$$

Fig.5 把部分 ISI 放在每级比较器输入端扣除，标出的反馈预算约为 167 ps；Fig.6 改为在每级量化输出后扣除，允许预算更长。正文 Eq.7 的上界为“半个 600-MHz 路径周期 + 一个 6-GS/s 符号周期”，代入约 833 ps + 167 ps = 1 ns；Fig.6 图中标 1 ns，图注则称 833 ps，结论也称 1 ns。**保留这几处不同口径**，不替作者把它们强行改写成单一精确延迟。作者称这相对 167-ps 符号时间放宽约 6 倍。

扣除之后仍会有残余 ISI。作者把它视作每级的等效比较器偏移；随着 residue 增益传播，偏移会增长并可能改变 ADC 判决。1.5-bit/stage 的重叠判决区允许 residue 暂时越过名义范围，再由数字纠错选择正确码。作者要求剩余 ISI 落在约 `±Vref/4` 内，因此给出（Eq.11，PDF p.5）：

$$\alpha V_{ref}<\frac{V_{ref}}{4}\quad\Rightarrow\quad\alpha<0.25$$

该式是论文对两抽头信道模型及冗余范围的设计条件，不代表所有信道或任意 tap 系数均可纠正。

## 原图逐项分析

### Fig.1–2：链路调制和均衡器位置

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.1（PDF p.2，印刷 p.936）把 Binary 与 4-PAM 眼图高度及 10-inch FR-4 背板频响并列。图上在 3 GHz 与 6 GHz Nyquist 点标注约 19 dB 信道损耗差；这是采用 4-PAM 的系统动机，不是本文 ADC 的硅测量结果。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.2（PDF p.2）把发射均衡、信道、接收均衡和 DFE 放在收发链路中；接收 DFE 的反馈环路解释了为什么前一符号的判决必须及时回到当前采样。

### Table I、Fig.3–6：反馈延迟如何被 Pipeline 放宽

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Table I（PDF p.3，印刷 p.937）汇总当时多 Gb/s 接收机的 DFE 方案，只是相关工作背景，不能据此称本设计继承了某一列出的具体电路。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.3（PDF p.3）比较 Binary 与多电平 DFE 反馈链。多电平方案要依赖多位决定及相应反馈转换，形成更紧的闭环时序。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.4（PDF p.3）只画相邻路径示意：输入在相移时钟下交替送入不同 Pipeline。作者说明实际是 10 路、每路 600 MHz；相邻相位差 36°，即约 167 ps。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.5（PDF p.4，印刷 p.938）在流水级输入处扣除部分 ISI。图中比较器需要在一个符号时间量级内完成这一步，图注给出 167 ps 反馈延迟要求。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.6（PDF p.4）把 ISI 减法移动到流水级输出端，图示可用窗口约 1 ns，图注写 833 ps。级间 DAC/减法不再挤在当前采样的同一个短时间窗内，这是本文的主要时序创新。

### Fig.7–9：剩余 ISI 如何被冗余判决吸收

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.7（PDF p.5，印刷 p.939）画出 ISI 作为输入偏移进入 Pipeline，并沿 residue 级传播为等效比较器偏移；第三幅转移特性显示正、负 ISI 会让阈值移动并引入判决错码。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.8（PDF p.6，印刷 p.940）说明各级虽已扣掉部分 tap，仍会留下随级间增益变化的残差。作者将 1.5-bit pipeline 下的剩余偏移限制在冗余可覆盖范围内。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.9（PDF p.6）显示 1.5-bit 级有重叠判决区，数字纠错后理想 ADC 转移特性可保持；这是对 residual ISI 的容错机制，不能理解为模拟误差本身被完全消除。

### Fig.10–13：采样、MDAC/比较器、DFE 电容和参考驱动

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.10（PDF p.7，印刷 p.941）是单端示意、不是差分完整电路图。图示 CK1/CK1d/CK2 交错工作：CK1 采样时，输入采样电容与放大器断开以减小其寄生负载；两只比较器对 `±Vref/4` 作粗判，保持相根据 `D1/D0` 选择 `−Vref、0、+Vref` 形成 residue。正文给出每级采样电容 70 fF、单路输入电容 170 fF（两只约 15-fF 比较器输入加两只 70-fF 采样电容）；无独立输入 S/H，首级比较器直接采输入。作者报告输入采样带宽 2.2 GHz，仿真只计输入电容时约 6 GHz。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.11（PDF p.7）在每级增加 `C_DFE` 电容；前一交织路径的数据选择 `+Vref,DFE / 0 / −Vref,DFE` 的电荷，作为部分 ISI 校正注入级间。图中能确认的是电容、开关和数据控制关系；论文图没有给各器件尺寸或完整版图寄生。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.12（PDF p.7）展示 DFE 参考调整和缓冲：上方是 6-bit 数字控制的电流分配网络，下方包括电流镜和 Class-AB buffer。作者指出共享偏置/参考网络经开关会带来电荷注入变化和电容耦合，Class-AB 缓冲用于缩短恢复时间。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.13（PDF p.8，印刷 p.942）把多路 pipeline、级间 DAC/DFE、数字调节存储器、DLL 和样本存储放在一起。作者称 DLL 生成各路 600-MHz 相移时钟，数字校准与冗余使多相位静态位置误差降至 ±2.3 ps。输出保存在 200 样本深度片上存储器；数据分析、校准求值和数字纠错在片外低速进行。

## 实测结果：区分 ADC 校准与 DFE 响应

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.14（PDF p.8）是 6 GS/s 下、DFE tap=0 的 SNDR 对输入频率曲线。低频 SNDR 在数字参考校准后为 22.5 dB；带宽滚降与 2.2-GHz 实测输入带宽相符，图中还标了 20-ps 峰峰值时钟抖动在 2.2 GHz 造成约 2.5-dB SNDR 损失。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.15（PDF p.8）是 6-GS/s 采样、6-MHz 输入正弦下某一最差通道的 DNL/INL 图。正文及 Table II 给出的最大绝对值为 DNL 0.4 LSB、INL 0.25 LSB。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.16（PDF p.9，印刷 p.943）是在 DFE 系数 0.2、正弦输入 0.5–3 GHz 下，将无 DFE 与 DFE 两次输出作归一化比较。作者说明没有接入真实信道；这是测试接收机带宽补偿响应，不是端到端串行链路 BER/眼图验证。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.17（PDF p.9）是整颗含 DFE 的芯片照片，标注 10 个 ADC、DFE paths、analog input、digital tuning memories 与 data memories，图上芯片尺寸 1.8 × 1.6 mm²。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Table II（PDF p.9）集中列出 6 GS/s、400-mVpp 差分输入、`>4 bits` 分辨率、校准前后 SNDR、INL/DNL、DFE tap 范围、780-mW@1.8-V 及 0.18-µm CMOS。表中 SNDR 条目明确写 `no DFE`；因此不能把 22.5 dB 归为 DFE 开启结果。

### DFE 测量的原文差异

- 摘要（PDF p.1）称 `α=0.2` 时 3-GHz 输入获得 2.5-dB amplitude boosting。
- 测量正文（PDF p.8）称实测曲线在约 2 GHz 以内跟随理想响应；3 GHz 时由于比较器与采样器时序失配，DFE boosting 为 1 dB，而理想值为 2 dB。
- Fig.16 的实测曲线也没有达到高频处的理想曲线。摘要的 2.5 dB 与正文的 1 dB/理想 2 dB 不一致，卡片保留全部三种表述，不用图上估读值替换作者文字。

## 校准与关系网判定

1. **数字参考校准（作者实测）**：逐交织路径、逐 Pipeline 级调整 reference，直到 SNDR 最大；同时修正路径间 gain mismatch。校准时将 DFE tap 置零。6-bit reference 调整分辨率限制最终 SNDR 增益（PDF pp.7–8）。
2. **时钟相位误差**：Fig.13 正文报告多相位静态位置误差可降到 ±2.3 ps，依赖数字校准和冗余。没有据此推断它具有独立于文中描述的通道 skew 估计器。
3. **数字纠错实现边界**：芯片存 200 个样本，数字纠错在片外低速运行。论文证明 ADC 输出样本和 DFE 模拟反馈测试，不等于片上实时数字后端完整运行。
4. **明确书目引用 Ref.[14]（PDF p.7、p.10）**：A. Varzaghani 与 C.-K. K. Yang, “A 600-MS/s 5-bit Pipeline A/D Converter Using Digital Reference Calibration,” JSSC, vol.41, no.2, pp.310–319, Feb. 2006。本地 PDF 为 本文说各 interleaved ADC 的详细架构与校准已在该文展开；因此可以说它是明确被引用的每路 ADC/校准说明来源，但在未做逐图对照前不把它标成“技术创新继承”。
5. **会议版候选 Ref.[9]（PDF p.9）**：VLSI Circuits 2005 的同作者文章题名 “A 6GS/s, 4-bit Receiver Analog-to-Digital Converter with Embedded DFE”。它很可能是会议对应稿，但本地目前未定位到 Digest PDF，不能核对两版改动；未新增确认版次关系或技术演化边。
6. 本文是 pipeline TI ADC，不是 TI-SAR。没有新增 SAR 结构卡、SAR 结构节点或关系 Canvas 边。现有关系网中没有 TI080 节点；Ref.[14] 可作为明确书目来源留在本卡，未扩写为未经核验的创新继承边。

## 复现路线（计划，不代表已经运行）

### MATLAB / 行为级模型

1. 建 10 路 600-MS/s 相位交错采样器，合成 6-GS/s 输入；先分别加入固定 offset、gain、skew，再加入输入幅度相关的采样带宽限制。
2. 实现 4-bit、1.5-bit/stage Pipeline 和各级 residue gain；验证理想量化与 ±Vref/4 冗余边界，再注入由 `C(z)=1+αz^{-1}` 产生的单抽头 ISI。
3. 分别实现 Fig.5 的级输入减法和 Fig.6/Fig.11 的级输出 `C_DFE` 电荷注入；扫 α=0–0.25，检验 `α<0.25` 边界和不同 DFE feedback delay。
4. 实现每级/每路径数字参考调整，并明确 DFE 校准时置零；记录校准前后 SNDR、DNL/INL和路径间增益。数字纠错单列为片外功能，不能用理想 MATLAB 后处理冒充芯片片上实现。
5. 重现 0.5–3-GHz、α=0.2 的归一化 DFE 响应；由于原文没有接入真实信道，另设“理想信道模型”标签，不把它当 BER 或接收机端到端结果。

### Cadence Virtuoso

1. 先实现单个差分 1.5-bit/stage closed-loop residue stage，复核 CK1/CK1d/CK2、比较器粗判、MDAC 三电平选择和 70-fF sampling cap 的建立/保持。
2. 以真实输入端等效负载复查 170-fF/path 的采样负载和采样瞬间隔离放大器寄生的收益；再单独分析比较器 kickback、开关电荷注入与 parasitic coupling。论文图10为单端示意，不能照它直接声称是差分完整拓扑。
3. 在级输出加入 `C_DFE` 支路，建立来自上一 interleaved path 的数字决策控制；扫参考缓冲建立时间、Class-AB recovery、开关馈通与参考瞬态。器件尺寸、偏置、电容匹配要求需结合可用 PDK 和本地原图进一步设计。
4. 最后建立 10 路时钟与 reference calibration 的系统模型；若 PDK/工具条件不同，应把电路仿真和原论文 0.18-µm 实测分开报告。

## 未决项和证据边界

1. DFE 3-GHz boosting 的摘要/正文数据不一致；保留摘要 2.5 dB、正文 1 dB（理想 2 dB）和 Fig.16 三项证据。
2. Fig.6 图注 833 ps、图中 1 ns、Eq.7 及结论约 1 ns 的反馈预算口径没有完全统一。
3. 表格报告 4-bit 名义 ADC、`>4-bit` resolution 与正文 3.4 ENOB，定义不能互换。
4. 780 mW 的总功耗未细分到 ADC 核、时钟、存储、校准或接口；不得用 3% DFE 功耗反推出未经报告的 DFE 绝对功耗。
5. 文中未报告 SFDR、FFT 窗函数和更详细的 200-sample 数据处理设置，也没有实际链路 BER/眼图测试。
6. Ref.[9] VLSI 2005 会议稿与本 JSSC 论文的版本对应尚待原稿核对。Ref.[14] 已定位本地原 PDF，但本轮只依据本文明确引用语境记录，不宣称已完成 Ref.[14] 的单独深读。

## 相关入口

- [[TI080 JSSC 2006 Varzaghani 6GSps DFE TI Pipeline ADC#TI080|逐篇总表定位]] · TI-ADC 论文总表：结构与指标 · TI-ADC 总调研表与入门总结 · TI-ADC 原始80条待二次核验队列 2026-11-04
- [[TI078 JSSC 2006 Gupta 1GSps 11b Scalable TI ADC]]：同年代 pipeline TI-ADC 架构对照；不代表设计继承。
- [[TI079 JSSC 2006 Xia Configurable TI Pipeline ADC]]：低速双模 pipeline TI-ADC，对比校准、输入采样和性能指标。
