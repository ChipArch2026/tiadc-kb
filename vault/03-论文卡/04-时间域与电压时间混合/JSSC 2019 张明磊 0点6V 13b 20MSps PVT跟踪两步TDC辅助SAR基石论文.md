---
type: paper
paper_id: S042
status: 核心图文已核
created: 2026-12-10
updated: 2026-12-10
venue_group: "JSSC"
venue: "IEEE JSSC 2019"
year: 2019
author: "Minglei Zhang; Chi-Hang Chan; Yan Zhu; Rui P. Martins"
doi: "10.1109/JSSC.2019.2938450"
arch_family: "time_domain_adc"
signal_domain: "voltage_time"
primary_category: "时间域VTC/TDC与时量化"
circuit_modules: ["采样与自举开关", "交织时钟与时偏调节", "比较器与异步SAR", "CDAC与参考网络", "时间域VTC/TDC与时量化", "数字校准与失配修正"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "background"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
architecture: "A 13-bit 20-MS/s two-step TDC-assisted SAR ADC with PVT tracking and speed-enhanced techniques, utilizing a voltage-to-time converter (VTC) and time-to-digital converter (TDC) with inherent PVT robustness, discharging-based VTC, and two-step TDC with background offset bit shifting."
channels: 1
fs_gss: 0.02
resolution_bits: 13
process: "65-nm CMOS"
sndr_db: 71
sfdr_db: 89.5
power_mw: 0.082
power_scope: "unknown"
fulltext_doc_id: "A_0_6-V_13-bit_20-MS-s_Two-Step_TDC-Assisted_SAR_ADC_With_PVT_Tracking_a"
tags: [paper, time-domain-hybrid, jssc, time-domain-adc, macau-zhang-minglei]
---
# JSSC 2019 张明磊 0点6V 13b 20MSps PVT跟踪两步TDC辅助SAR基石论文

[[TH05-电压时间混合与时间域交织ADC技术路线图|← TH05 时间域路线图]] · [[模拟IC论文管理.base|论文分类看板]]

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
