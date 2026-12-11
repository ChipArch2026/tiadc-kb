---
card_id: "S042"
layer: "L2"
card_type: "paper_card"
title: "JSSC 2019 张明磊 0点6V 13b 20MSps PVT跟踪两步TDC辅助SAR基石论文"
paper_id: "S042"
arch_family: "time_domain_adc"
signal_domain: "voltage_time"
venue_group: "JSSC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
calib_mode: "background"
primary_category: "时间域VTC/TDC与时量化"
source: "tiadc-kb 0.9.0-preview.1"
---

# JSSC 2019 张明磊 0点6V 13b 20MSps PVT跟踪两步TDC辅助SAR基石论文

← TH05 时间域路线图 · 论文分类看板

- **英文原题**：*A 0.6-V 13-bit 20-MS/s Two-Step TDC-Assisted SAR ADC With PVT Tracking and Speed-Enhanced Techniques*
- **作者与团队**：Minglei Zhang; Chi-Hang Chan; Yan Zhu; Rui P. Martins（归属分组：`澳大_张明磊_陈知行_诸嫣_冼世荣`）
- **出处与编号**：`IEEE JSSC 2019` · 题录号 `S042` · 全文检索 `doc_id`: `A_0_6-V_13-bit_20-MS-s_Two-Step_TDC-Assisted_SAR_ADC_With_PVT_Tracking_a`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道、13-bit、采样率 0.02 GS/s，在近奈奎斯特频率输入条件下测得 SNDR 为 71 dB、SFDR 为 89.5 dB，整机功耗为 0.082 mW（unknown），采用 65-nm CMOS 工艺。

补充原文字面记录：The prototype ADC was fabricated in a 65-nm CMOS process with a 0.6-V power supply, achieving a 71.0-dB signal-to-noise and distortion ratio (SNDR) and an 89.5-dB spurious-free dynamic range with a Nyquist input at 20 MS/s, while exhibiting a Schreier figure-of-merit (FoM) of 181.9 dB.

## 电路结构与关键方法

提出了一种 0.6-V 13-bit 20-MS/s 两步式 TDC 辅助的 SAR ADC。采用具有内跟踪能力的 VTC 与后级 TDC 实现 PVT 鲁棒性，无需额外功耗和电路开销；采用电压域和时间域速度增强技术；并结合 SAR ADC 的检出跳过开关方案和两步式 TDC 的偏移位移方案，实现了 13 位线性度。

## 实现边界与校准口径

芯片原型采用 65-nm CMOS 工艺实现，电源电压为 0.6-V。

## 已核证据范围

基于 65-nm CMOS 工艺流片测试验证。

## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. (a) Block and (b) timing diagram of the 13-bit two-step TDC-assisted SAR ADC with speed enhancement (single-ended SAR ADC for simpli*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 4. (a) Circuit and (b) timing diagram of the presented VTC.*
