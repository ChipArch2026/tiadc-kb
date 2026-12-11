---
card_id: "ST138"
layer: "L2"
card_type: "structure_card"
title: "A 10GS/s 7b Time-Interleaved Time-Domain ADC with Speed-Enhanced Bootstrapped Switch"
paper_id: "TI038"
arch_family: "ti_sar"
signal_domain: "voltage_time"
venue_group: "Other_Preprint"
research_group: "其他高校与工业界"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "时间域VTC/TDC与时量化"
source: "tiadc-kb 0.9.0-preview.1"
---

# A 10GS/s 7b Time-Interleaved Time-Domain ADC with Speed-Enhanced Bootstrapped Switch

## 原图与可复用的时间域结构
> [!warning] IEEE ASID 2023 PDF p.1–4：关键电路与时序已目视，但 Section III 只有 Cadence Virtuoso **仿真结果**，不是硅片测试。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- 10GS/s bootstrap 输入采样被分给 4-way 2.5GS/s VTC→7b SAR-TDC；Fig.4/5 的 phase discriminator + selectable Vernier delay/MUX 量化时差（full-scale≈128ps，LSB≈2ps）。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- Fig.6/7 是加强门极建立的 bootstrap discharge paths，Fig.8/9 为 triple-latch feedforward comparator 与异步时间域复位。若借鉴到常规电压域 SAR，必须重新分析比较器/采样节点，而不能照搬性能。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- Fig.10 的 40.12dB **SNR**、50.08dB SFDR、6.37bit ENOB：均为作者标注的 **simulation** at fin4.41GHz；**没有已核实的测量功耗**。
- 对照时仅技术同类，未证实对其它时间域 ADC 的直接技术演化。
TI038 Other_Preprint 2023 Yu 10GSps 7b 4路 TI-SAR
## 结构导航与原论文（自动索引）

- **原论文**：TI038 Other_Preprint 2023 Yu 10GSps 7b 4路 TI-SAR；**总表**：TI038
- **功能分类**：采样与自举开关、比较器与异步SAR、时间域VTC/TDC与时量化、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、38GSps 低占空比加速自举采样开关、56GSps 参数增益采样保持前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
