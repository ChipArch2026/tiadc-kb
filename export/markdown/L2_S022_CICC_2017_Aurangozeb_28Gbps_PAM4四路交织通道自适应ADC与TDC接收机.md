---
card_id: "S022"
layer: "L2"
card_type: "paper_card"
title: "CICC 2017 Aurangozeb 28Gbps PAM4四路交织通道自适应ADC与TDC接收机"
paper_id: "S022"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
venue_group: "CICC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "TI-ADC整机与交织组织"
source: "tiadc-kb 0.9.0-preview.1"
---

# CICC 2017 Aurangozeb 28Gbps PAM4四路交织通道自适应ADC与TDC接收机

← A-SSCC / CICC 专题索引 · 按研究问题找创新

- **英文原题**：*Channel Adaptive ADC and TDC for 28 Gb/s PAM-4 Digital receiver*
- **作者与团队**：Aurangozeb; AKM Delwar Hossain; Masum Hossain（归属分组：`其他高校与工业界`）
- **出处与编号**：`IEEE CICC 2017` · 题录号 `S022`

## 核心指标与测试条件

整机实测指标核验锚点：4 通道/支路、6-bit、总采样率 14 GS/s，在输入频率 7 GHz条件下测得 SNDR 为 29 dB、SFDR 为 33.97 dB，整机/核心功耗为 130 mW（without_dsp），采用 65 nm CMOS 工艺。

补充原文字面记录：在 TSMC 65 nm 工艺下，当数据率为 28 Gb/s PAM-4、通道损耗为 30 dB、采样率约 14 GS/s 时，实测接收机功耗为 130 mW（不含 DSP）/ 160 mW（含 DSP），FoM 为 5.71 pJ/bit；在 15 dB 损耗下实测功耗为 45 mW（不含 DSP）/ 60 mW（含 DSP），FoM 为 2.14 pJ/bit（Table I）。

## 电路结构与关键方法

文章提出了一种针对 28 Gb/s PAM-4 接收机的通道自适应架构，核心包含可变分辨率（2-bit 至 5.5-bit）的 ISI 感知 4x Flash ADC 与基于 SAR 的 TDC。ADC 利用通道 ISI 循环利用比较器并采用基于边缘预测的参考电压切换，同时通过片上强弱锁存器输入端电容阵列的不平衡调节来实现周期性失调校正（Fig. 3a-c）。TDC 结合 3 个边缘比较器与 SAR 逻辑生成 5-bit 输出（包含 2-bit ISI 信息和 3-bit 定时误差信息），直接更新 DCO/DCO 锁相环以改善抖动容限（Fig. 6-8）。

## 实现边界与校准口径

Measured power consumption is 130 mW excluding DSP (160 mW with DSP) for 30 dB loss channel, and 45 mW excluding DSP (60 mW with DSP) for 15 dB loss channel, fabricated in TSMC 65 nm CMOS with an active chip area of 0.2025 mm^2 (Fig. 11, Table I).

## 已核证据范围

验证了 14 GS/s 采样率下的 ADC 动态性能（如 12.5 GHz 奈奎斯特输入下校正后 SNDR 为 29 dB、SFDR 为 33.97 dB）、28 Gb/s 速率下的抖动容限（0.2 UIpp @ 50 MHz）以及不同通道损耗（15 dB 至 30 dB）下的误码率（BER < 10^-8）与功耗标度（Fig. 3d-f, 12, 13, Table I）。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig.3 .(a) ADC block diagram, (b) prediction based reference switching, (c) offset correction for fine compartors , (d) measured SNDR/SFDR v*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. ASICs with transceiver supporting LR, MR and SR channels and their frequency responses.*
