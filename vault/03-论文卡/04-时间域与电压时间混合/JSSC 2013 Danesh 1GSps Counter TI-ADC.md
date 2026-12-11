---
type: paper
ti_id: TI061
status: 核心图文已读（非逐页全文精读）
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2013
author: "Seyed Danesh; Jed Hurwitz; Keith Findlater; David Renshaw; Robert Henderson"
architecture: "128-channel time-interleaved counter/ramp ADC; shared rotating figure-of-eight resistor-ring ramp; bottom-plate ramping"
channels: 128
channel_scope: "128 time-interleaved comparator rows; common rotating resistor-ring ramp"
fs_gss: 1.0
fs_mode_summary: "1.0 GS/s at 7 bit; 0.5 GS/s at 8 bit; 0.25 GS/s at 9 bit"
resolution_bits: null
resolution_modes: "7 bit @ 1 GS/s; 8 bit @ 500 MS/s; 9 bit @ 250 MS/s"
process: "130 nm CMOS"
sndr_db: "38.85 dB @ near Nyquist (7 bit); 44.59 dB (8 bit); 49.95 dB (9 bit)"
sfdr_db: ""
power_mw: null
power_range_mw: "25.3–26.5"
power_modes_mw: "26.5 @ 1 GS/s/7 bit; 26.0 @ 500 MS/s/8 bit; 25.3 @ 250 MS/s/9 bit"
power_scope: "Measured total varies by resolution/rate: 26.5 mW (7b/1GS/s), 26.0 mW (8b/500MS/s), 25.3 mW (9b/250MS/s). Analog/digital split in Table I; 1.2-V supply."

pdf_pages: "1–16 (physical)"
evidence_level: 核心图文已读（非逐页全文精读）
tags: [paper, ti-adc, literature-review, non-sar-comparison]
venue_group: "JSSC"
arch_family: "single_channel_building_block"
signal_domain: "voltage_time"
primary_category: "比较器与异步SAR"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["比较器与异步SAR", "TI-ADC整机与交织组织"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI061
---

# A Reconfigurable 1 GSps to 250 MSps, 7-bit to 9-bit Highly Time-Interleaved Counter ADC with Low Power Comparator Design

> [!success] 原PDF关键架构/电路/测量页已渲染并目视检查；这是核心图文级分析，不代表逐页全文精读、版图核验或复现验证。

## 文献信息

- **TI 编号**：TI061
- **作者**：Seyed Danesh; Jed Hurwitz; Keith Findlater; David Renshaw; Robert Henderson
- **刊物/年份**：JSSC / 2013
- **原PDF**：（1–16 (physical)）
- **架构**：128-channel time-interleaved counter/ramp ADC; shared rotating figure-of-eight resistor-ring ramp; bottom-plate ramping
- **性能记录**：SNDR 38.85 dB @ near Nyquist (7 bit); 44.59 dB (8 bit); 49.95 dB (9 bit)；SFDR 待核实/未以可比单值记录；功耗 25.3–26.5 mW（Measured total varies by resolution/rate: 26.5 mW (7b/1GS/s), 26.0 mW (8b/500MS/s), 25.3 mW (9b/250MS/s). Analog/digital split in Table I; 1.2-V supply.）
- **分类**：非 TI-SAR 对照架构；该分类不代表技术继承关系。
- **导航**：[[00-从这里开始]] · TI-ADC 论文总表：逐篇信息 · TI-ADC 总调研表与入门总结

## 共享斜坡与时间交织

原PDF p.4 Fig.3 给出计数器ADC顶层。p.5 Fig.5 画出共享、旋转的 figure-of-eight 电阻环斜坡；p.6 Fig.8 说明bottom-plate ramping。它用比较时刻/计数结果量化输入，不是SAR逐次逼近。p.9 Fig.13是低功耗比较器电路。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 校准和实测模式

p.11 Fig.16 显示行失调的测量/校正流程。输入短接后测量并存储各行偏移，再由软件/后处理按行号及偏移修正；这是前台或周期性校正证据，不是连续后台校准实证。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Table I（p.14）给出三档速率/分辨率、近Nyquist SNDR、功耗、面积和输入电容。Fig.21（p.13）在 fin=468.75 MHz 的频谱杂散低于全幅约60 dB；此观察没有升级为正式SFDR。

## 复现路线

先建立128相位/行选择和旋转差分斜坡的离散时间模型，再验证bottom-plate ramping对比较时间/建立误差的影响；把前台offset测量和后处理单独建模。原文Figure支持结构级复现，不足以确定电阻绝对值、比较器偏置或完整布局。

