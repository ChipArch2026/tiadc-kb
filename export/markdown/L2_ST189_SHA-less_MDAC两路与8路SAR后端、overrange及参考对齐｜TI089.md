---
card_id: "ST189"
layer: "L2"
card_type: "structure_card"
title: "SHA-less MDAC两路与8路SAR后端、overrange及参考对齐｜TI089"
paper_id: "TI089"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# SHA-less MDAC两路与8路SAR后端、overrange及参考对齐｜TI089

> [!info] 图源：TI089 JSSC 2015 Brandolini TI-Pipeline-SAR，JSSC 2015 12，Fig.JSSC Fig.1–2, extra calibration/measurement figures in 13-page paper。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- JSSC original PDF p.2 Fig.2: two SHA-less 2.5b interleaved MDACs at 2.5GS/s generate amplified residue consumed by 8 interleaved 8b SARs at625MS/s.
- No stand-alone front sample-hold amplifier: MDAC overlap sampling/hold/residue timing, demanding an overrange calibration loop to correct MDAC/SAR timing mismatch.
- Fig.2 and JSSC p.1–2: SAR reference-alignment foreground loop reduces MDAC vs SAR fullscale mismatch; distinct from interchannel timing skew calibration.
- JSSC abstract p.1 measured noise and THD at500MHz and2.35GHz; reported 55.8dB SNR excluding PLL contribution is derived/conditional, NOT the actual 2.35GHz SNR.

## 边界与资料入口

- Original JSSC abstract: input500MHz SNR57.1dB, THD -61.8dB; fin2.35GHz SNR46.8dB including integrated PLL noise (estimated 55.8dB SNR if PLL noise excluded), THD -54.7dB
- 150mW chip ADC under 1.8V MDAC and 1V SAR rails; PLL jitter contaminates measured 2.35GHz SNR. Confirm exact power inclusion from detailed JSSC measurement section before cross-paper FoM ranking
- Same design as ISSCC2015 26.6; one project/chip, do not count two. JSSC extended version is the primary paper. Do not put SNR in SNDR field.

TI089 JSSC 2015 Brandolini TI-Pipeline-SAR · TI089 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI089 JSSC 2015 Brandolini TI-Pipeline-SAR；**总表**：TI089
- **功能分类**：流水线、残差与噪声整形、数字校准与失配修正、CDAC与参考网络
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 018 2026 核心图文、TI-SAR结构 022 2025 已核对核心图文、TI-SAR结构 025 2025 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
