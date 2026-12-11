---
card_id: "ST142"
layer: "L2"
card_type: "structure_card"
title: "32 路四位每周期 DRSI SAR：双参考移位与插值"
paper_id: "TI042"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "TI-ADC整机与交织组织"
source: "tiadc-kb 0.9.0-preview.1"
---

# 32 路四位每周期 DRSI SAR：双参考移位与插值

> [!info] 阅读证据（2026-11-04）
> 已独立直接查看原始 PDF 第 5、12、14 页的实际渲染图及关键区域放大；当前卡升级为 **核心图文已读**，不等于全文精读或电路复现。

## 原始 PDF 页面

**Fig.6–7，PDF p.5 / 印刷 p.1769：自举开关、时钟调节与 DRSI**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.18–19，PDF p.12 / 印刷 p.1776：校准前后和频谱条件**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Table II，PDF p.14 / 印刷 p.1778：不同速率的性能与功耗表注**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 电路结构与时钟
- **Fig.4，PDF p.3**：32× SAR 组成 4 clusters，每组 8 lane，传输线差分输入分配；÷4、分簇 ÷8 相位网络降低同时采样负载。
- **Fig.6–7，PDF p.5**：差分 bootstrap 开关和三段 delay tuner；DRSI 由两套 CDAC、reference shifting、preamp 与电阻插值构成每周期四位量化。调相量级约 10 fs 是作者给定步进，**前台校准需额外外部时钟/分路链**。
- **Fig.10，PDF p.7**：两个 conversion cycle 中的参考移位与冗余电容切换，不等价于经典 1 bit/cycle SAR。
## 测试与功耗边界
- **Fig.18，PDF p.12**：6.4 GS/s、fin 750 MHz、513× 输出抽取；gain/offset 及 skew 前后台处理组合不同，最终全校准为 SNDR 56.48 / SFDR 66.98 dB。
- **Fig.19，p.12**：6.4 GS/s、fin 1.003 GHz 为 58.4/68.2 dB；fin 24.05 MHz 为 67.29/82.53 dB。
- **Table II，p.14**：1.6/3.2/6.4 GS/s 对应 40.7/120.6/225 mW；第一档**不含参考及时钟驱动**、第二档**不含参考驱动**，第三档表注口径需复核；不能以这三个数直接求公平的功耗缩放。
- Fig.21 是功耗占比，非各模块实测功耗。前放小于 100 μV rms 的噪声为**仿真**。
## 结构关系
- 与 ST145 并列比较多位/cycle：DRSI 有双参考移位和插值；ST145 则为 1-then-2 b/cycle + PRS。**不是同一电路或已证明的演化路线**。
- 尚未复现时钟、电容布局与完整测试。

## 来源

TI042 JSSC 2018 Nam 12b 32路 TI-SAR · TI042 · 原图索引

## 2026-11-04 原始 PDF 关键页独立视觉复核

- **直接核实的原图**：原始 PDF p.5 Fig.6/7 为 bootstrapped sampler、clock-skew tuning 与 DRSI；p.12 Fig.18/19 为测量频谱；p.14 Table II 的 40.7mW 标 ***，120.6mW 与 225mW 均标 **；脚注明示 ** 不含 reference driver、*** 不含 reference 和 clock drivers。
- **范围/待办**：旧草稿写“225mW 表注排除项不明”已被原图纠正；Fig.10 时序仍需逐器件核对。
- **证据层级**：核心图文已读；选定关键页已直接目视，其他原有 Luna 记录保留为来源，不宣称全文所有 Fig./Eq. 均核验。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
## 结构导航与原论文（自动索引）

- **原论文**：TI042 JSSC 2018 Nam 12b 32路 TI-SAR；**总表**：TI042
- **功能分类**：比较器与异步SAR、TI-ADC整机与交织组织、交织时钟与时偏调节
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 043 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
