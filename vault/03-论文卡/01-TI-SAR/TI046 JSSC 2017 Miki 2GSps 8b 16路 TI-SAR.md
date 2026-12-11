---
type: paper
status: 核心图文已读
review_stage: original_PDF_key_figures_verified_not_full_transistor_review
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2017
author: 'Takuji Miki; Toshiaki Ozeki; Jun-ichi Naka'

pdf_page: '1-8; visually reviewed 3-5,7-8'
architecture: '16-way TI-SAR with TDAC reference ramp and foreground timing-skew calibration'
channels: 16
fs_gss: 2
resolution_bits: 8
process: '40 nm CMOS'
sndr_db: 39.38
sfdr_db: 55.13
power_mw: 54.2
power_scope: 'ADC overall includes 30.2mW input buffer, 14.7mW analog, 5.7mW reference, 3.6mW digital; input buffer 2.5V, not whole circuit one supply'
tags: [paper, ti-sar, core-reviewed, foreground-calibration]
aliases: ["TI-SAR 046 2017 核心图文文献卡", "TI-SAR 046 2017 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "交织时钟与时偏调节", "数字校准与失配修正", "比较器与异步SAR", "CDAC与参考网络"]
mismatch_focus: ["timing_skew"]
paper_id: TI046
---
# Miki 2017｜A 2-GS/s 8-bit Time-Interleaved SAR ADC for Millimeter-Wave Pulsed Radar Baseband SoC

> [!info] 证据等级
> 原始 JSSC PDF 第3–5、7–8页的 Fig.4–9、Fig.13–18 / Table I 已在本轮实际渲染并视觉查看（第2、6页亦有整页归档）；相关机制与定量参数交叉核对原生正文。标注为 **核心图文已读**，不等于逐晶体管全文精读，也不等于已经在 Spectre 实现。

## 1. 架构及为什么使用前台校准

- Fig.3（PDF p.2，印刷 p.2713）为 **16-way × 125 MS/s = 2 GS/s、8 bit** 的 radar baseband ADC。雷达脉冲发射序列中已有校准时段，因而采用周期性 **foreground timing-skew calibration**，不是在普通连续输入下运行的后台 LMS。
- Fig.4–6（PDF p.3，印刷 p.2714）：测试输入 TDAC 由 **2 GHz CLK、反相器、R/C 低通与分压**构成，从输入 buffer 之前注入，使测试斜坡与真实输入经过同一缓冲路径。粗延迟 tREF 移动 TDAC 斜坡，相位搜索到所有通道测量差最大的斜率区；之后 16 个细延迟 t1–t16 让输出采样值向中位数靠拢。两个步骤必须分开。
- Fig.7（PDF p.4，印刷 p.2715）为搜索流程：每点 **128 次平均**抑制作者估计约 1 ps 的采样 jitter；粗延迟为 4 bit、细调 6 bit。作者称不足 10,000 sub-ADC 时钟周期、每路 125 MHz 时约 **0.08 ms**，是校准过程的预计时长。

**Fig.4–6 原始 PDF 第3页**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 2. CMOS capacitor VDL 与 SAR 单通道

- Fig.8(a)（PDF p.4）：每路 clock VDL 用 **63 个开关式 CMOS gate capacitor** 实现 64 步；CKDLY[5:0] 经 thermometer 编码控制。作者的典型仿真步进约 **400 fs**、范围约 **±12.5 ps**；Fig.8(b)(c) 的延迟/PVT 和 mismatch 结果是**仿真**，不是直接硅后分辨率测量。
- Fig.9（PDF p.5，印刷 p.2716）：8-bit SAR 的 split-capacitor CDAC，单位电容 **6 fF**。因输入 swing 约 0.4 Vpp，在 upper CDAC 额外固定底板 16C 与 32C MSB 电容。不可把 6 fF 当作整颗芯片所有采样电容。
- Fig.10（PDF p.6）：差分 input buffer 的带宽/PVT 曲线属于 **post-layout simulation**；输入 buffer 使用 **2.5 V** 供电（输出约 0.4 Vpp），所以整机的“1.1 V”表述不能理解为所有模块都同一电源。

**Fig.8 原页**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.9 原页**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 3. 硅片实测：前后校准要成对比较

- Fig.13(a)(b)，PDF p.7 / 印刷 p.2718，fin 近 **1 GHz Nyquist**：校准前 SNR **28.50 dB**、SNDR **28.47 dB**、SFDR **39.11 dB**；校准后 SNR **40.14 dB**、SNDR **39.38 dB**、SFDR **55.13 dB**。论文正文约写 39.4/55.1，并报道 ΔSNR +11.6、ΔSNDR +10.9、ΔSFDR +16 dB，不能写成无来源四舍五入冲突。
- Fig.14（p.7）是 SNDR/SFDR vs input frequency；Fig.15 的 **FF/SS 各8颗样品**、−40 至 125°C、±10% supply sweep 是作者报告的 PVT **实测**。Fig.16 的温度 drift 比较：单次冷启动校准在升温后损失约 3 dB；每 **50 ms** 周期性重新校准保留超过6-bit ENOB，是基于特定雷达使用场景的实测/系统实验，不代表连续输入可无开销后台校准。
- Fig.17（p.7）为硅片 DNL/INL，作者报告控制在约 **±0.6 LSB**；不应与 Fig.8 的 Monte Carlo delay mismatch 仿真混淆。

**Fig.13 校准前后实测频谱**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 4. 功耗与面积边界

- Fig.18、Table I，PDF p.8 / 印刷 p.2719：**54.2 mW** 全 ADC，输入缓冲 **30.2 mW**、模拟部分 **14.7 mW**、参考 **5.7 mW**、数字 **3.6 mW**；分项合计正好 54.2 mW。**输入缓冲占55%以上**，不能误把 54.2 mW 当 SAR 核心功耗。
- Table I：ADC area **0.54 mm²**；calibration circuit area **0.0082 mm²**；input range **0.4 Vpp**。作者声称雷达每 50 ms 一帧时，TDAC 只在校准窗口启用，平均功耗开销 **小于 0.1%**；这是对应 duty-cycle 的场景结论，不是零瞬时功耗。

**Fig.18 / Table I 原 PDF 第8页**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 5. 可复用结构与尚未完成

- 结构参考：[[TI-SAR结构 046 2017 已核对核心图文]]，可复用 TDAC+VDL 子结构 [[TI046 TDAC斜坡与64级电容VDL时偏校准]]。与 [[TI-SAR结构 037 2020 已核对核心图文]] 作**前台时钟调节 / 机会性比较器失调校准**的技术对照，而不是论文之间的继承关系。
- 仍需另行验证 TDAC 斜率与 0.4 Vpp 输入共模、VDL 负载寄生及 125 MHz 平均数据访问时间；未运行晶体管级仿真。
- [[TI046 JSSC 2017 Miki 2GSps 8b 16路 TI-SAR#TI046|TI046]] · 原图来源索引
