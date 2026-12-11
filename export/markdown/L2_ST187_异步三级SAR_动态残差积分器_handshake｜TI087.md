---
card_id: "ST187"
layer: "L2"
card_type: "structure_card"
title: "异步三级SAR/动态残差积分器/handshake｜TI087"
paper_id: "TI087"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "ISSCC"
research_group: "其他高校与工业界"
calib_mode: "hybrid_fg_bg"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# 异步三级SAR/动态残差积分器/handshake｜TI087

> [!info] 图源：TI087 ISSCC 2017 Vaz TI-Pipeline-SAR，ISSCC 2017 16.1，Fig.16.1.1–16.1.7。源 PDF 实际图版已核对，非AI绘制。

## 原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 结构、关键时序与实测依据

- Fig.16.1.1: RF mode interleaves 2GS/s units; each uses 4×500MS/s SAR slices, with three 5-bit async pipeline stages and 2 dynamically integrated residue amps.
- Fig.16.1.2: interstage READY handshake resets following stage and starts residue integration only after fine stage ready; asynchronous timing tracks process and sampling frequency.
- Fig.16.1.3: current-feedback NMOS source follower input buffer, open-loop folded-cascode residue-integrator, calibratable integration timing using controlled delay.
- Fig.16.1.4–5: measured DNL/INL and RF SNDR/SFDR; foreground capacitor/comparator/gain calibration versus background gain and offset drift.

## 边界与资料入口

- Measured 4GS/s RF mode, fin1.9GHz -1dBFS SFDR67/SNDR57.3dB; low fin200MHz peak SNDR64/SFDR76dB; area1.04mm²
- 513mW at4GS/s measured including input buffers282mW, ADC core142mW, digital calibration89mW; full RF mode distinct from two-channel IQ mode
- Do not take 64dB peak SNDR at200MHz as 4GS/s Nyquist SNDR. 513mW contains 282mW input buffers; a backend-only power figure is 142mW but excludes calibration and front end.

TI087 ISSCC 2017 Vaz TI-Pipeline-SAR · TI087 · 按电路功能查原始论文
## 结构导航与原论文（自动索引）

- **原论文**：TI087 ISSCC 2017 Vaz TI-Pipeline-SAR；**总表**：TI087
- **功能分类**：输入缓冲与宽带接口、流水线、残差与噪声整形、比较器与异步SAR、数字校准与失配修正
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：56GSps 参数增益采样保持前端、72GSps 交叉耦合线性化输入缓冲、TI-SAR结构 084 2023 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
