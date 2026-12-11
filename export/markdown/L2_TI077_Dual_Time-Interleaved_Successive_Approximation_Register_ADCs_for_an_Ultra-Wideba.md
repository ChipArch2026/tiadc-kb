---
card_id: "TI077"
layer: "L2"
card_type: "paper_card"
title: "Dual Time-Interleaved Successive Approximation Register ADCs for an Ultra-Wideband Receiver"
paper_id: "TI077"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "伯克利_斯坦福_UCLA"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "比较器与异步SAR"
source: "tiadc-kb 0.9.0-preview.1"
---

# Dual Time-Interleaved Successive Approximation Register ADCs for an Ultra-Wideband Receiver

> [!info] 证据级别与审计
> 实际阅读原始 PDF 关键电路/时序和芯片实测图，包含 Fig./Table/PDF 页证据；下述关键结论由独立 researcher 的原图视觉复核再次确认。**核心图文已读，不等于全文逐晶体管精读、也不等于已复现网表**。旧文件名保留，避免断开原有 Obsidian backlinks。

## 架构与机制

dual I/Q independent 6-way time-interleaved SAR; duty-cycled dual preamps and early-DONE asynchronous shift/switch logic。p.5 Fig6–8 两个六路 ADC 中之一及bit-cycle；p.6 Fig9–10 shift/switch-register；p.7 Fig11–12 duty-cycled preamps+latch；p.8 Fig13 preamp Bode属于仿真；p.9 Fig15–17实测；p.10 Fig18与TableI功耗。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 测量条件与指标

TableI 500MS/s /800mVppdiff，SNDR(DC)20.2、SFDR24、THD−16dB；125MS/s 降速/降VDD SNDR(DC)25.4、SFDR39、THD−36dB；p.9 Fig16 frequency-dependent；fin170.56MHz p.9 Fig17频谱。

20.2 dB @500MS/s DC (Table I); 25.4dB @125MS/s under different VDD。不能将不同输入频率、不同供电或不同原型混合比较。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 功耗边界

**标题/摘要 7.8mW 每 ADC**；p.10 TableI 实测分项 analog0.97@1.2V +digital6.5@1.8V=7.47mW/ADC；正文约7.45mW/ADC，双I/Q约14.9mW。125MS/s改用1.4V digital降至约1.67mW/ADC。原文差异保留，不自行归一。

## 实测、仿真与未解决事项

7.8mW摘要和7.45/7.47mW测量表是不一致的口径/数值；双ADC总功耗约14.9mW而非7.8mW；Fig13前放仿真、58%速度改进为作者电路仿真，不是单独实测。

## 逐图索引与复现边界

p.5 Fig6–8 两个六路 ADC 中之一及bit-cycle；p.6 Fig9–10 shift/switch-register；p.7 Fig11–12 duty-cycled preamps+latch；p.8 Fig13 preamp Bode属于仿真；p.9 Fig15–17实测；p.10 Fig18与TableI功耗。

当前只完成关键图与关键测量条件核对；**未执行 Virtuoso 自动网表、器件级 Spectre/PVT 测试，未测任何新硬件数据**。

TI-SAR结构 077 2007 已核对核心图文 · 总表 TI077 · 原图来源索引
