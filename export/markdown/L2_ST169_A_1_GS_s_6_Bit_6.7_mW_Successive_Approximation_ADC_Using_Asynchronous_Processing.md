---
card_id: "ST169"
layer: "L2"
card_type: "structure_card"
title: "A 1 GS/s 6 Bit 6.7 mW Successive Approximation ADC Using Asynchronous Processing"
paper_id: "TI069"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "伯克利_斯坦福_UCLA"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "比较器与异步SAR"
source: "tiadc-kb 0.9.0-preview.1"
---

# A 1 GS/s 6 Bit 6.7 mW Successive Approximation ADC Using Asynchronous Processing

> [!info] 原论文 Fig./page 已独立视觉核验；不等于 transistor-level netlist。

## 结构与转换过程

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

原文 p.2–3 Fig.2–5：单个 6-bit SAR 先同步采样，再由本地 `rdy`/sequencer 驱动 MSB 到 LSB 的异步转换；比较器判决后，SAR 控制更新 DAC，reset loop 为下一位重置比较器。两路 500 MS/s 核心以非重叠时钟交织，形成 1 GS/s ADC。作者称 reset loop 为 semi-closed：`rdy` 触发脉冲会复位比较器和 `rdy`，使下一比较周期更早开始。

模拟核心使用串联的非二进制 $\alpha$–$\beta$ 电容阵列和单比较器。作者用该串联网络降低输入电容、提高带宽；代价是转换比值对寄生电容和互连布局较敏感，论文 p.7 Fig.12–13 讨论了非二进制串联梯形网络与寄生修正。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 亚稳态容错与时序

原文 p.3–4 Fig.5–7、Eq.(2)：当比较器长时间未分辨，差分输出 $Q/\overline Q$ 同时下落，XOR 状态仍为 0；延迟采样该 XOR 得到 metastability flag。`rdy` edge counter（REC）记录实际完成的位数，MUX 根据 flag 推算有效位数，再比较两者生成 error-correction flag。依据亚稳态发生在哪一位、后续又完成几位，数字后处理补齐缺失低位；因此它针对比较器判决时间不定，不是固定 bit-cycle 的错误修补。Fig.6 显示 comparator 与 DAC settling 有意时间重叠，以缩短关键路径。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 校准与测量边界

原文 p.8 Fig.17–20 显示 interleaved 频谱、DNL/INL 与校准结果。数字校正包括 bit-weight 和 offset。论文报告两路高速时钟的 skew 被校正，交织 ADC 的 SNDR 相对单路只下降 0.7 dB；引用页没有说明该 skew 校正功能具体位于片上还是测量设置，故暂不将其记为片上后台 estimator。1 GS/s、193.8 MHz 输入的频谱示例 SNDR 30.25 dB、THD 38.87 dB；作者另报告峰值 SNDR 31.5 dB。500 MS/s 单路曲线和 1 GS/s 交织曲线是不同测试模式，需分开引用。作者指出 500 MS/s 时约 200 MHz 的异常下降来自测试板上的未知 spur。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**功耗边界（原文 p.8 Fig.19–20、Table I）：** 1 GS/s 时 ADC 总功耗 6.7 mW，分为 analog 1.51 mW、digital 4.05 mW、clock 1.16 mW；三项相加与总数有四舍五入差。active area 0.11 mm²。测试设备和外部时钟/信号源不计入芯片功耗。

## 复现时优先还原

1. 首先在单通道验证异步比较器、DAC settling 与 reset/sequencer 的 `rdy` 时序，再组成双通道非重叠交织。
2. 为亚稳态路径注入长比较时间，检查 REC/MUX 的位数关系及 error-correction flag 情形；只测正常判决不足以验证本文关键机制。
3. 对串联非二进制电容网络提取互连寄生后重算权重；分开报告单路 ADC、交织 ADC 和测试端时偏处理。
TI069 JSSC 2010 Yang 1GSps 6b 2路 TI-SAR
## 结构导航与原论文（自动索引）

- **原论文**：TI069 JSSC 2010 Yang 1GSps 6b 2路 TI-SAR；**总表**：TI069
- **功能分类**：比较器与异步SAR、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
