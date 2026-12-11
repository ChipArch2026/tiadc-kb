---
type: ic_structure
structure_id: "ST247"
category: "交织时钟与时偏调节"
year: 2017
venue: JSSC
process: "16 nm FinFET"
source_paper: "[[TI047 JSSC 2017 Frans 28GSps 8b 32路 TI-SAR]]"
status: 已核对核心图文
aliases: ["R2R skew correction", "7GHz delay trim", "Frans RC skew"]
contains: []
part_of: ["ST147"]
compares_with: ["ST244"]
derived_from: []
relation_status: "与ST244仅为结构对照，不是证实的演化"
tags: [电路结构, ti-sar, 时偏校准, core-reviewed]
module_types: ["CDAC与参考网络", "交织时钟与时偏调节"]
paper_id: TI047
arch_family: "ti_sar"
signal_domain: "voltage_time"
calib_mode: "foreground"
venue_group: "JSSC"
research_group: "其他高校与工业界"
mismatch_focus: ["timing_skew"]
topology_note: "R2R-DAC控制RC时钟时偏调节"
---
# TI047｜7 GHz 时钟 R-2R/RC 时偏校正电路

**图源**：Frans et al., JSSC 2017，PDF p.4 Fig.11（印刷1104），正文 PDF p.5 与 Fig.12。原始原图已直接目视核验。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 读图结构
- 8-bit skew correction code → **R-2R DAC** → \(V_{ctrl}\) → 可调 NMOS **M1**（控制 C1 充放电电流）→ 二级 inverter 之间的电流可调 RC 延迟。
- **C1≈60 fF**；因 R-2R DAC 输出阻抗约 **4 kΩ**，在 Vctrl 接 **C2≈3 pF** 作去噪旁路（PDF p.5 文字与 Fig.11）。
- 每条 7GHz 时钟相位有可调 skew path；下游由 Fig.14 统一产生四相前端 S/H 脉冲与后级 32× 875MHz clocks，关键不只是逐 lane 的数字相位后处理。
- **Fig.12 标记为 PVT simulation**：理想无 mismatch 的可调范围约 ±5.5ps，带 mismatch 约 ±3.7ps；作者设计 **<100fs 步长**，均不能直接说成实测最佳 skew 或 RMS jitter。

## 校准边界
- Fig.12 测得的是电路仿真 knob 特性；PDF p.8 测量流程显示**片外 FPGA 使用 PAM4 PRBS31 数据参与 ADC 校准参数计算**，随后设置片上硬件。
- 需验证 R-2R 码 DNL、PVT 下最小正步长、Vctrl 噪声与实际 clock phase noise 才能实现电路复现；尚未进行。

[[TI-SAR结构 047 2017 已核对核心图文]] · [[TI043 5bit电容式时偏微调]] · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：[[TI047 JSSC 2017 Frans 28GSps 8b 32路 TI-SAR]]；**总表**：[[TI047 JSSC 2017 Frans 28GSps 8b 32路 TI-SAR#TI047|TI047]]
- **功能分类**：[[按电路功能查原始论文#CDAC与参考网络|CDAC与参考网络]]、[[按电路功能查原始论文#交织时钟与时偏调节|交织时钟与时偏调节]]
- **同篇论文其他结构卡**：[[TI-SAR结构 047 2017 已核对核心图文]]、[[TI047 preamp与StrongArm比较器]]
- **相似方案（技术对照，非引用/演化）**：[[HPF辅助斜率检测与随机参考ADC时偏校准]]、[[TI-SAR结构 023 2025 核心图文]]、[[TI-SAR结构 025 2025 已核对核心图文]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
