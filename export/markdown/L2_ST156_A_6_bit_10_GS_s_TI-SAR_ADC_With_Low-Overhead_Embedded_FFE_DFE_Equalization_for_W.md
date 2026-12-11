---
card_id: "ST156"
layer: "L2"
card_type: "structure_card"
title: "A 6 bit 10 GS/s TI-SAR ADC With Low-Overhead Embedded FFE/DFE Equalization for Wireline Receiver Applications"
paper_id: "TI056"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "FFE/DFE与接收均衡"
source: "tiadc-kb 0.9.0-preview.1"
---

# A 6 bit 10 GS/s TI-SAR ADC With Low-Overhead Embedded FFE/DFE Equalization for Wireline Receiver Applications

## 64 路组织与 unit-ADC 周期
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **原图可见｜PDF p.6 Fig.8**：10 GS/s、6-bit 转换器由 64 个 unit ADC 交织组成；组织成 8 个 1.25 GS/s sub-ADC，每个含 8 路 unit ADC。每个 sub-ADC 前有一只 T/H，因此关键前端采样相位为 8 路。
- **原文时序｜PDF p.6 Fig.8**：unit ADC 的 8 个 100-ps 操作周期分配给输入/FFE 采样、6 次 SAR bit-cycle 和 1 个额外 DFE cycle。DFE 的时序预算来自专用冗余周期；若重新安排 SAR 比特或反馈路径，必须重新核对决策到 DAC 的闭环延迟。

## 均衡如何进入 CDAC / 比较器
- **原图可见｜PDF p.6 Fig.9**：unit ADC 是全差分 CDAC、动态比较器与 SAR logic；修改过的 StrongArm 比较器有两组差分输入。**原文说明**一组接采样电容并承担 DFE 输入，另一组接 DAC 输出并实现 FFE 的第二 tap。α/β 跨通道路径及其权重见 Fig.8。
- 因此这里的 2-tap FFE + 1-tap DFE 通过采样、电荷加权、DAC 与先前判决路径进入 unit ADC 内部。实际复现仍需逐项确认 tap 符号、对应 UI、采样先后和 comparator reset。

## 链路测量与复现边界
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **链路实测｜PDF p.13 Fig.21–22**：10-Gb/s PRBS 经 6/10/15-inch FR4 channel 的数字输出与 bathtub / BER 曲线，展示指定 channel 与 tap 条件下的接收裕量；单音 SNDR/SFDR 需单独看其他测试图表。
- **功耗｜PDF p.14 Fig.23**：79.1 mW @ 1.1 V，含 ADC 前端 T/H、reference/common-mode buffer 和时钟相位生成；core area 0.33 mm²。独立接收机 DSP 功耗不在此 ADC 数值内。
- **复现重点**：100-ps bit-cycle 下的 comparator/CDAC settling、额外 DFE cycle、上一判决的通道/时间对齐、FFE 系数范围和 input T/H skew。原型对有效信道损耗的支持范围按原论文结果读，不直接外推到 PAM4 或更高速 SerDes。

**原论文笔记**：TI056 JSSC 2014 Tabasy 10GSps 6b 64路 TI-SAR
## 结构导航与原论文（自动索引）

- **原论文**：TI056 JSSC 2014 Tabasy 10GSps 6b 64路 TI-SAR；**总表**：TI056
- **功能分类**：FFE/DFE与接收均衡、TI-ADC整机与交织组织、CDAC与参考网络
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：—
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
