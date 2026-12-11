---
card_id: "ST122"
layer: "L2"
card_type: "structure_card"
title: "4nm 分层 4×THA 与 16× pipeline-SAR，含共享 MDAC 和 7-bit SAR"
paper_id: "TI022"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "采样与自举开关"
source: "tiadc-kb 0.9.0-preview.1"
---

# 4nm 分层 4×THA 与 16× pipeline-SAR，含共享 MDAC 和 7-bit SAR

> [!info] 原文定位
> ISSCC 2025 24.6，TI022 ISSCC 2025 Hsieh 16GSps 12b 16路 TI-Pipeline-SAR，原 PDF `ISSCC2025-Digest.pdf` 第 615–616 页；Fig.24.6.1–6（直接目视关键图）、印刷页438–439。不是 Virtuoso 电路原理图或本文之外的 JSSC 扩展版。

## 原始电路图

**Fig.24.6.2，PDF p.616：共享 MDAC / 时序**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.24.6.3，PDF p.616：S1/S2/S3/S4 共模与 bootstrap**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

- 输入 Class-AB push-pull buffer 驱动 4 个四相 THA，每个 THA 对应四路 ADC；总 16 路，每路 5×1.5-bit MDAC + 7-bit SAR。
- Fig.24.6.2 中 A/D1-3、A/D2-4 等两路共享 MDAC，内部时钟 fs/8；SAR-A 与 SAR-B 各 fs/16，分开量化。这个**共享路径边界**直接可见。
- Fig.24.6.3 的 S1/S2 为 bootstrapped，S3 利用 CPMP3 低共模 bootstrap 与互补高共模 PMOS 降低驱动开销；S4 为输出复位。Fig.24.6.3 还画出 split Cs/2 的共模电平移动。
- TI offset/gain 用数字背景校准；采样 skew 借助 DCDL **直接调整 4 个 THA 的采样边沿**，不是只做后处理；遇到奇异相关输入会暂停算法更新。

## 指标及边界

- 完整芯片 16GS/s、12bit、4nm FinFET、面积0.430mm²。fin=7.433GHz、−1dBFS：实测 SNDR47dB、SFDR58dBc；Fig.24.6.4 的 1.226GHz 低频点为54/67dB。
- 570mW 含片上 LDO、时钟、THAs、reference buffers、背景数字校准，不是单个前端或单路 ADC 功耗。PLL jitter≈80fs rms 是作者估计。
- 400MHz BW/4.4GHz fc 的 64QAM 测量属于不同激励条件，不能与单音 SNDR 混用。

## 设计权衡与关系

- 4 THA×4 子路减少模拟全局连线，MDAC amplifier 2×共享以换取功耗/面积效率，SAR 后级单独保留以限制负载与布线复杂度。
- 与其它 60/72GS/s 前端可比较层级采样与参考网络，但未经文献明确引用证据不建立 derived_from。
- 还没有电晶体尺寸、Cadence OA 或 Spectre 复现；只作为已证据核对的电路结构库卡。

TI022 ISSCC 2025 Hsieh 16GSps 12b 16路 TI-Pipeline-SAR · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：TI022 ISSCC 2025 Hsieh 16GSps 12b 16路 TI-Pipeline-SAR；**总表**：TI022
- **功能分类**：采样与自举开关、流水线、残差与噪声整形、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、38GSps 低占空比加速自举采样开关、56GSps 参数增益采样保持前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
