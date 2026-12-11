---
type: thesis-book
tb_id: TB04
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "2022_Kourosh_Hakhamaneshi_Pretraining_Agents_BagNet_UCB_EECS-2022-35"
doc_kind: "博士论文"
primary_track: "AIC模拟自动化与强化学习"
author: "Kourosh Hakhamaneshi"
institution: "UC Berkeley"
year: "2022"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB04 Hakhamaneshi 2022 伯克利博士论文 模拟电路图神经网络与强化学习优化

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Pre-training Agents for Design Optimization and Control*
- **作者与机构/出版方**：Kourosh Hakhamaneshi（UC Berkeley, 2022）
- **所属核心赛道**：`AIC模拟自动化与强化学习` · **文献类型**：`博士论文`
- **MCP 分章检索 `doc_id`**：`2022_Kourosh_Hakhamaneshi_Pretraining_Agents_BagNet_UCB_EECS-2022-35`

## 一、核心工程与学术价值

本博士论文聚焦于面向模拟集成电路设计自动化（Analog IC EDA）的机器学习与强化学习方法。论文系统性地探讨了如何利用大规模电路仿真数据与图神经网络（GNN）进行电路拓扑与器件尺寸的预训练，并提出了提升进化算法（EA）与贝叶斯优化（BO）采样效率的方法（如 JUMBO 算法），显著减少了昂贵 SPICE 仿真迭代次数，推动了 AI 驱动的模拟电路自动化综合。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **第3章（模拟尺寸优化与仿真引擎）**：阐述了基于 NGSPICE 与 BAG（Berkeley Analog Generator）的黑盒仿真评估引擎与模拟电路sizing问题定义。
- **第4章（进化算法采样效率提升）**：详细介绍了结合神经网络代理模型与演化算法（Evolutionary Algorithms）加速模拟电路尺寸优化的算法架构与实验验证。
- **第5章（电路模型预训练与微调）**：核心章节，深入探讨了将电路图结构转换为图神经网络（GNN）并进行自监督/预训练，以实现向未见拓扑泛化的建模方法。
- **第6章（贝叶斯优化预训练 JUMBO）**：提出了利用预训练神经网络加速贝叶斯优化的 JUMBO 算法，推导了相关理论分析及电路设计应用结果。
- **致谢与附录章（如第30章参考文献）**：属于辅助部分，可根据具体文献查阅需要选择性跳过。

## 三、什么情况下应该按章调取本书？

当在研究模拟电路自动化综合（Automated Analog Sizing）、图神经网络（GNN）在电路拓扑表征中的应用、或如何利用预训练和贝叶斯优化（如 JUMBO 算法）减少 SPICE 仿真次数时，应当调用 `read_paper_section` 查询本书。
