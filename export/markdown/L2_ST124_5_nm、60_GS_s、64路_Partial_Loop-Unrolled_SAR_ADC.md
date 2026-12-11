---
card_id: "ST124"
layer: "L2"
card_type: "structure_card"
title: "5 nm、60 GS/s、64路 Partial Loop-Unrolled SAR ADC"
paper_id: "TI024"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "采样与自举开关"
source: "tiadc-kb 0.9.0-preview.1"
---

# 5 nm、60 GS/s、64路 Partial Loop-Unrolled SAR ADC

> [!info] 原文与核验范围
> JSSC 2025，原PDF物理页3、6、7、9、10（印刷页1212、1215、1216、1218、1219）。Fig.4/5、Fig.11、Fig.13、Table II、Fig.18–21 均从本地原PDF直接渲染、目视检查并裁出局部图。论文卡 TI024 JSSC 2025 Nani 60GSps 7b 64路 TI-SAR 保留更完整的逐图阅读记录。

## 1. Partial LU SAR：先展开MSB，再用SAR完成LSB

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**图上可直接观察到（Fig.4，PDF p.3）：** 主DAC与Offset DAC进入LU比较器链；橙框为 LU part，蓝框为 SAR part，图中标出 offset correction 路径。Fig.5时序图先使能 LU comparators，再进入 SAR comparator 决策阶段。

**正文和图注给出的实现：** 7 bit 在8个转换步骤中完成；前4个MSB决策采用4个 coarse loop-unrolled comparators，后4个LSB步骤由单个SAR comparator完成。offset DAC/冗余码用于容忍并校正LU comparator offset；这不意味着每个比较器的offset都被测到零，也不能由结构图反推出完整校准RTL。

## 2. 8×8分层TH与子ADC阵列

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.11 实际可见：** VGA后分到 TH #1…TH #8；每路经 follower 送入一个含 SubADC 1…8 的阵列。底部画出半速时钟分频、STC calibration、SAR Clock Generator 和64路 SAR clocks。

正文确认每个TH为8路交织并驱动8个SubADC，因此总计8×8=64路；60 GS/s整机对应表中750 MS/s/路。VGA、参考生成、校准和64路SAR不是同一个“单通道”功耗边界。

## 3. TH采样开关、交叉补偿与时序

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **图上可见：** Fig.13(a)差分采样开关及交叉辅助支路；Fig.13(b)给出 CK1、CK2…CK8 时序，并标出2Ts track、6Ts hold、CK1到CK2的1Ts相对偏移。
- **正文补充：** 主采样器为NMOS开关；输入共模约250 mV，因此作者称无需bootstrap。交叉dummy器件用于补偿hold阶段由寄生耦合造成的feedthrough。每路时偏通过独立delay line调整，线路为current-starved inverter加7-bit低速current-steering DAC，分辨率100 fs。
- **边界：** Fig.13是简化开关与时序示意，没有晶体管尺寸、采样电容数值或完整的非重叠时钟边沿要求。

## 4. 失配校准位置与操作状态

Fig.11中的 STC Calib、Gain Control、Offset Control，以及 Fig.4 的 Offset DAC/feedback，分别落在不同校准环节，不能合并成一个“全后台校准”：

- **时偏：** 正文称使用实际 application signal 做foreground校准；delay-line控制码设定后，在正弦性能测试期间保持不变。
- **增益：** 每个8路SubADC阵列由可编程reference generator修正；正文描述gain calibration在background运行。
- **偏置：** 每个SubADC有capacitive offset DAC；正文报告等效校准精度为8 bit，offset calibration在background运行。
- **LU comparator offset：** 单独由冗余决策/offset DAC方案校正，与通道间采样skew、gain、offset不是同一个误差量。

这些校准状态来自论文正文；框图只显示功能位置，不单独证明算法收敛速度或所有工况的稳定性。

## 5. 实测频谱、输入响应与功耗边界

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Table II（PDF p.9）** 报告60 GS/s、7 bit、5 nm、109.3 mW；低频SNDR为35.3 dB，高频SNDR为35.5/35.2 dB，比较输入频率为20/32 GHz，FoM为37.7/38.75 fJ/conversion-step。表中明确本设计的AFE included为“Power and SNDR”。表里没有SFDR数值，本卡不补写。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.18给出低频输入下交织伪迹校准前后频谱；Fig.19给出20 GHz和32 GHz输入频谱。正文测试条件为−0.7 dBFS、0.5 Vppd full-scale；gain/offset在background运行，而timing skew在application signal下foreground校准，之后固定系数完成正弦测试。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.20/21分别给出SNDR/SNR/THD随输入频率及输入幅度的趋势；未从曲线像素估读未标数值。作者由频率响应外推约60 fs rms jitter，属于作者估计，不是独立时钟抖动实测。

**总功耗边界：** 109.3 mW来自单一0.9 V供电的ADC+VGA，包含AFE、LU comparator calibration logic和辅助模块。VGA处于最大增益且不可旁路，因此35.5/35.2 dB不能称为裸ADC core SNDR；输入/输出链路对噪声和失真的贡献保留在测试指标内。

## 设计权衡与复现检查点

- **LU与SAR分工：** MSB用并行比较器换速度，LSB复用SAR比较器节省比较器噪声/面积；复现时检查LU比较器失配是否落在冗余窗口内。
- **分层采样：** 8路TH再扇出到8组子ADC，减少需要全局高速采样前端的数量，但增加TH后级负载、每阵列reference和多层时钟分配。
- **低共模采样：** 不自举降低开关复杂度；交叉dummy补偿会与输入寄生、track/hold切换和缓冲器线性共同作用，需在真实负载下验证。
- **校准验证：** 分开检查100 fs delay code、背景gain/offset更新、LU comparator offset校正，以及“foreground skew求码—固定系数测量”的流程。
- **测量复现：** 明确VGA最大增益/不可旁路、0.5 Vppd full-scale、输入频率、采样率和校准状态；不能用Table II横向FoM替代同条件A/B测试。

## 证据分层与关系

- **图上可见：** LU/SAR分区、Offset DAC和反馈、8×8分层通道、TH采样开关与时序、Table II、频谱和输入响应曲线。
- **论文文字报告：** 4+4决策安排、250 mV输入共模、100 fs校准分辨率、foreground/background校准边界、60 fs rms抖动外推和功耗范围。
- **本卡解释：** 层级负载、速度/比较器开销与采样开关补偿之间的复现权衡；不补写作者没有给出的晶体管尺寸或未标曲线点。
- **与TI023的关系：** 仅用于架构横向检索。本文8×8 TH/partial-LU与TI023的16路常规SAR切片不同；没有从相似问题或先后年份推断相互引用、改进或技术继承。

**相关入口：** TI024 JSSC 2025 Nani 60GSps 7b 64路 TI-SAR · TI024总表 · 原图来源索引
