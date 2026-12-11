---
card_id: "ST133"
layer: "L2"
card_type: "structure_card"
title: "A 40-MHz Bandwidth 75-dB SNDR Partial-Interleaving SAR-Assisted Noise-Shaping Pipeline ADC"
paper_id: "TI033"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
calib_mode: "background"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# A 40-MHz Bandwidth 75-dB SNDR Partial-Interleaving SAR-Assisted Noise-Shaping Pipeline ADC

## 结构证据（原PDF关键图）
> [!info] JSSC 2021 PDF p.124 Fig.3/4（架构+dynamic amp）；p.127 Fig.11（inter-stage offset）；p.130 Fig.18（DWA/offset校准影响）；p.131 Fig.20–23/Table I。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- partial interleaving 仅将第1级关键电容/比较操作交织，仍是 SAR-assisted **pipeline NS ADC**。Dynamic residue amplifier 同时执行 EF summation 与 residue gain；FF 补偿由 multi-input pair gain mismatch 恶化的 NTF。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- 600MS/s/40MHz BW/OSR7.5，Fig.18 all calibration SNDR75.2/SFDR87.1dB；2.56mW@1V **整机**（数字校准0.34mW）；Fig.20 gain校准约1e6 samples至1%。
- 不把 Fig.21 blocker 的前置40MHz low-pass filter 条件遗漏，更不能把外部抗阻塞滤波算作 ADC 片上功耗。
- 仍未进行 Cadence OA 或晶体管级复现。
TI033 JSSC 2021 Song 600MSps TI-Pipeline-SAR
## 结构导航与原论文（自动索引）

- **原论文**：TI033 JSSC 2021 Song 600MSps TI-Pipeline-SAR；**总表**：TI033
- **功能分类**：流水线、残差与噪声整形、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 018 2026 核心图文、TI-SAR结构 022 2025 已核对核心图文、TI-SAR结构 025 2025 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
