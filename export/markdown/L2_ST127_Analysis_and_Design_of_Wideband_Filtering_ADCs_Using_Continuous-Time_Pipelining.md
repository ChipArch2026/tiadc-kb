---
card_id: "ST127"
layer: "L2"
card_type: "structure_card"
title: "Analysis and Design of Wideband Filtering ADCs Using Continuous-Time Pipelining"
paper_id: "TI027"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "伯克利_斯坦福_UCLA"
calib_mode: "background"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# Analysis and Design of Wideband Filtering ADCs Using Continuous-Time Pipelining

## 原图核查
> [!info] 本结构是 **连续时间流水滤波 ADC 内含 4路 TI-SAR 后端**，不是纯 4-way SAR。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- JSSC 2024 合订 PDF p.274 Fig.5：三个 CTP 阶段之间有 RC 滤波/量化残差传递，后端 4-way TI-SAR 量化输出经数字重建 FIR 对齐；tap 系数利用热噪声前台识别。等效 6th-order/106MHz Butterworth + 12.5bit 800MS/s ADC（作者等效说明）。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- Fig.13–15 p.279：100MHz BW 的 800MS/s 全速 73.5dB（fin20MHz），400MS/s half-rate 72.8dB；系统功耗59mW@1.2V；**不能单独归给 TI-SAR 后端**。
- 仍待运算放大器晶体管和完整 RC/数字重构 RTL 复现；这里只做到关键电路及测量原图核验。
TI027 JSSC 2024 Pavan 800MSps 4路 TI-Pipeline-SAR
## 结构导航与原论文（自动索引）

- **原论文**：TI027 JSSC 2024 Pavan 800MSps 4路 TI-Pipeline-SAR；**总表**：TI027
- **功能分类**：流水线、残差与噪声整形、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 018 2026 核心图文、TI-SAR结构 022 2025 已核对核心图文、TI-SAR结构 025 2025 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
