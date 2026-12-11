---
type: thesis-book
tb_id: TB01
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "2012_Stepanovic_TI_SAR_Calibration_UCB_EECS-2012-225"
doc_kind: "博士论文"
primary_track: "TI-ADC失配与校准理论"
author: "Dusan Stepanovic"
institution: "UC Berkeley (EECS-2012-225)"
year: "2012"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB01 Stepanovic 2012 伯克利博士论文 TI-SAR校准技术

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Calibration Techniques for Time-Interleaved SAR A/D Converters*
- **作者与机构/出版方**：Dusan Stepanovic（UC Berkeley (EECS-2012-225), 2012）
- **所属核心赛道**：`TI-ADC失配与校准理论` · **文献类型**：`博士论文`
- **MCP 分章检索 `doc_id`**：`2012_Stepanovic_TI_SAR_Calibration_UCB_EECS-2012-225`

## 一、核心工程与学术价值

本论文系统研究并实现了针对时间交织逐次逼近型模数转换器（TI-SAR ADC）的全面校准技术，提出利用两个额外校准通道与LMS算法在后台自适应补偿通道间的失调、增益、带宽、静态非线性（电容失配引起的电容阵列非理想性与Radix误差）以及前台/混合信号反馈校准时钟定时误差。设计并在65nm CMOS工艺下实现了24通道、2.8GHz采样率、50.9dB SNDR的微型电容（50aF）TI-SAR ADC，是高能效高速ADC领域的经典里程碑。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **Chapter 1 (引言与研究目标)**：了解GHz采样率下ADC面临的功耗瓶颈与FoM演进趋势，明确TI-SAR架构的研究动机与整体指标。
- **Chapter 2 (TI-SAR误差源分析)**：深入推导时间交织ADC中失调（Offset）、增益（Gain）、定时（Timing）及带宽（Bandwidth）失配的杂散谱公式与系统恶化机理，掌握关键公式（如式1.1 FoM定义及各类杂散分布）。
- **Chapter 3 (静态非线性校准)**：学习SAR ADC内部电容失配及Radix非理想性的后台数字校准算法，理解直接/反向开关（Direct/Reverse Switching）与LMS自适应收敛原理。
- **Chapter 4 (定时失配校准)**：核心掌握基于导数估计（Derivative Estimation）与附加校准通道的混合信号定时误差后台校准算法及其收敛性分析。
- **Chapter 5 (电路实现)**：学习65nm下单通道SAR ADC的极小采样电容（50aF）CDAC设计、自举开关、StrongArm锁存器比较器、SAR逻辑及低抖动底板采样时钟生成与微调电路。
- **Chapter 6 (测量结果与性能总结)**：分析24通道2.8GHz芯片的实测性能、单音/双音测试、FFT频谱杂散消除效果以及与Prior Art的FoM对比。
- *可跳过章节*：**Chapter 8 (Bibliography)** 及致谢部分。

## 三、什么情况下应该按章调取本书？

1. 当需要推导或仿真时间交织ADC（TI-ADC）中失调、增益、定时及带宽失配所引起的杂散（Spurs）频率位置与SDR恶化公式时，查阅 Chapter 2。
2. 当设计高速高能效SAR ADC、需要了解极小CDAC（如50aF）、自举开关、StrongArm比较器电路实现或底板采样时钟抖动抑制时，查阅 Chapter 5。
3. 当研究基于附加校准通道（Redundant Calibration Channels）和LMS算法的后台增益、失调、电容Radix及定时失配自适应校准架构时，查阅 Chapter 3 和 Chapter 4。
