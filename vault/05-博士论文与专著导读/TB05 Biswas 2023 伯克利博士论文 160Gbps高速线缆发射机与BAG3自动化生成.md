---
type: thesis-book
tb_id: TB05
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "2023_Ayan_Biswas_160Gbps_Wireline_TX_BAG3_UCB_EECS-2023-213"
doc_kind: "博士论文"
primary_track: "gm_ID与模拟手工定量设计"
author: "Ayan Biswas"
institution: "UC Berkeley EECS"
year: "2023"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB05 Biswas 2023 伯克利博士论文 160Gbps高速线缆发射机与BAG3自动化生成

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Design Methodologies and Automated Generation of Ultra High Speed Wireline SerDes Transmitters*
- **作者与机构/出版方**：Ayan Biswas（UC Berkeley EECS, 2023）
- **所属核心赛道**：`gm_ID与模拟手工定量设计` · **文献类型**：`博士论文`
- **MCP 分章检索 `doc_id`**：`2023_Ayan_Biswas_160Gbps_Wireline_TX_BAG3_UCB_EECS-2023-213`

## 一、核心工程与学术价值

本书系统介绍了伯克利模拟发生器 BAG 3++ 框架及其在先进 FinFET 工艺下 160 Gbps NRZ 硅光/电线缆 SerDes 发射机自动化生成、电磁场与电路协同优化中的应用。重点探讨了高速 8:1 多路选择器（采用分流-串联电感峰化拓扑）、多相时钟交叉接口的时序对齐及 FFE 预加重技术。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **Chapter 1 & 2** (`Ch01` - `Ch05`): 深入讲解 Berkeley Analog Generator (BAG) 3++ 架构原理、OptDesigner 自动化电磁与电路协同优化流程。
- **Chapter 4** (`Ch04_Chapter_2.md` / `Ch04` 等): 聚焦高速 8:1 多路选择器设计，详述 UI 脉冲发生器与分流-串联电感（shunt-series peaking）带宽扩展拓扑。
- **Chapter 5 & 6** (`Ch05_Chapter_3.md` / `Ch15_Chapter_7.md`): 分析时钟交叉接口的数据与时钟边沿对齐、FFE 预加重游标（cursor）生成及完整发射机数据通路后仿真验证。
- **Chapter 7 & 8** (`Ch16_Chapter_8.md` 等): 实验室测试设置、PCB 设计（6层板）与总结展望。
- **致谢与参考文献** (`Ch17_Bibliography.md` 等): 建议跳过。

## 三、什么情况下应该按章调取本书？

当研究基于 Python 的模拟与混合信号自动化生成框架（BAG3++）、先进 FinFET 工艺下超高速（160Gbps）串行链路发射机（SerDes TX）架构、电感峰化（Inductive Peaking）带宽扩展技术或多相时钟对齐与 FFE 预加重电路设计时，应使用 read_paper_section 查询本书。
