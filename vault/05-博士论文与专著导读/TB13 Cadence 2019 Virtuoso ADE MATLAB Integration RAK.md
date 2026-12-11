---
type: thesis-book
tb_id: TB13
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "ade_matlab_integration_1"
doc_kind: "EDA技术手册"
primary_track: "混合信号建模与验证"
author: "Cadence & MathWorks"
institution: "Cadence Design Systems & The MathWorks"
year: "2019"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB13 Cadence 2019 Virtuoso ADE MATLAB Integration RAK

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Virtuoso ADE MATLAB Integration Rapid Adoption Kit*
- **作者与机构/出版方**：Cadence & MathWorks（Cadence Design Systems & The MathWorks, 2019）
- **所属核心赛道**：`混合信号建模与验证` · **文献类型**：`EDA技术手册`
- **MCP 分章检索 `doc_id`**：`ade_matlab_integration_1`

## 一、核心工程与学术价值

本手册全面介绍了 Cadence Virtuoso ADE 与 MATLAB 的集成方法，涵盖从交互式访问仿真结果、添加 MATLAB 表达式输出、数据挖掘（EvalType = all 与 point）到使用 cadence.Query 和 cadence.calculator 处理波形与多历史仿真数据的完整工作流与核心 API。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- 第1章：Virtuoso ADE MATLAB Integration Rapid Adoption Kit，介绍了集成环境要求与基本概念。
- 第2章：Returning Multiple Results from a MATLAB Function，讲解如何从 MATLAB 函数返回多个结果及高级数据挖掘。
- 核心实验章（Labs 1-3）：详细演示了在 ADE 输出中添加 MATLAB 表达式、按角点绘制波形以及在 MATLAB 中处理仿真数据库的实践。
- 示例章节（Examples）：提供了寻找最接近的扫描值、跨角点应用测量、星座图绘制及 3D 曲面图生成等实用代码示例。
- 附录与支持章：默认可跳过。

## 三、什么情况下应该按章调取本书？

当工程师需要在 Cadence Virtuoso ADE (Explorer/Assembler) 中使用 MATLAB 进行仿真数据后处理、自定义测量表达式、波形运算或多角点/扫描结果的数据挖掘时，应查阅本书。
