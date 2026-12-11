---
type: paper
status: 核心图文已读
review_stage: selected_original_pdf_pages_visually_verified
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2018
author: "Chi-Hang Chan; Yan Zhu; Wai-Hong Zhang; Seng-Pan U; Rui Paulo Martins"

pdf_page: "1;3-5;7-10"
architecture: "2-way 1-then-2-b/cycle SAR with precharge reduction scheme (PRS)"
fs_gss: 2.4
resolution_bits: 7
channels: 2
process: "28 nm CMOS"
sndr_db: 40.05
sfdr_db: 54.34
power_mw: 5
power_scope: "0.9V整颗ADC实测，含片上后台offset calibration；各模块功耗比例为仿真估算"
tags: [paper, ti-sar, core-reviewed, original-visual-checked]
aliases: ["TI-SAR 045 2018 核心图文文献卡", "TI-SAR 045 2018 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "background"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
circuit_modules: ["TI-ADC整机与交织组织", "数字校准与失配修正", "比较器与异步SAR", "CDAC与参考网络"]
mismatch_focus: ["offset_mismatch"]
paper_id: TI045
---
# A Two-Way Interleaved 7-b 2.4-GS/s 1-Then-2 b/Cycle SAR ADC With Background Offset Calibration

> [!info] 阅读证据（2026-11-04）
> 已独立直接查看原始 PDF 第 3、9、10 页的实际渲染图及关键区域放大；当前卡升级为 **核心图文已读**，不等于全文精读或电路复现。 面积原文矛盾已证实。

## 架构及关键图
- 2-way TI，每路 1.2 GS/s，总 2.4 GS/s，7-bit；第一 SAR 周期 1 bit，随后三轮各 2 bit。Fig. 3 中包含双差分 DAC（DAC1/2）、三个动态 comparator、bootstrapped switch、SAR/PRS 控制、后台 offset calibration。
- **Fig. 3，PDF p.3**：1-then-2 b/cycle 转换/相位；**Fig. 4，p.4**：conventional Vcm-based vs PRS 的 CDAC 电容切换；**Fig. 5–6，p.5**：PRS 控制和 **switching energy 的计算比较，不是整机实测功耗**。
- **Fig. 9，PDF p.7**：comparator C3 的后台 offset correction，QP2/QP3 不一致驱动 UP/DOWN counter 与 R-2R DAC，采样期间更新校准电压，无专用额外校准周期；作者称 DAC 理想 14 mV step、非理想后 ±20 mV 校准范围。
- **Fig. 10/12，PDF p.8**：SC dynamic register、DAC 局部 layout；局部布局图不意味着整条时钟或供电网络已复现。

**PDF 第 3 页（Fig. 3）：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 硅片结果与非测量项目
- **Fig. 16(a)，PDF p.9**：2.4 GS/s、fin=1.19 GHz、输出抽取 **125×**，SNR 40.4 dB、SNDR 40.05 dB、SFDR 54.34 dB，为论文所报实测频谱；Fig. 16(b) 是输入频率 sweep，不应把每个点都当同等条件的保证值。
- **Fig. 15，PDF p.9**：五颗样片做温度/输入共模/供电变化扫描；约 10 MHz 低频测量与近 Nyquist 频谱不可混用。Fig. 17 为温度 DNL。
- **Table I，PDF p.10**：28 nm、0.9 V、7 bit、2.4 GS/s、SNDR@Nyq 40.05 dB、input capacitance 64 fF、总功耗 **5.0 mW**，**包含片上 background offset calibration**。
- 正文/照片区声称 active area **0.043 mm²**，但 Table I 记录为 **0.0043 mm²**（据 Luna 草稿转写）；**不解决为某一数值，表中文字已放大核实，论文内部仍存矛盾**。
- 功耗 breakdown “analog 40%、SAR logic 29%、DAC switching 4%、clock 21%、calibration 6%”是 **仿真估算**；“offset well calibrated 时校准 <300 μW”是特定工作状态的作者说法，不是任意输入下固定能耗。
- **Fig. 2 Monte Carlo / Fig. 13 extraction/mismatch** 为仿真和后仿分析，不能当作 Fig. 15–17 的硅后测量。

**PDF 第 9、10 页（Fig. 15–17；Table I）：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 待验证
- 二次直接看 PDF p.9–10 核对 **0.0043 vs 0.043 mm²** 到底是正文与表格的自相矛盾、排版/单位错还是草稿转写问题；在未确认前保留两个数字及来源。
- 对 Fig. 9 校准 step、电容 PRS 详细相序逐节点回到原图；无 Virtuoso 网表或实际复现。
- [[TI-SAR结构 045 2018 已核对核心图文]] · [[TI045 JSSC 2018 Chan 2.4GSps 7b 2路 TI-SAR#TI045|TI045]] · 原图来源索引


## 2026-11-04 原始 PDF 关键页独立视觉复核

- **直接核实的原图**：原始 PDF p.3 Fig.3 支持 2-way 1-then-2 b/cycle；p.9 VII.Measurement Results 正文写 active area 0.043 mm²，p.10 Table I 的 This work 列 Area(mm²) 却为 0.0043，原文数值矛盾已直接视觉确认。
- **范围/待办**：两面积数字均保留，不推断笔误；Fig.4/5 PRS 与 Fig.9 offset-calibration 时序仍需逐图复核。
- **证据层级**：核心图文已读；选定关键页已直接目视，其他原有 Luna 记录保留为来源，不宣称全文所有 Fig./Eq. 均核验。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
