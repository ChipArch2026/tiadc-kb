---
type: paper
ti_id: TI054
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2014
author: "Manar El-Chammas; Xiaopeng Li; Shigenobu Kimura; Kenneth Maclean; Jake Hu; Mark Weaver; Matthew Gindlesperger; Scott Kaylor; Robert Payne; Charles K. Sestok; William Bright"
architecture: "2×2层级交织流水ADC；Master/Slave T&H；共享DAC与残差放大器"
channels: 4
channel_scope: "作者称四路层级交织；总速率为四个子通道交织"
fs_gss: 1.6
resolution: 12
process: "0.18 µm SiGe BiCMOS，5LM；3.3 V HBT / 1.8 V CMOS"
sndr_db: "60 dB @10 MHz；Table I 58 dB @800 MHz；正文写57 dB @Nyquist"
sfdr_db: "79 dBc @10 MHz；66 dBc @800 MHz"
power_mw: 1150
power_scope: "Table I：ADC core 1.15 W；clock buffer 0.1 W；digital core+LVDS 0.7 W；全芯片1.95 W"

pdf_pages: "2, 4, 6–8"
evidence_level: 核心图文已读（关键图与表已核，不是逐页全文精读）
tags: [paper, ti-adc, literature-review]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形", "输入缓冲与宽带接口"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI054
---
# A 12 Bit 1.6 GS/s BiCMOS 2×2 Hierarchical Time-Interleaved Pipeline ADC

> [!success] 原PDF架构、Master/Slave采样时序、测量曲线和功耗表已渲染并目视核对。本文按PDF物理页编号；核心图文级分析不代表全文逐页或所有晶体管连接已复核。

## 文献信息

- **TI编号**：TI054
- **作者**：Manar El-Chammas; Xiaopeng Li; Shigenobu Kimura; Kenneth Maclean; Jake Hu; Mark Weaver; Matthew Gindlesperger; Scott Kaylor; Robert Payne; Charles K. Sestok; William Bright
- **刊物/年份**：JSSC / 2014
- **原PDF**：（PDF物理页2、4、6–8；印刷页1877、1879、1881–1883）
- **结构**：四路2×2层级交织Pipeline ADC；Master/Slave T&H；图中分级量化级标注4b、4b、6b；共享DAC与残差放大器
- **关键实测锚点**：1.6 GS/s，1 Vpp；10 MHz与800 MHz输入；SNDR与SFDR见下文
- **相关入口**：[[JSSC 2014 El-Chammas 1.6GSps 2x2 Hierarchical Pipeline TI-ADC#TI054|逐篇总表]] · TI-ADC 论文总表：结构与指标 · [[00-从这里开始]]

## 结构与工作过程

Fig. 1（PDF p.2，印刷p.1877）给出2×2层级组织：先由高速Master T&H捕获输入，再由Slave T&H与分级Pipeline子ADC完成转换。图示的第一级、第二级及末级量化级分别标出4b、4b、6b；这里记录图中的级别标注，不把它们简单相加为无冗余的输出位数。作者还说明，电流型DAC和折叠共源共栅残差放大器通过MUX复用：相邻子ADC在相反相位工作，使模拟资源的空闲半周期被利用。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 6（PDF p.4）是单端Master/Slave T&H电路图；Fig. 7是时序图。Master时钟占空比50%，Slave时钟25%。Slave在Master处于hold时跟踪其输出，之后采样已保持的信号。因此下游子ADC面对的是保持值，论文将主要采样skew校准需求收敛到两路Master T&H之间；这不表示实际芯片完全没有通道间误差。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 实测结果与边界

| 项目 | 原文数据 | 证据 |
|---|---:|---|
| 架构速率 | 单通道200–800 MS/s；2×2层级模式400–1600 MS/s | Table I，PDF p.8 |
| 分辨率与输入 | 12 bit；输入范围0.8–1.25 Vpp | Table I，PDF p.8 |
| SNDR | 60 dB @10 MHz；Table I为58 dB @800 MHz | Table I，PDF p.8 |
| SFDR | 79 dBc @10 MHz；66 dBc @800 MHz | Table I，PDF p.8 |
| 带宽 | ERBW 850 MHz；测得输入3-dB带宽1.3 GHz | Table I，PDF p.8；正文PDF p.7 |
| 面积与时钟 | core ADC面积3.8 mm²；Table I列100 fs jitter | Table I与正文PDF pp.7–8 |
| 功耗 | ADC core 1.15 W；clock buffer 0.1 W；digital core+LVDS 0.7 W；总计1.95 W | Table I，PDF p.8 |

Fig. 13（PDF p.6）显示校准运行时不同采样率下的实测频率扫描。正文在1.6 GS/s下报告低频/Nyquist SNDR为60/57 dB，而Table I对10/800 MHz列60/58 dB；本库优先按表记录条件，同时保留正文与表的1 dB差异，不自行消除。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 校准与功耗口径

- PDF p.2：增益和offset的估计/校正中，**每个通道内部两路子ADC**的算法在片上；其余算法在片外。采样skew通过数字调节级联延时单元的供电来改变两路Master T&H的采样时刻。不能把本文概括为“全部后台算法均片上”。
- Table I总功耗分项是1.15+0.1+0.7=1.95 W；按表分别记录ADC core、clock buffer、digital core+LVDS。PDF p.7的面积句称core ADC含clock buffer，面积口径与功耗分项不是同一行定义，故不把0.1 W并入或重算1.15 W。
- Table I注明1 Vpp动态指标；完整输入范围0.8–1.25 Vpp，不应混作同一测试幅度。

## 复现路线

1. 在MATLAB/Python按Fig. 1搭建四路交织、Master/Slave保持、分级Pipeline和MUX复用残差通路的行为级模型；先验证采样相位和保持窗口。
2. 加入通道gain/offset与Master采样skew，单独复现片上子通道校正和片外剩余算法的边界；在10 MHz及800 MHz、1 Vpp条件下计算SNDR/SFDR。
3. 电路级复现先照Fig. 6–7实现T&H时序，再建立级间DAC/残差模型。原文未给出足以完整复刻的器件尺寸、寄生版图与校准RTL；本卡不声称晶体管级复现。

## 可追溯证据与关系

- 架构：Fig. 1，PDF p.2（印刷p.1877）；Master/Slave T&H：Fig. 6–7，PDF p.4（印刷p.1879）。
- 实测：Fig. 13，PDF p.6（印刷p.1881）；完整性能与功耗：Table I，PDF p.8（印刷p.1883）。
- PDF p.8 Ref.[15]列出作者同题的2013 BCTM论文。这里只记为可能的会议前序版本线索；未对该会议PDF作身份/数据逐项比对，因此不在总库合并芯片版本，也不绘制版本边。
- 这篇论文是跨架构采样前端对照资料；没有新增“技术继承”关系。
