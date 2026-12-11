---
card_id: "CARDC030C57927E0"
layer: "NAV"
card_type: "navigation"
title: "采样前端技术时间线"
paper_id: ""
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# 采样前端技术时间线

> [!warning] 时间顺序不是继承证明
> 本页是现有论文的**技术对照与阅读顺序**，不代表这些工作是最早提出，也不代表后来论文直接继承或引用前一篇。真实演化链须逐项核查作者引用、结构和改进点。

| 年份 | 结构卡 | 主要机制 | 证据与范围 |
|---|---|---|---|
| 2006 | TI078 双采样流水前端 | 两级采样与double-sampled子ADC缓解高速时偏负载 | JSSC 2006 PDF p.4 Fig.6，**非SAR** |
| 2010 | TI070 全速SHA + Flash | 单个40GS/s S/H后四路4bit Flash | JSSC 2010 PDF p.2 Fig.1，**非SAR** |
| 2014 | TI054 Master/Slave T&H | 2×2层级T/H，复用MDAC降低采样前端工作压力 | JSSC 2014 PDF p.2 Fig.1，**非SAR** |
| 2016 | TI052 inline-demux采样与feedthrough补偿 | inline-demux和feedthrough补偿，后端SAR；含多原型 | TI052，原图见结构卡 |
| 2018 | TI043 16路直接采样与feedthrough补偿 | 16个直接前级采样器分配到64路SAR、并进行时偏补偿 | TI043，Fig.6/7 |
| 2019 | 56GSps 参数增益采样保持前端 | 利用 track/hold 等效电容变化；分时 buffer | Sun JSSC Fig. 2、Table III、Fig. 10；结构及仿真条件见卡片 |
| 2023 | 38GSps 低占空比加速自举采样开关 | 缩短自举建立时间，并研究后级残差建立 | TI029；38GS/s Pipeline-SAR |
| 2025 | TI005 公共首级T/H前端 | 独立的采样前端原型，不含后级完整量化器 | JSSC 2025 PDF p.4 Fig.4；前端-only |
| 2025 | 72GSps 层级交织采样前端 | 16 路首级采样后接 64 路子 ADC；72GSps 双路径自举采样开关与 72GSps 交叉耦合线性化输入缓冲 | ISSCC 24.5 Fig. 24.5.1–2；整芯片测量与电路仿真分开 |
| 2026 | 12GSps 层级共享欠采样前端 | 公共首级采样、被动共享、分支建立 | Liu CICC Fig. 2、4；整机欠采样结果及假设见卡片 |

可比较的问题：输入看到多少高速采样支路、采样电容及寄生、信号衰减、各支路建立时间、时钟复杂度、幅频和时偏不匹配。这些论文的应用、采样率与校准边界不同，不能直接排名；书目引用与技术对照必须区分。延伸查看 跨架构问题图、前端引用图、29篇非SAR架构原图对照。

电路结构库：使用入口 · 关系图
