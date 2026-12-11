---
card_id: "ST192"
layer: "L2"
card_type: "structure_card"
title: "Master T&H、无bootstrap顶板采样、FDSOI前放比较器｜TI092"
paper_id: "TI092"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "采样与自举开关"
source: "tiadc-kb 0.9.0-preview.1"
---

# Master T&H、无bootstrap顶板采样、FDSOI前放比较器｜TI092

> [!info] 图源：TI092 ISSCC 2014 Tual 8路 TI-SAR，ISSCC 2014 22.3，Fig.22.3.1–22.3.7。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.22.3.1–2: master top-plate T&H (100fF) captures 10GS/s signal, then successively charge-shares to eight 25fF SAR sampling caps; common sampling edge avoids separate per-channel input skew/bandwidth correction.
- Fig.22.3.3: LVT NMOS with forward body bias achieves fast master sampling without bootstrapping; no charge injection cancellation in this prototype.
- Fig.22.3.4: comparator preamp, clocked inverter and regenerative latch under FDSOI forward-body bias; figure is an actual topology, not only abstract.
- Fig.22.3.5: spectra at fs10GS/s and fin4.8/20GHz after off-chip offset spur subtraction; ENOB5.3 and4.6 correspond to different input frequencies.

## 边界与资料入口

- Measured 10GS/s, fin4.8GHz ENOB5.3b; fin20GHz ENOB4.6b, 20GHz analog input bandwidth; -3dBFS input; offset spurs calibrated OFF-CHIP, 0.009mm² core
- 32mW ADC core at1V including master T&H, input circuitry and 8 SAR quantizers; explicitly distinguish input driver stage ≈10mA from unknown external clock/source power; external 10GHz quadrature clocks supplied
- Do not call the 32mW measurement 'on-chip background offset calibration': offset mismatch is corrected off-chip in reported tests. 20GHz refers analog input test bandwidth, not sampling rate.

TI092 ISSCC 2014 Tual 8路 TI-SAR · TI092 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI092 ISSCC 2014 Tual 8路 TI-SAR；**总表**：TI092
- **功能分类**：采样与自举开关、CDAC与参考网络、比较器与异步SAR、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、38GSps 低占空比加速自举采样开关、56GSps 参数增益采样保持前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
