---
type: ic_structure
structure_id: "ST002"
category: "输入缓冲与宽带接口"
year: 2025
updated: 2026-11-09
venue: "ISSCC"
process: "16 nm FinFET"
source_paper: "[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]]"
status: 已核对核心图文
part_of: ["ST003"]
compares_with: []
derived_from: []
relation_status: 明确区分组成与对照
aliases: ["source follower", "sf buffer", "交叉耦合", "输入缓冲"]
tags: [电路结构, ti-adc]
module_types: ["输入缓冲与宽带接口"]
paper_id: TI007
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
calib_mode: "calibration_free_or_uncalibrated"
venue_group: "ISSCC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
mismatch_focus: ["bandwidth_mismatch"]
topology_note: "输入缓冲"
---
# 72GSps 交叉耦合线性化输入缓冲

> [!info] 定位
> **输入缓冲** · ISSCC 2025 · 工艺：16 nm FinFET  
> 来源：[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]]，Fig. 24.5.2；印刷 p. 436–437；原文 PDF 第 16 页。

在 source follower 输入缓冲中引入 AC 耦合交叉连接支路，以改善高频线性度。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

JSSC Fig. 4(c)，PDF p. 5（印刷 p. 4519），显示 M1/M2 源跟随路径与交叉共源补偿对 M5/M6、$R_C$-$C_C$ 耦合网络；会议版 Fig. 24.5.2 的编号不同，跨版本勿按晶体管编号硬配。低频压缩主要来自源跟随器非线性输出电阻；高频时源端滞后、输入管 $V_{GS}$ 增大，增益和线性随频率下滑。互补交叉支路提供高频增益、正相位与额外充放电电流，部分抵消该失真。

$$
f_{c,ideal}=\frac{1}{2\pi R_C C_C},\qquad
f_{c,real}=\frac{1}{2\pi R_C(C_{gd5}+C_{gs5}+C_C)}.
$$

JSSC Eq. (7)–(9)，印刷 p. 4521：寄生会移动 HPF 实际角频率，$C_C$ 决定耦合强度。论文仿真选择 $f_{c,ideal}=10$ GHz、M5:M3 尺寸 1:2，且总宽度与基线单 M3 相同；尺寸变小会削弱线性化，变大则会改变角频率并增加补偿支路自身非线性。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 指标及边界

JSSC Fig. 5–6，印刷 pp. 4519–4520，是输入 buffer 的尺寸、共模、HPF 角频率、工艺角和 Monte Carlo 仿真；Fig. 7 是子缓冲仿真。JSSC 在 1.1 V、600 mVppd 条件下报告指定低/高频区分别 >6/>4 dB 改善、跨工艺角仍成立，但也说明低于 5 GHz 时改善可能无效或略差。ISSCC Fig. 24.5.2 的会议版曲线采用其自己的负载/偏置条件，显示约 4 dB+ 的仿真改善到 40 GHz、slew rate >20% 和 bandwidth +12%；两版条件分开记录。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

子缓冲采用直流耦合共源对和 $R_D$ 退化，而不是输入级的 AC HPF；论文报告 M5 尺寸约为 M3 的 13.6%、其电流约为 M3 的 5.6%，$R_D$ 可针对 PVT/$V_{CM,IN}$ 编程。Fig. 7(b) 固定相同输入 buffers 与第一级 sampler，仅替换 sub-buffer；0.8 V、600 mVppd 仿真在各工艺角相对常规 source follower >4 dB。直流耦合也可能将 kickback 送回前级 T/H。

## 设计权衡

耦合支路占用输入电容、引入噪声和相位频率响应；JSSC 将 $C_C$ 增加的输入负载与 buffer 总输入电容比较，并报告其噪声代价约为该 buffer 噪声的 2.6%。具体尺寸、偏置、寄生和可复现的完整网表未公开；这里记录原文结构和仿真，不把仿真曲线当成独立 buffer 硅测量。整芯片测量性能见 [[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]]。

## 结构关系

与 [[72GSps 双路径自举采样开关]] 共同出现在 [[72GSps 层级交织采样前端]] 所在芯片；组成关系据 Fig. 24.5.1–2。

## 复现状态

仅完成原文和已有笔记的核心图文核对；尚无可直接导入 Virtuoso 的验证网表、PDK 器件尺寸或仿真结果。后续若建立复现工程，记录 PDK、测试平台、版本、波形与参数，并与论文指标分开。
## 结构导航与原论文（自动索引）

- **原论文**：[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]]；**总表**：[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC#TI007|TI007]]
- **功能分类**：[[按电路功能查原始论文#输入缓冲与宽带接口|输入缓冲与宽带接口]]
- **同篇论文其他结构卡**：[[72GSps 双路径自举采样开关]]、[[72GSps 层级交织采样前端]]
- **相似方案（技术对照，非引用/演化）**：[[56GSps 参数增益采样保持前端]]、[[TI-SAR结构 084 2023 已核对核心图文]]、[[TI-SAR结构 087 2017 已核对核心图文]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
