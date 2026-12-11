---
type: ic_structure
structure_id: "ST001"
category: "采样与自举开关"
year: 2025
updated: 2026-11-09
venue: "ISSCC"
process: "16 nm FinFET"
source_paper: "[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]]"
status: 已核对核心图文
part_of: ["ST003"]
compares_with: ["ST129"]
derived_from: []
relation_status: 明确区分组成与对照
aliases: ["bootstrap", "bootstrapped switch", "自举开关", "双路径开关"]
tags: [电路结构, ti-adc]
module_types: ["采样与自举开关"]
paper_id: TI007
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
calib_mode: "calibration_free_or_uncalibrated"
venue_group: "ISSCC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
mismatch_focus: ["none_or_single_channel"]
topology_note: "采样开关"
---
# 72GSps 双路径自举采样开关

> [!info] 定位
> **采样开关** · ISSCC 2025 · 工艺：16 nm FinFET  
> 来源：[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]]，Fig. 24.5.2；印刷 p. 436–437；原文 PDF 第 16 页。

为缩短高速采样时的自举驱动关键路径，复制电平转换路径以减轻关键节点寄生。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

JSSC Fig. 11(a–c)，PDF p. 8（印刷 p. 4522），依次画常规、辅助路径和 fully split bootstrap。常规结构的 $V_{BST}$ 节点负载较大；fully split 将主采样开关 $M_{SW}$ 留在主控制环，其他控制器件移入辅助路径，缩短关键节点 turn-on/off。图和正文使用的 $M_1/M_{SW}$ 等记号是 JSSC 版本；与 ISSCC Fig. 24.5.2 的器件编号不直接一一对应。

$C_{B1}$/$C_{B2}$ 将总 boosting capacitance 拆分，允许分别设定不同开关的 overdrive。JSSC 报告 284/200 fF、合计 484 fF，与常规 $C_B=484$ fF 一样；因此相对旧 bootstrap 拓扑没有额外电容/面积预算。提高分给 $C_{B1}$ 的比例可抬高 $M_{SW}$ 栅驱动、降低其 $R_{ON}$ 并改善带宽；$M_{4A}/M_{4B}$ 加快 turn-on。保持期间，normally-off dummy booster 拉低交叉开关栅极来抵消馈通，dummy 不带两只 boosting capacitors。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 指标及边界

- ISSCC Fig. 24.5.2，印刷 p. 436–437：对所列参考拓扑，$V_{BST}$ rise/fall time 约改善 1.5×/1.2×，高频 SFDR 比较约改善 10 dB。
- JSSC Fig. 12，印刷 p. 4522：0.8 V、600 mVppd 的 post-layout 仿真中，相对先前 bootstrap switch，SFDR 在所扫频率改善约 6–10 dB；作者归因于额外 >5.2 ps turn-on、更明确的 falling edge 和 >150 mV boost。非自举 NMOS 使用 1.1 V 与独立优化的共模点，是不同条件的基线。
- JSSC 的 4.5 GS/s 仿真开关功耗 1.96 mW，含配套 clock driver；非自举比较只计 1.1 V 下的 clock driver 0.3 mW。两者范围与供电不同，不用于直接能效排名。
- 这些均为电路/版图后仿真，不是单独的硅上开关测量；整芯片测量参见 TI007 论文卡。

## 设计权衡

辅助路径与分裂电容换取短 track 下的快速、较稳定 $R_{ON}$，代价是更多器件、时钟控制与寄生敏感节点。复现时匹配 $M_{SW}$ 尺寸、总 boost 电容（484 fF）、供电、共模、输入摆幅、时钟 slew、负载和版图寄生，再记录 $V_{BST}$、$V_{GS,MSW}$、开关导通时间、feedthrough 和器件应力；不能用不同条件的 NMOS baseline 归因单一结构收益。

与 [[38GSps 低占空比加速自举采样开关]] 是机制对照：TI007 通过 fully split control path 减轻主节点负载，TI029 重点是低占空比启动加速及 dummy-ground hold-feedthrough；尚无直接引用或继承证据。

## 结构关系

属于 [[72GSps 层级交织采样前端]] 所在芯片；与 [[72GSps 交叉耦合线性化输入缓冲]] 共同组成输入链。

## 复现状态

仅完成原文和已有笔记的核心图文核对；尚无可直接导入 Virtuoso 的验证网表、PDK 器件尺寸或仿真结果。后续若建立复现工程，记录 PDK、测试平台、版本、波形与参数，并与论文指标分开。
## 结构导航与原论文（自动索引）

- **原论文**：[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]]；**总表**：[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC#TI007|TI007]]
- **功能分类**：[[按电路功能查原始论文#采样与自举开关|采样与自举开关]]
- **同篇论文其他结构卡**：[[72GSps 交叉耦合线性化输入缓冲]]、[[72GSps 层级交织采样前端]]
- **相似方案（技术对照，非引用/演化）**：[[12GSps 层级共享欠采样前端]]、[[38GSps 低占空比加速自举采样开关]]、[[56GSps 参数增益采样保持前端]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
