---
type: ic_structure
structure_id: "ST244"
category: "交织时钟与时偏调节"
year: 2018
venue: JSSC
process: "14 nm FinFET"
source_paper: "[[TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR]]"
status: 已核对核心图文
aliases: ["pass-gate pulse selection", "Cskew 5-bit", "Kull skew tuning"]
contains: []
part_of: ["ST143"]
compares_with: ["ST247"]
derived_from: []
relation_status: "与ST247仅为独立电路方法对照"
tags: [电路结构, ti-sar, 时偏校准, core-reviewed]
module_types: ["CDAC与参考网络", "交织时钟与时偏调节"]
paper_id: TI043
arch_family: "ti_sar"
signal_domain: "voltage_time"
calib_mode: "foreground"
venue_group: "JSSC"
research_group: "其他高校与工业界"
mismatch_focus: ["timing_skew"]
topology_note: "时钟脉冲发生与电容式时偏微调"
---
# TI043｜pass-gate 选脉冲 + 五位二进制时偏电容

**图源**：Kull et al., JSSC 2018，PDF p.4 / 印刷 p.3511 Fig.7，实际查看原 PDF 原图。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 电路节点和时序
- 四相前级 clock 的指定边沿通过 **pass gate** 选择时钟 pulse，产生 \(\mathrm{ck}_{16,int}\)；相邻 \(\mathrm{en}_{16}\) 的选择窗口按 Fig.7 控制，避免在关键 sampling edge 引入多余门控毛刺。
- \(\mathrm{ck}_{16,int}\) 连接 5-bit \(\mathrm{skew}_{0\langle4:0\rangle}\) 控制的 **16×、8×、4×、2×、1× Cskew**，电容改变第一级 inverter 过阈值时间；后面两个强 inverter 恢复快速边沿后输出 \(\mathrm{ck}_{16}\)。
- 作者正文给出 **10–20 fs step、5-bit range**。这是设计定义/电路参数，不是芯片每角落测得的绝对 RMS jitter，也不是可保证的校准收敛时间。
- 取样时刻主要定义在下降沿；需看 Fig.8 与后级 1/8 duty pulse 逻辑，避免把 1/8 duty 当作 SAR conversion clock 占空比。

## 校准执行位置
- 片上时钟中有可编程电容和校准存储/控制，**但是 PDF p.6 明确校准最优设置的算法是片外启动阶段执行**：低频输入调 gain，高频输入调 skew/BW。
- 不能从可调 Cskew 直接得出片上连续背景 LMS 已实现。
- 对照 [[TI047 7GHz R2R-RC时偏调节器]]：本结构改 clock node 的电容；ST247 通过 R2R 控制电流和 RC 延迟，两者不代表传承。

[[TI-SAR结构 043 2018 已核对核心图文]] · [[TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR]]
## 结构导航与原论文（自动索引）

- **原论文**：[[TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR]]；**总表**：[[TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR#TI043|TI043]]
- **功能分类**：[[按电路功能查原始论文#CDAC与参考网络|CDAC与参考网络]]、[[按电路功能查原始论文#交织时钟与时偏调节|交织时钟与时偏调节]]
- **同篇论文其他结构卡**：[[TI-SAR结构 043 2018 已核对核心图文]]、[[TI043 16路直接采样与feedthrough补偿]]
- **相似方案（技术对照，非引用/演化）**：[[HPF辅助斜率检测与随机参考ADC时偏校准]]、[[TI-SAR结构 023 2025 核心图文]]、[[TI-SAR结构 025 2025 已核对核心图文]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
