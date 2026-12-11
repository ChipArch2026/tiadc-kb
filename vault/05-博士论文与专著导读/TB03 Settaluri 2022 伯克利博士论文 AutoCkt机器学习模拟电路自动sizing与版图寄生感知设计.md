---
type: thesis-book
tb_id: TB03
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "2022_Keertana_Settaluri_AutoCkt_ML_ASIC_UCB_EECS-2022-27"
doc_kind: "博士论文"
primary_track: "AIC模拟自动化与强化学习"
author: "Keertana Settaluri"
institution: "University of California, Berkeley"
year: "2022"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB03 Settaluri 2022 伯克利博士论文 AutoCkt机器学习模拟电路自动sizing与版图寄生感知设计

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Practical Solutions to Accelerating ASIC Design Development Using Machine Learning*
- **作者与机构/出版方**：Keertana Settaluri（University of California, Berkeley, 2022）
- **所属核心赛道**：`AIC模拟自动化与强化学习` · **文献类型**：`博士论文`
- **MCP 分章检索 `doc_id`**：`2022_Keertana_Settaluri_AutoCkt_ML_ASIC_UCB_EECS-2022-27`

## 一、核心工程与学术价值

本论文系统研究了基于强化学习（RL）和图卷积神经网络（GCNN）的模拟集成电路自动化设计与优化方法（AutoCkt）。重点解决了模拟电路拓扑尺寸分配（sizing）、非线性电路设计（如比较器、环形放大器）、寄生参数感知（Layout Parasitics）及后硅失效缺陷检测等核心痛点，实现了多拓扑高效、自动化及可解释的电路参数探索，是模拟IC自动化（Analog EDA与ML结合）领域的里程碑式著作。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- Chapter 1: 绪论与ASIC设计自动化背景，梳理了模拟设计效率瓶颈与传统工具局限。
- Chapter 2: 深入讲解基于强化学习（PPO）的良定义模拟拓扑尺寸分配方法（AutoCkt），涵盖TIA、运放、LDO实例与可解释性分析。
- Chapter 3: 进一步拓展至寄生敏感拓扑（如折叠共源共栅放大器），分析原理图训练向版图寄生提取（PEX）的迁移与泛化能力。
- Chapter 4: 探讨非线性电路拓扑的RL设计，包括Strong-arm比较器与环形放大器（RAMP）的复杂非线性约束与优化。
- Chapter 5-6: 分别讲解基于图卷积神经网络（GCNN）的模拟子电路聚类以及基于CNN的版图良率缺陷检测。
- Chapter 7 & Bibliography: 总结与参考文献，致谢与参考文献章可跳过。

## 三、什么情况下应该按章调取本书？

当研究模拟电路自动化设计（Analog sizing）、基于强化学习（PPO/RL）的电路自动优化框架、版图寄生对电路性能影响的机器学习补偿，或图神经网络在模拟网表子电路聚类应用时，应重点检索和查询本书。
