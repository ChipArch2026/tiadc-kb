---
card_id: "ST197"
layer: "L2"
card_type: "structure_card"
title: "动态残差放大6+7b两级SAR与片外Matlab三步校准｜TI097"
paper_id: "TI097"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# 动态残差放大6+7b两级SAR与片外Matlab三步校准｜TI097

> [!info] 图源：TI097 ISSCC 2012 Verbruggen 2路 TI-Pipeline-SAR，ISSCC 2012 27.5，Fig.27.5.1–27.5.7。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.27.5.1: shared full-rate bootstrapped front sampling switch turns off before two interleaved coarse 6b SAR branches to avoid timing skew; each contains dynamic residue amp and fine 7b SAR.
- Fig.27.5.2: step-down CDAC coarse and fine stages, comparator-driven asynchronous bit-level decisions and series sampling capacitor in coarse stage.
- Fig.27.5.3: dynamic integrating residue amplifier and fine SAR handshake; no continuously biased closed-loop OTA required.
- Fig.27.5.4–6: measured INL/DNL, near-Nyquist SNDR and energy. Foreground calibration runs via PC Matlab for comparator offset, amp gain, MSB size and channel gain/offset.

## 边界与资料入口

- Measured 250MS/s@1.1V, low fin SNDR58.7dB/9.5ENOB; Nyquist >56dB; 10MS/s mode 70µW; gain/offset/cap mismatch 3-step OFFLINE calibration via PC Matlab
- 1.7mW chip ADC @250MS/s, 1.1V; reference input and PC MATLAB-controlled calibration external; not proof of on-chip background LMS loop
- Source explicitly says calibration controlled via Matlab on PC. Do not classify as fully on-chip background calibration; 70µW at10MS/s is another rate/operating point.

TI097 ISSCC 2012 Verbruggen 2路 TI-Pipeline-SAR · TI097 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI097 ISSCC 2012 Verbruggen 2路 TI-Pipeline-SAR；**总表**：TI097
- **功能分类**：采样与自举开关、比较器与异步SAR、流水线、残差与噪声整形、数字校准与失配修正
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、38GSps 低占空比加速自举采样开关、56GSps 参数增益采样保持前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
