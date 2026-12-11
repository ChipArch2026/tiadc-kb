---
card_id: "ST183"
layer: "L2"
card_type: "structure_card"
title: "4-way 8-bit TI-SAR, PRBS dither injected in input-buffer and separate bit-distribution ping-pong comparator-offset calibration"
paper_id: "TI083"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "清华_孙楠_揭路"
calib_mode: "background"
primary_category: "数字校准与失配修正"
source: "tiadc-kb 0.9.0-preview.1"
---

# 4-way 8-bit TI-SAR, PRBS dither injected in input-buffer and separate bit-distribution ping-pong comparator-offset calibration

> [!info] 来源：ISSCC 2024 22.4，原PDF 12–14 (printed 394–395 core pages); Fig.22.4.1–22.4.7；对应 TI083 ISSCC 2024 Tao 4.8GSps 8b 4路 TI-SAR。原始图结构已目视，电路/版图/后仿未复现。

## 核心原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 关键复用电路与结构分类

- **PDF p.12（印刷 p.394），Fig.22.4.1 图版 p.13。** 4路交织 SAR，输入 push-pull SF buffer 叠加 PRBS 极性切换的参考时钟慢边沿。dither 从与输入共用的 buffer 路径传递到4个子 ADC；用 raw output 与PRBS 相关恢复 Dd,k，再与 Dd,ref 比较调整各路 **VDL sampling clocks**。

- **Fig.22.4.1。** Dither 辅助 SF 的大小约主 SF 1/24，作者目的在隔离回灌/ISI；输入本身的时偏依赖无需输入固定统计/高频/大振幅条件。算法是在片上钟路纠正采样沿，非单纯数字输出重插值。

- **Fig.22.4.2–3。** 两个比较器 ping-pong 避开 comparator reset critical path；上一位与新位 D7/D8 的 1 比例差反映 comparator offset mismatch，用 bit distribution difference 驱动电荷泵调第二比较器输入差分对。单路判决分布基于 NFL 模型，不等同于对所有随机激励的实验数学证明。

- **Fig.22.4.4（p.13实测）。** Nyquist 输入，单通道 comparator offset校准前后 **SNDR28.4→44.4dB、SFDR39.9→57.5dB**；4路交织总 ADC timing-skew 校准前后 **SNDR33.4→44.3dB、SFDR37.4→58.2dB**。必须分清单路 offset 与整机 skew 两组before/after。

- **Fig.22.4.5–6，p.13。** 本文报告 skew spur低于 −62dBFS，据此与VDL step/jitter限制推断 residual skew **<53fs**；这并不是片上直接读取一个“53fs误差寄存器”。4颗测试样品的SNDR变化 <0.4dB 是作者的多芯片测量。

## 适用边界

- **技术定位：** on-chip background timing skew plus two-comparator offset calibration。
- **性能及功耗：**10.4mW measured complete ADC incl dither-injected input buffer and on-chip calibration at4.8GS/s; output decimated257× for IO; 16.2fJ/step with buffer, 12.0fJ/step excluding buffer。
- **限制：** 直接目视两页正文/图版，Fig22.4.7在p14后续的完整die photo需更精细检查；未Spectre还原PRBS注入或ping-pong校准时序。
- 不在没有直接引用或一致电路图证据时写 `derived_from`；没有自动生成Virtuoso电路或仿真。

TI083 ISSCC 2024 Tao 4.8GSps 8b 4路 TI-SAR · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：TI083 ISSCC 2024 Tao 4.8GSps 8b 4路 TI-SAR；**总表**：TI083
- **功能分类**：比较器与异步SAR、交织时钟与时偏调节、数字校准与失配修正、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
