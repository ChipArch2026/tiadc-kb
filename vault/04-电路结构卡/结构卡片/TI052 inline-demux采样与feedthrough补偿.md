---
type: ic_structure
structure_id: 'ST252'
category: "采样与自举开关"
year: 2016
venue: JSSC
process: '32 nm CMOS SOI'
source_paper: '[[TI052 JSSC 2016 Kull 90GSps TI-SAR]]'
status: 已核对核心图文
aliases: ['inline-demux sampling','M2x feedthrough cancellation','M5x compensation']
contains: []
part_of: ['ST152']
compares_with: ['ST243']
derived_from: []
relation_status: '仅方法对照；衍生未证实'
tags: [电路结构, ti-sar, sampling, core-reviewed]
module_types: ["采样与自举开关"]
paper_id: TI052
arch_family: "ti_sar"
signal_domain: "voltage"
calib_mode: "calibration_free_or_uncalibrated"
venue_group: "JSSC"
research_group: "其他高校与工业界"
mismatch_focus: ["none_or_single_channel"]
topology_note: "inline demux采样与馈通补偿"
---
# TI052 inline-demux采样与feedthrough补偿

> [!info] 原文出处
> JSSC 2016 Kull et al. PDF p.7 Fig.11、p.4–5 Fig.4–8（模型与权衡），p.8 Fig.12。原始电路图已实际目视复核；没有拓扑晶体管级重建。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 连接节点与相位

- Vin 经 **M1**（采样 NMOS）到中间节点，再由 **M2** 组成1:4 inline demux 给 **Cs**；每 slice 配 **M2x** 交叉管抑制采样电容 hold 时由中间节点变化引入的 feedthrough。
- **ressmp** 在采样前将Cs重置；**endemux** 提前在 csmp 有效前打开，采样沿后关断；后级 **M3/M4** source follower 将采样电压缓存，**M5** 送 SAR CDAC，**M5x** 再次补偿 demux feedthrough。
- 64way用4 sampling slices (4/2×4)，32way用2 slices (2/1×4)，目的是在不要求非实际的 CMOS clock duty/frequency 时，平衡输入BW与足够长的 hold/转换时间。

## 建模与证据界限

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- Fig.7–8 input BW versus hold-time 是**作者的RC等效模型/扫描**，其中Ri25Ω、Cs32fF、fT300GHz仅为**模型参数**，并非两颗芯片的所有实际Cs实测值。
- 源跟随器、M2x/M5x的尺寸和寄生电容文中图示不齐全；不根据模型反推开关W/L。
- 和 [[TI043 16路直接采样与feedthrough补偿]] 技术对照，不声称论文引证或者继承。

[[TI-SAR结构 052 2016 已核对核心图文]] · [[TI052 JSSC 2016 Kull 90GSps TI-SAR]]
## 结构导航与原论文（自动索引）

- **原论文**：[[TI052 JSSC 2016 Kull 90GSps TI-SAR]]；**总表**：[[TI052 JSSC 2016 Kull 90GSps TI-SAR#TI052|TI052]]
- **功能分类**：[[按电路功能查原始论文#采样与自举开关|采样与自举开关]]
- **同篇论文其他结构卡**：[[TI-SAR结构 052 2016 已核对核心图文]]、[[TI052 alternating comparator与set-up-down SAR]]
- **相似方案（技术对照，非引用/演化）**：[[12GSps 层级共享欠采样前端]]、[[38GSps 低占空比加速自举采样开关]]、[[56GSps 参数增益采样保持前端]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
