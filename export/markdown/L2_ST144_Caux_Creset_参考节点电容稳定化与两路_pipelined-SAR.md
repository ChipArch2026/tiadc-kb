---
card_id: "ST144"
layer: "L2"
card_type: "structure_card"
title: "Caux/Creset 参考节点电容稳定化与两路 pipelined-SAR"
paper_id: "TI044"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# Caux/Creset 参考节点电容稳定化与两路 pipelined-SAR

> [!info] 来源
> JSSC2018 Martens et al.，TI044 JSSC 2018 Martens 303MSps 2路 TI-Pipeline-SAR，原 PDF p.2 Fig1、p.3 Fig2–3、p.4 Fig4、p.8 Fig11–13、p.9 Fig14–15；已直接视觉查看关键图，不是电路仿真/器件级复现。

## Reference stabilization 的实际信号路径

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- Caux按 B1 coarse code 抵消**转换 residue**时 DAC 的 code-dependent reference charge；Creset抵消**DAC reset**时的码相关电荷，使Cref每次输出的净电荷不再随输入大幅变化。原图 Fig.1 有三阶段 sample→residue DAC switching→DAC reset，reference仍有**恒定幅度电压下降**。
- Fig.3得到的辅助电容配置在寄生影响下敏感，数字 LUT 依据 6bit B1 更新对应 Caux 7bit 配置；前台校准和每码在线更新需区分。

## 级间SAR组成

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 两路独立通道：第一级 coarse SAR 6bit，关键高精度CDAC与动态残差放大器，后级SAR 8bit+2次低噪声比较。考虑冗余后的总量化等级约13.5bit；论文实测低频ENOB 11.2bit，二者不是同一指标。
- 核心 0.8V，300–303MS/s，reference由外部 DC source 提供；**3.6mW不含 input/reference buffers**。核心面积350×325µm²；50pF reference storage是真实电容，不是“无需任何参考储能”。

## 实测与模拟分级

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- Fig13 p.8 实测 fs303MS/s 时 3.6MHz输入 SNDR69.3dB、Nyquist输入 SNDR63.9dB；Fig11 p.8 仅一通道抽取6倍，对比Caux/Creset使谐波改善；Fig14 p.9 抽取11倍 FFT。
- **Fig15 p.9 是 simulated power breakdown**，不得当硅片测得的分项电流；Cref=50pF时8mV reference drop是仿真说明。
- 背景校准的是Caux LUT码映射，另外还存在多个前台/offline环节；全文器件/CLK时序未复现。

原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：TI044 JSSC 2018 Martens 303MSps 2路 TI-Pipeline-SAR；**总表**：TI044
- **功能分类**：CDAC与参考网络、流水线、残差与噪声整形、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：HPF辅助斜率检测与随机参考ADC时偏校准、TI-SAR结构 023 2025 核心图文、TI-SAR结构 025 2025 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
