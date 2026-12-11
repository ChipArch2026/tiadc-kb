---
card_id: "CARD36B73FFDC8A9"
layer: "NAV"
card_type: "navigation"
title: "10 — 博士论文与经典专著导读（L2 导读卡 + L3 分章全文）"
paper_id: ""
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# 10 — 博士论文与经典专著导读（L2 导读卡 + L3 分章全文）

← 返回总入口 · 博论与专著看板 · L0 路由

> [!important] 先读导读卡，再按章取全文
> 每本书一张导读卡（必读章节、可跳过章节、什么问题该查这本书）。公开版不附全文；按 `docs/03` 挂载后，AI 可用 `list_theses_and_books` → `search_fulltext_sections` → `read_paper_section` 按节读取，单次只取几千字。UC Berkeley EECS 技术报告可在 EECS 网站免费下载。

## 一、TI-ADC 失配理论、超高速前端与数字校准

- `TB01` TB01 Stepanovic 2012 伯克利博士论文 TI-SAR校准技术 — TI-SAR 失配推导与后台校准（2.8 GS/s 65nm 原型）
- `TB15` TB15 El Chammas 2010 斯坦福博士论文 TI-ADC时间交织失配与背景校准技术 — 统计时偏检测与输入条件分析
- `TB02` TB02 Duan 2017 伯克利博士论文 超高速时间交织ADC与异步SAR校准 — 超高速宽带 TI-ADC 前端、层级交织与时钟
- `TB09` TB09 Jiang 2015 模拟辅助数字与数字辅助模拟IC设计导读 — 数字辅助模拟设计（Pipeline / TI-ADC 校准）
- `TB11` TB11 Wenbo Liu 2010 伊利诺伊大学博士论文 SAR ADC数字校准技术 — Sub-radix 冗余 SAR 的数字后台校准

## 二、时间域量化与 TDC

- `TB10` TB10 Henzler 2010 慕尼黑高教专著 时间数字转换器原理与架构 — 游标型、两步式、内插式 TDC 的量化与线性度（配合 TH05-电压时间混合与时间域交织ADC技术路线图）

## 三、gm/ID 查表设计

- `TB12` TB12 Jespers Murmann 2017 专著 gm过ID查表法与模拟CMOS系统化设计 — gm/ID 查表法（第 2–6 章为核心）

## 四、模拟电路自动化与机器学习 sizing

- `TB07` TB07 Zhaokai Liu 2025 伯克利博士论文 自动与工艺可移植ADC生成框架与SAR-VCO架构 — ADC / TI-SAR 自动生成
- `TB03` TB03 Settaluri 2022 伯克利博士论文 AutoCkt机器学习模拟电路自动sizing与版图寄生感知设计 — AutoCkt 强化学习 sizing
- `TB04` TB04 Hakhamaneshi 2022 伯克利博士论文 模拟电路图神经网络与强化学习优化 — BagNet 代理模型加速优化
- `TB05` TB05 Biswas 2023 伯克利博士论文 160Gbps高速线缆发射机与BAG3自动化生成 — 160 Gb/s 发射机与 BAG3 生成
- `TB06` TB06 Zhongkai Wang 2023 伯克利博士论文 SerDes时钟发生器与BAG自动生成技术 — 多相时钟与 SerDes 时钟生成
- `TB16` TB16 Li 2017 华盛顿大学硕士论文 PCAST 自动电容阵列综合与版图生成 — CDAC 电容阵列自动综合与共质心版图

## 五、行为级建模与 ADC 验证

- `TB08` TB08 FitzPatrick 1998 Analog Behavioral Modeling with the Verilog A Language — Verilog-A 行为级建模
- `TB13` TB13 Cadence 2019 Virtuoso ADE MATLAB Integration RAK — ADE 与 MATLAB 联合仿真（需 Cadence 支持账号获取原文）
- `TB14` TB14 Cadence 2023 模拟ADC验证与性能评估快速上手指南 RAK — ADC 频谱、ENOB/SNDR/SFDR 与相干采样验证流程（需 Cadence 支持账号获取原文）
