---
type: thesis-book
tb_id: TB08
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "Analog_Behavioral_Modeling_with_the_Verilog-A_Language_Dan_FitzPatrick_I"
doc_kind: "经典专著教材"
primary_track: "混合信号建模与验证"
author: "Dan FitzPatrick and Ira Miller"
institution: "Kluwer Academic Publishers"
year: "1998"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB08 FitzPatrick 1998 Analog Behavioral Modeling with the Verilog A Language

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Analog Behavioral Modeling with the Verilog-A Language*
- **作者与机构/出版方**：Dan FitzPatrick and Ira Miller（Kluwer Academic Publishers, 1998）
- **所属核心赛道**：`混合信号建模与验证` · **文献类型**：`经典专著教材`
- **MCP 分章检索 `doc_id`**：`Analog_Behavioral_Modeling_with_the_Verilog-A_Language_Dan_FitzPatrick_I`

## 一、核心工程与学术价值

本书是模拟行为建模与Verilog-A语言的经典入门与参考专著，系统阐述了连续系统描述、保守系统与信号流系统建模、模拟算子（如时间导数、积分、延时、过渡、压摆及Laplace/Z域滤波器）以及实际混合信号电路应用（如运放、稳压器、QPSK调制解调器、分数N分频锁相环与伺服系统），是模拟/混合信号集成电路行为级建模和验证的重要基础。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- 第 1 章（Introduction）：了解Verilog-A语言产生的背景、模拟硬件描述语言的作用与发展动机。
- 第 2 章（Analog System Description and Simulation）：掌握模块解剖结构、保守系统与信号流系统、分支（Branch）、探针（Probe）、源（Source）及模拟仿真收敛性原理。
- 第 3 章（Behavioral Descriptions）：核心章节，深入学习模拟算子（时间导数、积分、过渡、压摆、Laplace与Z域滤波器）及交叉事件（cross）等行为级描述语句。
- 第 5 章（Applications）：实践章节，涵盖共射放大器高阶效应、基本运算放大器、稳压器、QPSK调制解调器及分数N分频锁相环（PLL）的完整行为级建模实例。
- 附录 A 与 词汇/任务参考（Appendix A-C）：查阅语言关键字、系统任务、编译器指令及滤波器函数规格。

## 三、什么情况下应该按章调取本书？

当设计人员和AI在编写Verilog-A行为级模型时遇到模拟算子（如 ddt、idt、transition、slew）语法、Laplace/Z域滤波器建模、保守系统支路定义，或者需要参考锁相环、ADC/DAC等混合信号子系统行为级代码实例时，应当调用 `read_paper_section` 查阅本书。
