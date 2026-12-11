---
type: thesis-book
tb_id: TB09
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "Digitally-assisted_analog_and_analog-assisted_digital_IC_design_Jiang_Xi"
doc_kind: "经典专著教材"
primary_track: "混合信号建模与验证"
author: "Xicheng Jiang (Broadcom Corporation)"
institution: "Cambridge University Press"
year: "2015"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB09 Jiang 2015 模拟辅助数字与数字辅助模拟IC设计导读

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Digitally-Assisted Analog and Analog-Assisted Digital IC Design*
- **作者与机构/出版方**：Xicheng Jiang (Broadcom Corporation)（Cambridge University Press, 2015）
- **所属核心赛道**：`混合信号建模与验证` · **文献类型**：`经典专著教材`
- **MCP 分章检索 `doc_id`**：`Digitally-assisted_analog_and_analog-assisted_digital_IC_design_Jiang_Xi`

## 一、核心工程与学术价值

本书系统梳理了先进制程（FinFET、FDSOI、纳米CMOS）下数字辅助模拟与模拟辅助数字IC设计的核心理论与经典实现。涵盖器件缩放、FinFET/FDSOI架构、全数字/DSP型频率综合器（DPLL）、数据转换器（流水线/SAR ADC）数字校准、毫米波自愈合电路、移动SoC模拟辅助数字设计、RF射频辅助设计以及开关电源数字控制。全书理论与工程实践紧密结合，是纳米级数模混合设计的重要参考书。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **第1章（CMOS工艺缩放与影响）**：梳理短沟道效应（DIBL、速度饱和）、版图相关性能变化及可靠性问题。
- **第4章（DSP使能频率综合器）**：深入分析DPLL架构、小数N分频、DCO、TDC及自适应杂散消除技术。
- **第5章（数据转换器的数字辅助设计）**：重点讲解流水线ADC与子二进制SAR ADC的误差模型、前景/背景线性度校准算法。
- **第6章（毫米波收发器CMOS自愈合技术）**：涵盖毫米波发射功率、线性度、IQ失配及LO馈通的传感器、执行器与自愈合校准。
- **第7章（移动SoC中的模拟辅助数字设计）**：探讨关键路径监测器、DVFS/AVS、电压调节与电源噪声抑制技术。
- **第2、3、8、9章与附录**可根据FinFET/FDSOI器件、RF射频设计或开关电源数字控制器等特定方向按需选读；第2、4、6、8、10、12、14、16、18章的References及致谢可跳过。

## 三、什么情况下应该按章调取本书？

当在先进制程下进行数据转换器（如SAR/Pipeline ADC）数字校准、全数字锁相环（DPLL/TDC）、毫米波自愈合电路设计、移动SoC低功耗/电源管理（DVFS/AVS）或纳米CMOS器件效应与版图影响分析时，应使用 read_paper_section 查询本书以获取经典的架构设计与算法模型。
