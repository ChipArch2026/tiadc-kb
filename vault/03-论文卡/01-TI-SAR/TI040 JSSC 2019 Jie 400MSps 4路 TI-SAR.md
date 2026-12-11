---
type: paper
status: 核心图文已读
review_stage: selected_original_pdf_pages_visually_verified
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2019
author: "Lu Jie; Boyi Zheng; Michael P. Flynn"

pdf_page: "148; 153; 156-157"
architecture: "4-way midway error-feedback fourth-order TI NS-SAR"
fs_gss: 0.4
channels: 4
process: "40 nm CMOS"
sndr_db: 70.4
sfdr_db: 88
power_mw: 13
power_scope: "整颗ADC，1 V；包含preamp 5.9、digital 4.0、reference 1.9及其他analog 1.2mW"
tags: [paper, ti-sar, core-reviewed, original-visual-checked]
aliases: ["TI-SAR 040 2019 核心图文文献卡", "TI-SAR 040 2019 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "清华_孙楠_揭路"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["dac_or_interstage_nonlinearity"]
paper_id: TI040
---
# A Calibration-Free Time-Interleaved Fourth-Order Noise-Shaping SAR ADC

> [!info] 阅读证据（2026-11-04）
> 已独立直接查看原始 PDF 第 153、156 页的实际渲染图及关键区域放大；当前卡升级为 **核心图文已读**，不等于全文精读或电路复现。 Fig.19 电容数量原文冲突仍存在。

## 系统与电路原图线索
- 4 路交织，各路 10-bit CDAC，通过不同 SAR bit-cycling logical phases 把中途量化 residue 反馈到后续通道，**利用交织天然时延形成第四阶 NTF**。作者称 calibration-free，指原型测试方案而非所有工艺和角落的数学保证。
- **Fig. 17，PDF p.153 / 印刷 p.3391**：P1–P4 conversion phases、Qe1–Qe4、示例反馈项 −0.0625z⁻⁴ / 0.5z⁻³ / −1.5z⁻² / 2z⁻¹（必须与原图结构、符号约定一起引用）。
- **Fig. 19–21，同页**：residue-sampling capacitor 与当前 CDAC 通过低增益 summing pre-amplifier、shared analog bus 合并，后接 comparator；Fig. 20 给 virtual CDAC 等效；Fig. 21 为多输入差分前放。
- **未决冲突**：Fig. 19 画出 C1–C5，而相邻正文称四个 RSC（C1–C4）。保留两种原始描述，**不推断 C5 对应何种物理电容**，待独立看图和上下文核实。

**Fig. 17、19–21 原始 PDF 第 153 页：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 实测与统计（Luna 草稿摘录）
- **Fig. 27，PDF p.156 / 印刷 p.3394**：fin=6.0 MHz、fs=400 MS/s、OSR=4、FFT 2¹⁶ points、64× averaged；NS+linearity enhancement 开启：ENOB 11.4 bit、SNDR 70.4 dB、SFDR 88.0 dB；仅 NS：SNDR 62.8 / SFDR 64.4 dB；仅 interleaving：SNDR 60.7 / SFDR 63.6 dB。是不同开启配置，不能混成同一结果。
- **Fig. 28，同页**：DR 71.7 dB。13.0 mW 由 preamp 5.9、digital 4.0、reference 1.9、other analog 1.2 mW 组成；外部仪器功耗不计。
- **Fig. 29–30，同页**：10 颗芯片平均 SNDR>69 dB、SFDR>84 dB；preamp VDD ±10% 时 SNDR 变化<0.3 dB、0–70°C <1.4 dB；active area 约 0.06 mm²。
- **Table I，PDF p.157 / 印刷 p.3395**：0.061 mm²、400 MS/s、50 MHz BW、1 V、13 mW、FoMW 48.1 fJ/step；比较表的不同架构/带宽不得横向排名。

**Fig. 27–30 原始 PDF 第 156 页：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 尚待检查的边界
- Fig. 25–26 的 linearity enhancements 与切换寄生机制未完整追踪；不能因 Fig. 27 有增强前后曲线就反推出具体 DEM/预充电时序。
- Fig. 19 的 C1–C5 与正文 RSC 四只矛盾未解决；不依据题名“calibration free”声称所有 mismatch 都天然消除。
- [[TI-SAR结构 040 2019 已核对核心图文]] · [[TI040 JSSC 2019 Jie 400MSps 4路 TI-SAR#TI040|TI040]] · 原图来源索引


## 2026-11-04 原始 PDF 关键页独立视觉复核

- **直接核实的原图**：原始 PDF p.153 Fig.19 直接可见 C1、C2、C3、C5、C4 共五个标注，而同页正文明确写 four residue sampling capacitors (C1–C4)；p.156 Fig.27–30 包含不同功能开关配置、功耗和测试对照。
- **范围/待办**：原文图文数量矛盾确证，不能推断 C5 的物理用途；Fig.25–26 未逐元件核验。
- **证据层级**：核心图文已读；选定关键页已直接目视，其他原有 Luna 记录保留为来源，不宣称全文所有 Fig./Eq. 均核验。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
