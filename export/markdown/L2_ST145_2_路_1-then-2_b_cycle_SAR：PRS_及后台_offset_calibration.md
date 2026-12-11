---
card_id: "ST145"
layer: "L2"
card_type: "structure_card"
title: "2 路 1-then-2 b/cycle SAR：PRS 及后台 offset calibration"
paper_id: "TI045"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
calib_mode: "background"
primary_category: "TI-ADC整机与交织组织"
source: "tiadc-kb 0.9.0-preview.1"
---

# 2 路 1-then-2 b/cycle SAR：PRS 及后台 offset calibration

> [!info] 阅读证据（2026-11-04）
> 已独立直接查看原始 PDF 第 3、9、10 页的实际渲染图及关键区域放大；当前卡升级为 **核心图文已读**，不等于全文精读或电路复现。 面积原文矛盾已证实。

## 原始 PDF 页面

**Fig.3，PDF p.3：DAC1/2、3 comparators、1+2+2+2 判决相位**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.15–17，PDF p.9：实测 PVT 和 1.19 GHz 频谱**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Table I，PDF p.10：5mW、输入电容与面积矛盾**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 架构与校准
- **Fig.3，PDF p.3**：双路 TI，每通道 1.2 GS/s；两组差分 CDAC 与三比较器完成先 1 bit、后三轮 2 bit 判决。采用 bootstrap 采样，PRS 避免额外预充电相位。
- **Fig.4–6，PDF p.4–5**：电容翻转及 switching-energy 模型；Fig.6 是**计算/比较**而非实际测得的开关功耗。
- **Fig.9，PDF p.7**：C3 comparator 校准依靠 QP2/QP3 不一致作为方向信息，经 UP/DOWN counter、R-2R DAC 调整；电压在采样期间更新。作者给理想步长约 14 mV、非理想范围 ±20 mV。
## 性能与争议
- **Fig.16(a)，PDF p.9**：2.4 GS/s、fin=1.19 GHz、125× decimation，实测 SNR 40.4、SNDR 40.05、SFDR 54.34 dB。
- **Table I，p.10**：5 mW 整芯片，包括 on-chip background offset calibration；功耗 breakdown 的百分比是**仿真估算**。作者提到良好校准状态时校准 <300 μW，不能作为全输入恒定功耗。
- **面积矛盾（待独立复核）**：Luna 记录 Table I = 0.0043 mm²、正文 active area = 0.043 mm²；不选择其一，也不推断小数点笔误。
- Fig.2 Monte Carlo、Fig.13 mismatch/extraction 是仿真；Fig.15–17 才是论文报告的测量。
## 结构对照与复现状态
- 与 ST142 对照 multi-bit/cycle 实现，**不表示历史传承**。
- 需再对 PDF p.9–10 核实面积表格/正文，量化 offset calibration 更新率、PRS 开关时序，未进行 transistor-level 仿真。

## 来源

TI045 JSSC 2018 Chan 2.4GSps 7b 2路 TI-SAR · TI045 · 原图索引

## 2026-11-04 原始 PDF 关键页独立视觉复核

- **直接核实的原图**：原始 PDF p.3 Fig.3 支持 2-way 1-then-2 b/cycle；p.9 VII.Measurement Results 正文写 active area 0.043 mm²，p.10 Table I 的 This work 列 Area(mm²) 却为 0.0043，原文数值矛盾已直接视觉确认。
- **范围/待办**：两面积数字均保留，不推断笔误；Fig.4/5 PRS 与 Fig.9 offset-calibration 时序仍需逐图复核。
- **证据层级**：核心图文已读；选定关键页已直接目视，其他原有 Luna 记录保留为来源，不宣称全文所有 Fig./Eq. 均核验。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
## 结构导航与原论文（自动索引）

- **原论文**：TI045 JSSC 2018 Chan 2.4GSps 7b 2路 TI-SAR；**总表**：TI045
- **功能分类**：比较器与异步SAR、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
