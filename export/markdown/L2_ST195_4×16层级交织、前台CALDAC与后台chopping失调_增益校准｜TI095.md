---
card_id: "ST195"
layer: "L2"
card_type: "structure_card"
title: "4×16层级交织、前台CALDAC与后台chopping失调/增益校准｜TI095"
paper_id: "TI095"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "hybrid_fg_bg"
primary_category: "采样与自举开关"
source: "tiadc-kb 0.9.0-preview.1"
---

# 4×16层级交织、前台CALDAC与后台chopping失调/增益校准｜TI095

> [!info] 图源：TI095 ISSCC 2013 Janssen TI-SAR，ISSCC 2013 26.2，Fig.26.2.1–26.2.7。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.26.2.1: 4 bootstrapped T/H each feed quarter ADC (QADC) containing16 radix-reduced 11b SAR slices, central BG engine and four local QCAL blocks.
- Fig.26.2.2–3: reduced-radix SAR current-steering main DAC, comparator preamp and bootstrapped chopping MUX; 12 SAR cycles plus resampling for 11 bits.
- Fig.26.2.4: SUCAL weights/offset/gain at startup with CALDACs; continuous BGCAL separately estimates front-end T/H offset/gain and subADC comparator drift with pseudo-random chopping.
- Fig.26.2.5–6: measured spurs after background calibration; jitter/skew residual measured or inferred from SNR rolloff, not an auto-skew correction loop.

## 边界与资料入口

- Measured 3.6GS/s, 1.2Vpp diff, 1.2V+2.5V rails, input BW>5GHz, THD≈−71dB DC and better than −55dB to2.5GHz, spur below −80dBFS following 1.5s background operation
- 795mW full chip ADC reported includes front-end T/H and startup/background calibration; 16k memory integrated; 110fs RMS jitter is estimated including external clock; 570fs RMS skew estimated, not corrected as background timing LMS
- Do not equate startup calibration, background offset/gain and uncorrected skew. 1.5s convergence from startup cannot be attributed to 16k sample memory length.

TI095 ISSCC 2013 Janssen TI-SAR · TI095 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI095 ISSCC 2013 Janssen TI-SAR；**总表**：TI095
- **功能分类**：采样与自举开关、CDAC与参考网络、数字校准与失配修正、交织时钟与时偏调节
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、38GSps 低占空比加速自举采样开关、56GSps 参数增益采样保持前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
