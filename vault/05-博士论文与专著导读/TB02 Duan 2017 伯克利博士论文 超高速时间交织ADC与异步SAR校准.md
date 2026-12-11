---
type: thesis-book
tb_id: TB02
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "2017_Yida_Duan_Ultra_High_Speed_TI_ADC_UCB_EECS-2017-10"
doc_kind: "博士论文"
primary_track: "TI-ADC失配与校准理论"
author: "Yida Duan"
institution: "University of California, Berkeley"
year: "2017"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB02 Duan 2017 伯克利博士论文 超高速时间交织ADC与异步SAR校准

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Design Techniques for Ultra-High-Speed Time-Interleaved Analog-to-Digital Converters (ADCs)*
- **作者与机构/出版方**：Yida Duan（University of California, Berkeley, 2017）
- **所属核心赛道**：`TI-ADC失配与校准理论` · **文献类型**：`博士论文`
- **MCP 分章检索 `doc_id`**：`2017_Yida_Duan_Ultra_High_Speed_TI_ADC_UCB_EECS-2017-10`

## 一、核心工程与学术价值

本文系统研究了面向100Gbps/400Gbps光纤收发器的超高速、低/中分辨率时间交织ADC（TI-ADC）设计。提出了超越传统开关型采样带宽限制的共源共栅（Cascode）采样网络与分级时间交织（Hierarchical Time-Interleaving）架构优化方法；针对异步SAR子ADC中比较器亚稳态引起的闪烁码（Sparkle-codes）问题，创新性地提出并实现了一种高效的后端亚稳态纠错技术。通过65nm与28nm两次流片验证了12.5GS/s及46GS/s超高速、宽带宽、无闪烁码的TI-ADC原型。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **Chapter 1 (Introduction)**：介绍超高速TI-ADC在光纤通信与高带宽应用中的背景、面临的带宽瓶颈及亚稳态挑战。
- **Chapter 2 (High-speed sampling)**：核心掌握开关型与共源共栅型（Cascode-based）T&H电路原理、非理想性消除（电荷注入、馈通）及分级时间交织网络优化。
- **Chapter 3 (High-speed power-efficient sub-ADC)**：深入剖析异步SAR子ADC、比较器亚稳态与闪烁码机理，重点掌握后端亚稳态纠错算法与统计分析。
- **Chapter 4 (6b 40GS/s hierarchically time-interleaved asynchronous SAR ADC)**：学习46GS/s超高速TI-ADC系统的整体架构、时钟分频/相位插值电路及实测结果。
- **Chapter 5 (Conclusion) & Bibliography**：致谢、总结与参考文献，可直接跳过。

## 三、什么情况下应该按章调取本书？

当需要研究超高速时间交织ADC（TI-ADC）的共源共栅采样前端设计、分级时间交织采样网络架构优化，或解决异步SAR比较器亚稳态与闪烁码（Sparkle-codes）后端纠错问题时，应当通过 read_paper_section 查询本书。
