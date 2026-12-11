---
card_id: "ST151"
layer: "L2"
card_type: "structure_card"
title: "An 11b 450 MS/s Three-Way Time-Interleaved Subranging Pipelined-SAR ADC in 65 nm CMOS"
paper_id: "TI051"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
calib_mode: "background"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# An 11b 450 MS/s Three-Way Time-Interleaved Subranging Pipelined-SAR ADC in 65 nm CMOS

## 结构图与时间组织
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **原图可见｜PDF p.2 Fig.1**：第一阶段由全速 **2-bit Flash** 与三路 **4-bit SAR 子 ADC**组成；三路按采样相位轮转。第一阶段残差经共享 **×4 放大器**送入第二阶段三路 **6-bit SAR**，不是三颗并行的完整 11-bit ADC。
- **原文说明｜PDF p.2 Fig.1 正文**：两级各解析约 6 bit，并用 1-bit stage overlap 留出误差容限；数字组合后得到 11-bit 输出。复现时应先确认级间码权、残差极性及冗余判决范围，再对照图里的 MUX 与解码路径。
- 采样使用 master switch 与 TI slave switches 对齐采样时刻；结构本身用于约束通道时序，不等同于一个通用数字时偏后台校准器。

## EDC 与偏置校准
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **原图可见｜PDF p.7 Fig.6(b)**：EDC 位于一位 SAR 控制器中，图内给出 SR 控制及 EDC 子逻辑的晶体管实现；Fig.6(a) 对应比较器输出到 SAR 控制的信号行为。
- **原文报告｜PDF p.7 Fig.6、Sec. IV-C**：控制器保存比较器输出并解码为 DAC 开关控制；作者报告 EDC 用于降低大码跃迁错误。这里不把逻辑级功能延伸成未经逐状态推导的完整门级算法。
- 论文所述 comparator / op-amp offset calibration 在片上；没有通用数字输出后处理来校正 gain 与 channel skew。

## 实测指标与复现边界
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **实测｜PDF p.9 Fig.12**：10 MHz 输入、450 MS/s 下校准后 SNDR 59.6 dB、SFDR 70.4 dB；near-Nyquist 221 MHz 为 56.2/65.5 dB。峰值 SNDR 60.8 dB 来自 **PDF p.10 Table I**，不能与固定频点数据混写。
- **功耗｜PDF p.9 正文、p.10 Table I**：7.4 mW = analog 2.5 mW + digital 4.9 mW，包含片上逻辑、时钟和 offset calibration；输入与参考 buffer 未集成，参考电压外供。
- **复现重点**：共享 Flash / 三路 subrange / ×4 残差级的码权与时序、一级冗余、EDC 控制器，以及片上 offset 校准。外部 input/ref buffer 的功耗和噪声必须在复现预算中另列。

**原论文笔记**：TI051 JSSC 2016 Zhu 450MSps 11b 3路 TI-Pipeline-SAR
## 结构导航与原论文（自动索引）

- **原论文**：TI051 JSSC 2016 Zhu 450MSps 11b 3路 TI-Pipeline-SAR；**总表**：TI051
- **功能分类**：流水线、残差与噪声整形、TI-ADC整机与交织组织、比较器与异步SAR
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 018 2026 核心图文、TI-SAR结构 022 2025 已核对核心图文、TI-SAR结构 025 2025 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
