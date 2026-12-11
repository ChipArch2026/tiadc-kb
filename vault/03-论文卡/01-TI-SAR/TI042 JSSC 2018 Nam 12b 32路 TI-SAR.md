---
type: paper
status: 核心图文已读
review_stage: selected_original_pdf_pages_visually_verified
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2018
author: "Jae-Won Nam; Mohsen Hassanpourghadi; Aoyang Zhang; Mike Shuo-Wei Chen"

pdf_page: "1;3;5;7;12-14"
architecture: "32-way 4-b/cycle TI-SAR with dual-reference shifting and interpolation (DRSI)"
channels: 32
resolution_bits: 12
process: "65 nm CMOS"
power_scope: "Table II: 40.7mW***排除reference与clock driver；120.6mW**、225mW**均排除reference driver"
tags: [paper, ti-sar, core-reviewed, original-visual-checked]
aliases: ["TI-SAR 042 2018 核心图文文献卡", "TI-SAR 042 2018 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "交织时钟与时偏调节", "比较器与异步SAR", "CDAC与参考网络"]
mismatch_focus: ["timing_skew"]
paper_id: TI042
---
# A 12-Bit 1.6, 3.2, and 6.4 GS/s 4-b/Cycle Time-Interleaved SAR ADC With Dual Reference Shifting and Interpolation

> [!info] 阅读证据（2026-11-04）
> 已独立直接查看原始 PDF 第 5、12、14 页的实际渲染图及关键区域放大；当前卡升级为 **核心图文已读**，不等于全文精读或电路复现。

## 结构和时序证据
- **Fig. 4，PDF p.3 / 印刷 p.1767**：32 个 SAR 子 ADC 分 Cluster A–D（每簇 8 路）；片上被动差分传输线分配输入；÷4 及分簇 ÷8 时钟分配。系统 1.6/3.2/6.4 GS/s 对应不同通道启用模式。
- **Fig. 6–7，PDF p.5 / 印刷 p.1769**：差分 bootstrapped switch、采样电容、三级 delay tuning 与 floating MOS cap 的前台 timing-skew 校准；Fig. 7 给出两路 reference shifting DAC、双 preamp、resistive interpolation 与量化器。
- **Fig. 10，PDF p.7 / 印刷 p.1771**：sample、first/second SAR conversion 周期的两套 CDAC 与冗余切换，属于每周期 4 bit 决策的 DRSI 架构，不是传统单比较器每周期一位 SAR。
- **Fig. 6 的约 10 fs fine step** 为作者时钟调节电路特性；前台校准需外部 splitter/divider/buffer，不是连续后台数字自适应。

**PDF 第 5 页（Fig. 6–7）：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 测量与条件（Luna 草稿）
- **Fig. 18，PDF p.12 / 印刷 p.1776**：6.4 GS/s、fin=750 MHz、输出**抽取 513 倍**；校准前 SNDR/SFDR 34.73/40.47 dB，gain/offset 校准后 38.45/42.89 dB，全校准后 56.48/66.98 dB（图示各配置不同）。
- **Fig. 19，PDF p.12**：6.4 GS/s 下 fin=24.05 MHz 为 67.29/82.53 dB；fin=1.003 GHz 为 **58.4/68.2 dB**（SNDR/SFDR）。低频最高结果不能写成 1 GHz 的结果。
- **Fig. 20，PDF p.13**：单通道校准后 DNL +0.22/−0.23 LSB，INL +0.36/−0.36 LSB；**Fig. 21** 是功耗比例图，不是逐模块直接测得 mW。
- **Table II，PDF p.14 / 印刷 p.1778**：1.0-GHz 输入时 1.6/3.2/6.4 GS/s 对应 SNDR **65.3/64.91/58.4 dB**；SFDR **72.14/71.46/68.2 dB**；功耗 **40.7/120.6/225 mW**。**40.7 mW 排除参考及时钟驱动，120.6 mW 排除参考驱动，225 mW 带 ** 脚注，不含参考驱动功耗**；严禁当成三档完全同边界功耗比较。供电域不同：模拟 1.1 V / 数字 1.2 V / 输出 2.5 V。
- **Fig. 23，PDF p.14**：芯片面积 14.26 mm²，是图中芯片而非单个 ADC 子通道面积。

**PDF 第 12、14 页（Fig. 18–19；Table II）：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 仿真、实测和待核验
- Fig. 18–21 和 Table II 的性能按作者所标注的**芯片测量**记录；关于 preamp noise <100 μV rms 的正文属于**仿真**，不能写成实测。
- 需对原文 Fig. 6 delay fine step 的具体定义、Table II 三档功耗表注及校准设备范围再次原图确认；不得从 Fig. 21 直接按比例生成实测模块功耗。
- [[TI-SAR结构 042 2018 已核对核心图文]] · [[TI042 JSSC 2018 Nam 12b 32路 TI-SAR#TI042|TI042]] · 原图来源索引


## 2026-11-04 原始 PDF 关键页独立视觉复核

- **直接核实的原图**：原始 PDF p.5 Fig.6/7 为 bootstrapped sampler、clock-skew tuning 与 DRSI；p.12 Fig.18/19 为测量频谱；p.14 Table II 的 40.7mW 标 ***，120.6mW 与 225mW 均标 **；脚注明示 ** 不含 reference driver、*** 不含 reference 和 clock drivers。
- **范围/待办**：旧草稿写“225mW 表注排除项不明”已被原图纠正；Fig.10 时序仍需逐器件核对。
- **证据层级**：核心图文已读；选定关键页已直接目视，其他原有 Luna 记录保留为来源，不宣称全文所有 Fig./Eq. 均核验。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
