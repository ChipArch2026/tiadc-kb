---
type: thesis-book
tb_id: TB11
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "Liu_Wenbo"
doc_kind: "博士论文"
primary_track: "TI-ADC失配与校准理论"
author: "Wenbo Liu"
institution: "University of Illinois at Urbana-Champaign"
year: "2010"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB11 Wenbo Liu 2010 伊利诺伊大学博士论文 SAR ADC数字校准技术

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*LOW-POWER HIGH-PERFORMANCE SAR ADC DESIGN WITH DIGITAL CALIBRATION TECHNIQUES*
- **作者与机构/出版方**：Wenbo Liu（University of Illinois at Urbana-Champaign, 2010）
- **所属核心赛道**：`TI-ADC失配与校准理论` · **文献类型**：`博士论文`
- **MCP 分章检索 `doc_id`**：`Liu_Wenbo`

## 一、核心工程与学术价值

本文系统阐述了基于广义码域线性均衡框架的三种高性能逐次逼近寄存器（SAR）ADC数字后台校准技术：扰动法（Perturbation-based）、比特位相关法（Bit-wise correlation-based）以及面向时间交织SAR ADC阵列的自适应数字均衡法。有效去除了电容DAC失配和通道失配，实现了极高的FoM与能效。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **Ch02 架构与设计挑战**：梳理了奈奎斯特ADC转换算法、SAR架构及静态/动态误差来源（DAC失配、失调）。
- **Ch03 广义码域线性均衡**：建立SAR ADC的广义码域线性均衡与DAC失配数字可校正性理论，推导子基数2（Sub-radix-2）架构及冗余设计原则。
- **Ch04 扰动法数字后台校准**：提出基于线性系统叠加原理的扰动法校准，给出12位45-MS/s原型芯片设计细节及DTC（Dynamic Threshold Comparison）动态阈值比较技术。
- **Ch05 比特位相关数字校准**：探讨基于伪随机噪声（PN）与输入信号统计独立的比特位相关校准算法及转接曲线解释。
- **Ch06 时间交织SAR ADC阵列与自适应均衡**：分析8位600-MS/s 10路时间交织SAR ADC的通道失配误差（增益、失调、非线性），提出自适应数字均衡与双环DLL时钟生成技术。
- **跳过建议**：致谢、附录及参考文献章可默认跳过。

## 三、什么情况下应该按章调取本书？

当需要查阅SAR ADC中电容DAC失配的数字后台校准算法（如扰动法、比特位相关法）、子基数2冗余设计原理，或是时间交织SAR ADC（TI-SAR）通道失配均衡与双环DLL设计时，应使用 read_paper_section 查询本书。
