---
type: paper
paper_id: TI076
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2007
author: "Zwei-Mei Lee; Cheng-Yeh Wang; Jieh-Tsorng Wu"
doi: "10.1109/JSSC.2007.905293"

architecture: 2-channel time-interleaved pipeline ADC with one shared buffered precharged SHA (non-SAR)
channels: 2
fs_gss: 0.125
resolution_bits: 15
process: 0.18 um CMOS
sndr_db: 69.9
sfdr_db: 91.9
power_mw: 909
power_scope: "891 mW analog + 18 mW digital at 1.8 V; I/O buffers excluded; references externally applied"
calibration: "Digital background calibration of first six pipeline stages per channel and interchannel gain/offset; shared SHA avoids input sampling-phase mismatch"
tags: [paper, ti-adc, time-interleaving, pipeline, shared-sha, background-calibration, non-sar]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "采样与自举开关"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["采样与自举开关"]
mismatch_focus: ["none_or_single_channel"]
---

# TI076 · 15-bit 125-MS/s Shared-SHA Pipeline TI-ADC

> [!info] 阅读范围
> IEEE JSSC 2007, vol.42 no.10，印刷 pp.2149–2160；本地 PDF 12 页。正文与测量核对覆盖 PDF pp.1–11，作者简介在 p.12。已直接查看架构、SHA/流水级电路、校准方框图、实测曲线、Table I 与关键推导；22 幅图及 Table I 均从原PDF裁片并回看。状态是“核心图文已读”，不等于器件尺寸、版图寄生或全部版图级实现已复现。原PDF SHA-256：c74b1d2fffa57af811ecb9e9bc6811a2ebfb41952f86e96659e5100d15bd0f8d。

## 论文在做什么

这是一个 **2 路、15 bit、125 MS/s 的交织流水线 ADC**。每个采样时刻由同一个 SHA 取得输入样本，再由两个流水线通道交替完成转换。Fig.1（PDF p.2，印刷 p.2150）画出单一 SHA、CHP1/CHP2、两条 17 级 radix-2 1.5-bit 流水线、各自的末级 2-bit Flash、校准逻辑和数字输出复用器。

由于两个通道共享同一个输入采样保持器，作者以电路结构避免了两个独立 SHA 之间的采样相位失配；这不等于 ADC 内所有误差都消失。每路流水级的增益/线性误差以及两通道的增益、直流偏置仍由数字后台校准处理。论文没有把本设计描述成时偏校准器。

按两路交替采样可推知每条转换通道平均处理 62.5 MS/s；论文 headline 的整机采样率是 125 MS/s。这个每通道速率是从交织关系推得的，不应误写成作者另行报告的芯片指标。

## 架构与关键电路

### 共享的 buffered precharged SHA

Fig.2（PDF p.2）是 precharged SHA（PC-SHA）：预充电相位让输入在特定相位为后级通道负载预充电；采样相位通过开关 S0 均衡运放输出，输出耦合电容保存信号。作者用 Eq.(1) 分析预充电、耦合电容与有限运放直流增益的关系，目的是放宽 SHA 运放的直流增益/摆幅压力，不是声称消除建立时间、噪声或线性度限制。

作者指出基本 PC-SHA 对输出网络的电阻、电容失配敏感。Fig.3–4（PDF p.3）比较采样/保持模型，并给出 spur 随失配变化的仿真：PC-SHA 的失配会产生靠近 fs/2−fin 的杂散，BP-SHA 仿真曲线相对不敏感。Fig.4 是电路模型仿真，不是硅上结果。

因此实现采用 Fig.5 的 buffered-precharged SHA（BP-SHA）：B1/B2 缓冲器隔开两路交替切换的后级负载，CHP1/CHP2 斩波器也画在该图里。Fig.6 是 SHA 运放晶体管级图，Fig.7 是单端 unity-gain buffer。正文给出的 SHA 运放指标为 DC gain >90 dB、约100 mW、UGF 1.66 GHz（Ci=4 pF、Co=6 pF、CL=4 pF）；buffer 为 32 dB 开环增益、每个约13 mW（CL=7 pF）、UGF 2.3 GHz、slew rate 1 V/ns。这里的局部运放/Buffer 指标不能直接代替 Table I 的整机功耗。

### 1.5-bit 流水级与后台级增益校准

Fig.8（PDF p.5）显示 radix-2 1.5-bit 开关电容流水级，子ADC阈值为 ±0.25 Vr，级间理想增益为2。为便于理解，可把理想余量关系简写为 V(j+1) ≈ 2·V(j) − D(j)·Vr；这是对 Fig.8 的理想级模型概括，实际误差分析应使用原文 Eq.(4)–(14) 的含有限运放增益、级间偏置和量化误差项的模型。

Fig.9（PDF p.6）在流水级的反馈电容 Cs 中加入 N=4 个分片，并把伪随机校准码 q 耦合到被选中的分片；正常量化继续运行。Fig.10（同页）显示残差送入 z-ADC，数字端将其与 q 相关、积分/累加、定期复位并抽取，以估计级权重。Fig.11–12（PDF p.7）把流水线级模型、输出编码、增益和偏置修正连接起来。

作者仅对每路前六级做该后台校准，按级反向迭代，同时维持正常转换；N=4，名义 Cs=Cf=2 pF。Eq.(18)–(24)推导级权重及两通道增益校正。文中要求伪随机序列周期 M=2^28；offset斩波周期 Mc 也选为 2^28，并讨论达到 15-bit 校准精度所需的积分长度条件。不要把该校准概括为“实时校准所有 17 级”：实现明确限定为前六级。

### 通道偏置校准与采样时序

Fig.1 的 CHP1/CHP2 用随机序列 q_c 交替斩波两路输入；Fig.14（PDF p.8）给出偏置提取信号流程。输入极性被随机翻转后，数字输出平均值中与 q_c 同步的分量用于估计通道直流偏置，再经积分与抽取更新校正量。Eq.(25)–(26)讨论偏置估计与样本数。

应把两种校准区分开：

- **流水级增益/线性校准**：Fig.9–12，伪随机电容注入、残差数字化与相关估计。
- **两通道偏置校准**：Fig.14，输入随机斩波与积分平均。
- **采样相位误差**：双通道共用 SHA 从架构上避免两个独立采样器之间的相位错位；本文没有展示独立的数字 skew estimator。

## 测量结果与条件

### 论文主指标

摘要给出 9.99 MHz 输入下 SFDR 91.9 dB、SNDR 69.9 dB。Fig.17（PDF p.9，印刷 p.2157）在 fs=125 MS/s、差分输入 1.4 Vpp 的测量频谱中比较校准前后：

| 状态 | SNDR | SFDR | 可见现象 |
|---|---:|---:|---|
| 校准关闭 | 54.4 dB | 55.6 dB | 通道增益/偏置误差杂散明显 |
| 校准开启 | 69.9 dB | 91.9 dB | 增益与偏置杂散被压低 |

论文正文描述增益失配相关 spur 约从 −85 dB 降至 −98 dB、offset spur 约从 −65 dB 降至 −99 dB。具体幅度以 Fig.17 与作者说明为证，不能据曲线反推未报告的小数点精度。

### 其他实测锚点

- Fig.16（PDF p.9）：校准后单通道 DNL −0.27/+0.25 LSB、INL −5.7/+5.5 LSB；DNL/INL 图按 16-bit 归一化，输出码覆盖约 3/4 的 2^16 码空间。
- Fig.18（PDF p.9）：SNDR/SFDR 随输入频率变化；在 125 MS/s 下，作者曲线显示校准后相较未校准显著改善。不要把曲线视觉读数当成比 Table I 更精确的数字。
- Fig.19（PDF p.9）：SNR 随输入频率曲线，并与包含采样抖动的模型比较。作者拟合的外部噪声约 137 µV rms、jitter 约 0.82 ps；属于其模型拟合参数。
- Table I（PDF p.10，印刷 p.2158）提供不同频率的独立指标，**SNR 不能与 SNDR 混为一列**：

| Table I 项 | 论文数据 |
|---|---:|
| 工艺 / 供电 / 输入范围 | 0.18 µm CMOS / 1.8 V / 1.4 Vpp |
| 分辨率 / 最高采样率 | 15 bit / 125 MS/s |
| DNL / INL | −0.27/+0.25 LSB / −5.7/+5.5 LSB |
| SNR | 70.4 dB @ 5 MHz；67.3 dB @ 49 MHz |
| THD | −81.7 dB @ 5 MHz；−76.9 dB @ 49 MHz |
| SFDR | 91.6 dB @ 5 MHz；82.9 dB @ 70 MHz |
| 有源面积 | 18.5 mm² |

摘要/Fig.17 的 91.9 dB SFDR @9.99 MHz，与 Table I 的 91.6 dB @5 MHz 是不同输入频点；保留两项各自条件，不相互替换。Fig.20–22（PDF pp.10–11）继续分析 BP-SHA 的预充电模型，以及运放 gm/DC gain 对预充误差的要求；附录假设 Ci=CL=4 pF、Co=6 pF、寄生0.5 pF、fs=125 MS/s 时 Ton=4 ns。

## 面积、功耗和测试边界

- Fig.15 是原型芯片照片；论文给出约 4.3×4.3 mm²，对应 Table I 的 18.5 mm² 面积数量级。
- 125 MS/s、单一 1.8 V 供电：模拟 891 mW、数字 18 mW，总计 909 mW。
- 摘要说明功耗排除 I/O buffers；数字校准在芯片内运行。电压参考由外部提供，未包括在片上供电架构图中。
- 芯片面积与有源面积口径按 Table I 记录为 18.5 mm²；不要将 die photo 面积读成独立模拟核心面积。

## 对 TI-SAR 研究的用处

本论文是非SAR流水线架构，不能计入 TI-SAR 数量，也不应加到 TI-SAR 结构演化 Canvas。作为对照，它展示一个清楚的架构取舍：用一只全速共享 SHA 避开输入采样相位失配，再以数字后台校准处理后级流水线级误差和通道 gain/offset。优点是减少独立前端采样时序差的校准负担；代价是 SHA 必须以整机 125 MS/s 工作并驱动交替负载，因此预充电、输出隔离 Buffer、负载失配和 SHA 功耗成为系统设计重点。

与 TI071 的“多个通道采样 + 数字估计交织时偏/记忆误差”形成机制对照，但这只是阅读层面的架构比较；本轮没有证据建立二者的技术继承关系。文中 References 的普通引用也没有在未核原始语境前升级为技术关系边。

## 原图裁片

下图均由原PDF用 PyMuPDF 按明确 PDF-point bbox 生成，300 dpi。裁图物理 PDF 页、印刷页、bbox 和 SHA-256 见附件/TI076-JSSC2007/manifest.json 与 原图来源索引。

### 架构与 SHA

### Fig.1 两通道交织流水线与共享 SHA（PDF p.2，印刷 p.2150）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.2 预充电 SHA（PDF p.2）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.3 PC-SHA模型（PDF p.3）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.4 PC-SHA与BP-SHA失配仿真（PDF p.3）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.5 BP-SHA、缓冲器、斩波器及时序（PDF p.4，印刷 p.2152）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.6 SHA运放晶体管级电路（PDF p.4）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.7 SHA unity-gain buffer（PDF p.4）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### 流水级与校准

### Fig.8 radix-2 1.5-bit 流水级（PDF p.5）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.9 分片电容与校准码注入（PDF p.6）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.10 余量数字化、相关累加与抽取（PDF p.6）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.11 流水级误差模型（PDF p.7）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.12 输出编码、增益与偏置修正（PDF p.7）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.13 两通道传输关系（PDF p.8）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.14 输入斩波的偏置估计（PDF p.8）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### 实测与规格

### Fig.15 芯片显微照片（PDF p.9）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.16 DNL与INL（PDF p.9）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.17 校准前后实测频谱（PDF p.9）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.18 SNDR/SFDR输入频率扫描（PDF p.9）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.19 SNR频率响应（PDF p.9）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Table I 性能对比（PDF p.10，印刷 p.2158）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.20 BP-SHA等效模型（PDF p.10）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.21 flip-around SHA 对照（PDF p.10）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

### Fig.22 预充电误差对运放gm/DC增益的要求（PDF p.11）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 待核与复现建议

- Table I 与摘要/Fig.17 指标的测试点不同，已分别保存；FFT窗函数、具体码密度测试配置未逐项重建。
- 本轮未把本文追溯至某一会议版，也未建立同设计版本或技术继承关系；需要沿References逐项读源论文后才能扩展关系网。
- 复现优先级：先在 MATLAB 搭建两路 17 级流水行为模型，加入每级有限增益、失调和随机电容注入；复现 q 相关权重估计与校准收敛，再验证 Fig.17 的校准前后趋势。之后按 Fig.1–7 复现共享 BP-SHA 和交替负载，做 PC-SHA/BP-SHA 失配对照；最后逐步加入噪声、采样抖动、参考误差和寄生。行为级曲线复现不等于晶体管级指标复现。

## 索引

- [[TI076 JSSC 2007 Lee 15b 125MSps Shared SHA Pipeline ADC#TI076|总表 TI076]]
- [[TI076 JSSC 2007 Lee 15b 125MSps Shared SHA Pipeline ADC#TI076|结构与指标总表]]
- TI-ADC 调研总览
- 文献主题地图
- 非SAR复核队列
- [[TI071 JSSC 2010 Law 160MSps Double-Sampled Pipeline TI-ADC|对照：TI071]]
- 原图裁切来源与校验
