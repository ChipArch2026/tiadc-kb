---
type: ic_structure
structure_id: "ST243"
category: "采样与自举开关"
year: 2018
venue: JSSC
process: "14 nm FinFET"
source_paper: "[[TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR]]"
status: 已核对核心图文
aliases: ["Kull direct sampler", "feedthrough compensation", "16-way direct sampling"]
contains: []
part_of: ["ST143"]
compares_with: []
derived_from: []
relation_status: "为 ST143 论文内部组成部分，无额外演化主张"
tags: [电路结构, ti-sar, 采样开关, core-reviewed]
module_types: ["采样与自举开关"]
paper_id: TI043
arch_family: "ti_sar"
signal_domain: "voltage"
calib_mode: "calibration_free_or_uncalibrated"
venue_group: "JSSC"
research_group: "其他高校与工业界"
mismatch_focus: ["none_or_single_channel"]
topology_note: "直接采样开关与源跟随接口"
---
# TI043｜16路直接采样、feedthrough 补偿和 PMOS source follower

**图源**：Kull et al., JSSC 2018, PDF p.3，印刷 p.3510，Fig.6；连接关系按原图辨认并结合正文（模型非实际 Spectre 实验）。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 节点 / 电路级读图
- 差分输入 \(V_{IP},V_{IN}\) 经 **M1、M2** NMOS 开关采到保持电容 \(C_{s1},C_{s2}\)；控制信号为对应的 \(\mathrm{ck}_{16}\) 采样短脉冲。
- **M3/M4** 是作者明确说明的 feedthrough compensation transistors；通过反相耦合对消跟踪节点上的输入电压跳变注入。图旁相邻时钟控制 M5 涉及跨相，尚不擅自细化其完整状态。
- PMOS **M6–M9 source follower** 将保持的差分电压驱动后续 4 个 SAR/CDAC 并做共模电平搬移：前端输入共模低，SAR comparator NMOS input pair 期望接近 VDD/2。
- Fig.2（PDF p.2）可见一个采样器把保持节点分发给 4 路 CDAC；源跟随器不是“每个 8-bit SAR 一个外部输入采样开关”。

## 设计权衡
- 16 路直接采样相比先 inline demux，改善高频采样窗和输入损失；Fig.4/5 相关曲线为模型比较，不能写成晶体管实测。
- 主采样开关 M1/M2 **不是** source follower 输出至 CDAC 的第二级 bootstrapped switch；后一类作者在 PDF p.6 强调使用自举是为减轻大 passgate 的寄生/共模建立问题，而不只是采样开关线性度。
- 需要后续电路复现时补齐实际 MOS sizes、保持电容、漏电和开关注入时序；本轮不建网表。

[[TI-SAR结构 043 2018 已核对核心图文]] · [[TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR]] · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：[[TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR]]；**总表**：[[TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR#TI043|TI043]]
- **功能分类**：[[按电路功能查原始论文#采样与自举开关|采样与自举开关]]
- **同篇论文其他结构卡**：[[TI-SAR结构 043 2018 已核对核心图文]]、[[TI043 5bit电容式时偏微调]]
- **相似方案（技术对照，非引用/演化）**：[[12GSps 层级共享欠采样前端]]、[[38GSps 低占空比加速自举采样开关]]、[[56GSps 参数增益采样保持前端]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
