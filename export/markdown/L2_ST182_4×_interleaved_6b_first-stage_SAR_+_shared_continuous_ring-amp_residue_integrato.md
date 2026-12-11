---
card_id: "ST182"
layer: "L2"
card_type: "structure_card"
title: "4× interleaved 6b first-stage SAR + shared continuous ring-amp residue integrator + 4× interleaved 8b second-stage SAR, 2b redundancy and first-order NS"
paper_id: "TI082"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "清华_孙楠_揭路"
calib_mode: "hybrid_fg_bg"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# 4× interleaved 6b first-stage SAR + shared continuous ring-amp residue integrator + 4× interleaved 8b second-stage SAR, 2b redundancy and first-order NS

> [!info] 来源：ISSCC 2024 9.3，原PDF 9–11 (printed 172–173 core pages); Fig.9.3.1–9.3.6；对应 TI082 ISSCC 2024 He 1.6GSps 12b 4路 TI-Pipeline-SAR。原始图结构已目视，电路/版图/后仿未复现。

## 核心原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 关键复用电路与结构分类

- **PDF p.9（印刷 p.172），Fig.9.3.1–2（图版 p.10）。** 4-way 第一阶段6b SAR+共享连续 residue integrating amplifier+4-way 第二阶段8b SAR，2b级间 redundancy 得12b before OSR。放大器连续工作，不再在 interleaving 通道间 reset/reconnect Cf，避免常规共享 residue amp 的 memory/crosstalk。

- **Fig.9.3.2，PDF p.10。** 积分器输出经后级 digital differentiation (1−z⁻¹)，形成一阶 noise shaping；积分器边界由反馈比较器控制，不能当开环恒增益的 residue amplifier。

- **Fig.9.3.2–3。** 6b auxiliary SAR first-stage CDAC 约主CDAC的1/8，先做 MSB，使主CDAC只切一次产生residue；two-step reference settling 将 CDAC 的 reference charge redistribution 提前一个时钟相位，让 reference buffer 多一周期建立。

- **Fig.9.3.3，PDF p.10。** flying-capacitor ping-pong bias 改造 ring amp，使连续积分期间 AC-coupling bias 不必 reset；ringamp under PVT <0.5% settling error 是**作者仿真**，非硅后独立测试。

- **校准边界，PDF p.9。** Integrator gain/loss 用 dithering 后台修正；CDAC mismatch 与 comparator offset 为前台；作者称 OSR4 使 interleaving impairment out-of-band、不必另做skew calibration。这三个校准对象不得合写为背景时偏 LMS。

## 适用边界

- **技术定位：** interleaved pipeline-SAR with shared analog residue integrator。
- **性能及功耗：**measured complete ADC 12.5mW@1V, analog5.0+digital4.2+clock3.3mW; input buffer integrated; 200MHz BW, OSR4, measured fin20MHz。
- **限制：** 图级结构和ISSCC文章正文已直接核实；full circuit bias sizes和寄生闭环未重做；Fig.9.3.7芯片照片可能在后续图版，当前性能/功耗以文章及Fig.9.3.6为准。
- 不在没有直接引用或一致电路图证据时写 `derived_from`；没有自动生成Virtuoso电路或仿真。

TI082 ISSCC 2024 He 1.6GSps 12b 4路 TI-Pipeline-SAR · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：TI082 ISSCC 2024 He 1.6GSps 12b 4路 TI-Pipeline-SAR；**总表**：TI082
- **功能分类**：流水线、残差与噪声整形、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 018 2026 核心图文、TI-SAR结构 022 2025 已核对核心图文、TI-SAR结构 025 2025 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
