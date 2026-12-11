---
type: thesis-book
tb_id: TB15
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "thesis_manar-augmented"
doc_kind: "博士论文"
primary_track: "TI-ADC失配与校准理论"
author: "Manar El-Chammas"
institution: "Stanford University"
year: "2010"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB15 El Chammas 2010 斯坦福博士论文 TI-ADC时间交织失配与背景校准技术

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Background Calibration of Timing Skew in Time-Interleaved A/D Converters*
- **作者与机构/出版方**：Manar El-Chammas（Stanford University, 2010）
- **所属核心赛道**：`TI-ADC失配与校准理论` · **文献类型**：`博士论文`
- **MCP 分章检索 `doc_id`**：`thesis_manar-augmented`

## 一、核心工程与学术价值

本文系统研究了时间交织ADC（TI-ADC）中的采样时间偏斜（Timing Skew）、失调与增益失配理论，提出了基于统计相关的后台时间偏斜校准算法，并在65nm CMOS工艺下实现了5-bit 12 GS/s超低功耗Flash ADC原型，验证了校准算法可提升12 dB动态性能，是TI-ADC背景校准领域的经典文献。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **第1-2章（导论与时间交织ADC建模）**：建立TI-ADC的时域与频域分析模型，推导失调、增益和时间偏斜引起的杂散及SNR恶化公式。
- **第3章（时间偏斜抑制与背景校准算法）**：核心章节，详细推导基于统计相关的后台时间偏斜校准算法、收敛速度条件及输入信号要求。
- **第4-5章（架构优化与晶体管级电路设计）**：分析动态比较器功耗模型、优化框架，深入剖析Bootstrapped T/H、动态比较器、Wallace编码器与可变延迟线（Delay Line）的设计。
- **第6章（测试结果）**：给出12 GS/s原型芯片的测得DNL/INL、校准收敛曲线、SNDR改善以及与其他高性能ADC的对比。
- **附录 A-E（数学推导与补充）**：推导平稳循环平稳信号（WSCS）、比较器功耗模型、晶体管级比较器优化及剩余时间抖动。

## 三、什么情况下应该按章调取本书？

当设计高速时间交织ADC（TI-ADC）并需要推导或实现基于统计相关的后台时间偏斜（Timing Skew）校准算法、分析随机抖动与失配对SNDR的影响、或参考高速低功耗Flash ADC与可变延迟线电路实现时，应当用 read_paper_section 查阅此书。
