---
card_id: "ST118"
layer: "L2"
card_type: "structure_card"
title: "双路后级 SAR 与 PVT 自镜像偏置 ring amplifier"
paper_id: "TI018"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "A-SSCC"
research_group: "西电_朱樟明_刘术彬_沈易"
calib_mode: "background"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# 双路后级 SAR 与 PVT 自镜像偏置 ring amplifier

> [!info] 来源与核验范围
> A-SSCC 2026 原 PDF 物理 pp. 225–227（印刷 pp. 198–200）。正文与 Fig. 1–7 均已直接渲染并查看，包含 p. 227 Fig. 7；结构观察、作者说明、仿真与硅测量分别标注。

## 子通道架构与时序 — Fig. 1

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 4-way TI；每个子通道是 5-bit SAR → 8× closed-loop ringamp → 2-way interleaved 10-bit SAR backend。
- Fig. 1 标注 CS1=650 fF、CS2=50 fF、CF=CS1/8 和 CA/CB；采样约330 ps，残差放大约450 ps，ΦR2 可在放大前复位后级 CDAC。
- 作者采用后级两路交替来增加单次转换时间，减轻ringamp速度、摆幅和后级CDAC负载要求；这是其设计解释，不能把参数移植为其它工艺建议。

## 高开环增益 ringamp — Fig. 2

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**可见拓扑**：三级 A1/A2/A3；级间 self-mirror current bias；A3 可切换 gain-boosting stage，S1 在 reset phase ΦR 断开；图中有 trapped-charge CMFB、高阈值支路器件及偏置比例推导。

**机制**：Fig. 2 将 I2/I1 表达为几何比 M 和电子/空穴迁移率比的函数，在 28-nm 设计假设下给出近似 PVT 稳定条件；环间不放 AC-coupling capacitor。MP3/MN3 用高 VTH 降低过驱动，缓解 cascode headroom；MPB2/MNB2 用于 current replication。

**仿真边界**：SS/SF/TT/FS/FF、VDD±5%、−40…85°C；I2/I1 −13.4%…+19.9%，I3/I2 −44.5%…+45.2%；ringamp THD<−72.2 dB，闭环增益 −0.94%…+0.48%，作者据此估算 ADC worst spur −85 dB。这里都是仿真结果，不是实测 PVT 数据。

## 背景级间 offset 校准 — Fig. 3

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

放大结束时闭环 ringamp 使 CMP1 的 VXP−VXN 近似 VOS,RA；随后复用 CMP1 作一次判决，DP 的符号表示 VOS,RA 与 VOS,CMP1 的差异极性，并控制电容 charge switching 更新 CMP1 offset。作者称经过若干周期使二者收敛，每周期增加约4%开销（一次额外 comparator decision）。

## Die 与功耗边界 — Fig. 7

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

图中标注 die 约270 μm × 420 μm；版图框出 CH1–CH4、SAR1、ringamp、两路 SAR2、sampling switch 与 input buffer。Fig. 6 表列面积0.1134 mm²、功耗78.6 mW；数值与图示尺寸相符。功耗饼图：输入缓冲35.1%、SAR 23.0%、RA 17.8%、参考9.5%、时钟8.7%、采样开关5.9%；78.6 mW 包含输入缓冲。

## 校准和测试结果

- 级间 offset：片上复用 CMP1/RA 的后台 charge-switch 校正，约4%周期额外判决。
- Ringamp PVT 增益：作者目标是免除后台 inter-stage gain calibration；但 CA/CB 固定增益误差和电容失配仍做一次前台 bit-weight calibration。
- 通道 offset/gain：数字域估计和修正，所有数字校准逻辑片外。
- 通道时偏：correlation 估计，调采样边沿模拟修正；数字估计逻辑片外。
- Nyquist fin=1499.1 MHz，3 GS/s、65536-point FFT、127×输出抽取：SNDR/SFDR=63.5/83.4 dB；78.6 mW@1 V core，1.4 Vpp输入；FoMS166.3 dB、FoMW21.4 fJ/conversion-step。
- Fig. 4 的 DNL−0.58…+0.64 LSB、INL−2.09…+1.85 LSB；Fig. 5 的供电扫描为33.1-MHz输入、三芯片，±5%供电时SNDR变化范围1.1 dB。

## 复现检查点

1. 用行为模型分别建立首级 5b SAR、8×级间增益、2-way 10b后级和冗余码映射；再加入四路 offset/gain/skew 失配。
2. 电路级按 Fig. 1 验证 ΦR2 early reset、约330/450ps阶段预算、后级交替转换和 50-fF 负载。
3. 在目标 PDK 中复核 Fig. 2 self-mirror 偏置、电流比例、A3 reset power-down、PVT 下稳定性和 ringamp 输出线性；尺寸/寄生不可由图中比例猜测。
4. 单独验证 Fig. 3 CMP1/RA 失调检测、charge switching 收敛和4%周期额外判决；数字算法依论文边界放在片外。
5. 以 1 V、1.4 Vpp、3 GS/s、输入 33.1/1499.1 MHz、65536 FFT、127×抽取核对测量条件；将 input-buffer 功耗纳入 78.6 mW 对照。

## 结构导航与原论文

- **原论文**：TI018 A-SSCC 2026 Cao 3GSps 14b 4路 TI-Pipeline-SAR；**总表**：TI018
- **功能分类**：流水线、残差与噪声整形、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（仅检索对照，不表示引用/演化）**：TI-SAR结构 022 2025 已核对核心图文、TI-SAR结构 025 2025 已核对核心图文、TI-SAR结构 027 2024 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
