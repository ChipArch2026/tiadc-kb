---
type: thesis-book
tb_id: TB06
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "2023_Zhongkai_Wang_SerDes_Clock_BAG_UCB_EECS-2023-36"
doc_kind: "博士论文"
primary_track: "混合信号建模与验证"
author: "Zhongkai Wang"
institution: "University of California, Berkeley"
year: "2023"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB06 Zhongkai Wang 2023 伯克利博士论文 SerDes时钟发生器与BAG自动生成技术

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Analog Generators for SerDes Clock Generation and Distribution*
- **作者与机构/出版方**：Zhongkai Wang（University of California, Berkeley, 2023）
- **所属核心赛道**：`混合信号建模与验证` · **文献类型**：`博士论文`
- **MCP 分章检索 `doc_id`**：`2023_Zhongkai_Wang_SerDes_Clock_BAG_UCB_EECS-2023-36`

## 一、核心工程与学术价值

本文系统研究了面向超高速SerDes收发器（>100Gbps/通道）的高能效时钟生成与分配网络设计，并基于伯克利模拟发生器（BAG）框架实现了全自动、工艺可移植的模拟电路与版图生成。论文重点探讨了全数字/混合模式锁相环（PLL）、亚采样锁相环（SSPLL）及其在200Gbps PAM-4发送器中的集成应用，大幅缩短了先进制程（FinFET）下的模拟电路设计周期。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **Chapter 1**: 绪论与SerDes时钟生成及分配的背景与挑战。
- **Chapter 2**: 基于BAG的自动化、工艺可移植PLL生成器设计与多工艺（TSMC 16nm、GF 14nm、Intel 22nm）实现。
- **Chapter 3**: 面向200Gb/s PAM-4 SerDes发送器的时钟分配网络架构与电路生成。
- **Chapter 4**: 用于200Gb/s PAM-4发送器的亚采样锁相环（SSPLL）与混合型Type-I SSPLL架构及三态积分路径设计。
- **Chapter 6**: 融合混合式亚采样PLL的200Gbps PAM-4发送器整体架构与实测性能。
- **致谢与附录**: 致谢与参考文献（Ch17）可跳过，附录A（VCO频率优化）可供参考。

## 三、什么情况下应该按章调取本书？

当需要查阅基于Python/BAG的模拟与版图自动生成方法、超低抖动亚采样锁相环（SSPLL）设计、或者200Gb/s PAM-4 SerDes发送器时钟分配网络时，可使用 read_paper_section 查阅本书。
