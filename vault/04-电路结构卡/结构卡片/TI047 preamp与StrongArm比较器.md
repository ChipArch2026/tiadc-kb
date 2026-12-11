---
type: ic_structure
structure_id: "ST248"
category: "比较器与异步SAR"
year: 2017
venue: JSSC
process: "16 nm FinFET"
source_paper: "[[TI047 JSSC 2017 Frans 28GSps 8b 32路 TI-SAR]]"
status: 已核对核心图文
aliases: ["Frans comparator", "StrongArm plus preamp", "comparator reset dummy"]
contains: []
part_of: ["ST147"]
compares_with: []
derived_from: []
relation_status: "论文内部组成"
tags: [电路结构, ti-sar, comparator, core-reviewed]
module_types: ["比较器与异步SAR"]
paper_id: TI047
arch_family: "ti_sar"
signal_domain: "voltage"
calib_mode: "calibration_free_or_uncalibrated"
venue_group: "JSSC"
research_group: "其他高校与工业界"
mismatch_focus: ["none_or_single_channel"]
topology_note: "Preamplifier+StrongArm动态比较器"
---
# TI047｜875 MHz SAR 的前置放大器 + StrongArm latch 比较器

**图源**：Frans et al., JSSC 2017，PDF p.6 Fig.16 / 印刷 p.1106，正文 PDF p.7；原图已实际视觉核验。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 电路结构与时序

- **左：pre-amplifier**，差分输入 `vip/vin`，电阻/有源支路与受 `rstb_pre` 控制的 reset。preamp 在 latch 之前开始建立，用于降低 input-referred comparator noise 与满足后续再生启动时间。
- **右：StrongArm** 再生 latch，受 `rstb_latch` 控制的复位和尾部放电；图中交叉耦合通路与预充电/复位构成动态判决。
- 文中说明在 preamp 增加 reset 消除上一 bit 的 overdrive recovery / memory，输入/输出配 dummy NMOS 降低 kickback 耦合。由于版图和器件尺寸缺失，这些为原文电路功能，非已量化的实际 kickback RMS。
- 作者设计假设：preamp 将 comparator noise 控制在 <0.5LSB、再生时间常数 \(\tau\) 约 4ps，目标误判/亚稳态失效率 <1e−15（假设均匀输入）；**属于设计目标与估算，不是独立硅后测量**。

## 与另一 TI-SAR 的对照

- TI043 Fig.9 为每 8bit SAR 配 **8 个相继 comparator**；本结构为每 SAR **一个 preamp+SA comparator** 重复判决。片上负载、复位时间与功耗-吞吐 tradeoff 不一样。
- 当前仅完成结构识别；不自行给出 `W/L`、latch offset 或 post-layout ENOB。

[[TI-SAR结构 047 2017 已核对核心图文]] · [[TI047 JSSC 2017 Frans 28GSps 8b 32路 TI-SAR]] · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：[[TI047 JSSC 2017 Frans 28GSps 8b 32路 TI-SAR]]；**总表**：[[TI047 JSSC 2017 Frans 28GSps 8b 32路 TI-SAR#TI047|TI047]]
- **功能分类**：[[按电路功能查原始论文#比较器与异步SAR|比较器与异步SAR]]
- **同篇论文其他结构卡**：[[TI-SAR结构 047 2017 已核对核心图文]]、[[TI047 7GHz R2R-RC时偏调节器]]
- **相似方案（技术对照，非引用/演化）**：[[TI-SAR结构 037 2020 已核对核心图文]]、[[TI-SAR结构 038 2023 已核对核心图文]]、[[TI-SAR结构 042 2018 已核对核心图文]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
