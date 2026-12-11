---
card_id: "ST140"
layer: "L2"
card_type: "structure_card"
title: "Fourth-order TI NS-SAR：跨通道 midway error feedback"
paper_id: "TI040"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "清华_孙楠_揭路"
calib_mode: "background"
primary_category: "TI-ADC整机与交织组织"
source: "tiadc-kb 0.9.0-preview.1"
---

# Fourth-order TI NS-SAR：跨通道 midway error feedback

> [!info] 阅读证据（2026-11-04）
> 已独立直接查看原始 PDF 第 153、156 页的实际渲染图及关键区域放大；当前卡升级为 **核心图文已读**，不等于全文精读或电路复现。 Fig.19 电容数量原文冲突仍存在。

## 原始 PDF 页面

**Fig. 17、19–21，PDF p.153 / 印刷 p.3391：反馈模型与多输入 summing preamp**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig. 27–30，PDF p.156 / 印刷 p.3394：配置对照频谱、功耗及 PVT**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 原理与图文证据（Luna 视觉草稿）
- **Fig. 17，PDF p.153**：四路 TI 的 logical phase 错位形成 midway residue feedback delay，作者示例反馈系数为 −0.0625z⁻⁴、0.5z⁻³、−1.5z⁻²、2z⁻¹；需依据论文的符号约定理解 NTF。
- **Fig. 19–21，同页**：10-bit CDAC 的残差采样电容与低增益 summing preamp 合并，再通过 analog bus 分发到其他通道；多输入差分前放减轻比较器 kickback。
- **冲突未解决**：Fig.19 图示 C1–C5，而相邻正文称“四个 RSC C1–C4”；不推断 C5 的真实用途，不把该卡当晶体管网表。
## 实测与范围
- **Fig.27，PDF p.156**：fin/fs=6/400 MHz，OSR4、2¹⁶ FFT points、64×平均；NS+linearity enhancement：70.4 dB SNDR/88 dB SFDR。仅 NS：62.8/64.4；仅交织：60.7/63.6。不同配置结果不可混同。
- **Fig.28，p.156**：总功耗 13 mW（preamp 5.9 / digital 4.0 / reference 1.9 / other analog 1.2 mW）；原型 1 V，BW 50 MHz；不是单一前放功耗。
- **Fig.29**：十颗器件、有限 VDD/温度 sweep；作者的“calibration-free”仅在验证条件内成立。
## 对照与未完成工作
- 与 ST134 比较 EF 与 CIFF 结构的功耗/反馈实现；不推断相互引用或演化。
- 必须复核 Fig. 19 C5 符号和 Fig. 25–26 线性化电路，Virtuoso 仿真、功耗分项复现均未做。

## 来源

TI040 JSSC 2019 Jie 400MSps 4路 TI-SAR · TI040 · 原图索引

## 2026-11-04 原始 PDF 关键页独立视觉复核

- **直接核实的原图**：原始 PDF p.153 Fig.19 直接可见 C1、C2、C3、C5、C4 共五个标注，而同页正文明确写 four residue sampling capacitors (C1–C4)；p.156 Fig.27–30 包含不同功能开关配置、功耗和测试对照。
- **范围/待办**：原文图文数量矛盾确证，不能推断 C5 的物理用途；Fig.25–26 未逐元件核验。
- **证据层级**：核心图文已读；选定关键页已直接目视，其他原有 Luna 记录保留为来源，不宣称全文所有 Fig./Eq. 均核验。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
## 结构导航与原论文（自动索引）

- **原论文**：TI040 JSSC 2019 Jie 400MSps 4路 TI-SAR；**总表**：TI040
- **功能分类**：TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、56GSps 参数增益采样保持前端、72GSps 层级交织采样前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
