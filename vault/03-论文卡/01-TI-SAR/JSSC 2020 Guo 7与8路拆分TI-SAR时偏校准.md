---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2020
author: Mingqiang Guo; Jiaji Mao; Sai-Weng Sin; Hegong Wei; Rui P. Martins
doi: 10.1109/JSSC.2019.2945298
architecture: 7-8-split-TI-SAR
fs_gss: 1.6
resolution_bits: 10
sndr_db: 54.2
sfdr_db: 67.1
power_mw: 12.2
power_scope: ADC核心；数字失配校准在片外
tags: [paper, ti-sar, split-adc, skew, calibration]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "数字校准与失配修正"
calib_mode: "background"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
circuit_modules: ["TI-ADC整机与交织组织", "交织时钟与时偏调节", "数字校准与失配修正"]
mismatch_focus: ["timing_skew"]
paper_id: TI035
---
# JSSC 2020 Guo 7与8路拆分TI-SAR时偏校准

> [!info] 原文与范围
> Mingqiang Guo 等，*A 1.6-GS/s 12.2-mW Seven-/Eight-Way Split Time-Interleaved SAR ADC Achieving 54.2-dB SNDR With Digital Background Timing Mismatch Calibration*，JSSC 55(3)，pp. 693 起，DOI 10.1109/JSSC.2019.2945298。PDF 第 15 页起。已核查摘要、原理及 Fig. 4–5 原页和部分测量正文；其他电路图及频谱细节未全部逐项复核。

## 拆分交织解决什么问题

传统单个参考 ADC 只在部分采样时刻接入输入，会导致驱动器看到的瞬时采样负载变化，产生额外杂散（Fig. 1–3，pp. 694–695）。本文将 ADC 拆成两组同总采样率、但通道数互素的交织阵列，以轮流重合的采样时刻进行相互误差估计。实际芯片采用 7 路和 8 路两组；这不是把 15 路简单合并成 15 倍总速率。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 4–5、p. 696（合订本 PDF 第 18 页）：图 5 是便于理解的 **3/4 路例子**，不是芯片的 7/8 路实际规模。两组各自输出汇合后平均；每个输出时刻两组各有一个子转换器参与采样，作者以该方式维持相对于传统参考 ADC 方案更恒定的输入负载（具体等效取决于电容与开关设计）。

## 时偏检测

同一时刻两组 ADC 的输出之差与时偏和输入斜率相关；论文采用数字 FIR 微分估计输入导数，并使用 LMS 更新校正参数（Fig. 6、Eq. 3–4，pp. 696–697）。实际为**数字输出修正**，不能误写成论文中使用 DCDL 调整物理采样时钟。输入带宽、可观测性和有限样本会影响估计；文章还讨论不同 Nyquist 区的微分器处理，不能假设任意输入都收敛。

## 指标与功耗边界

28 nm，1.6 GS/s、10 bit；摘要报告近 Nyquist 输入 **54.2 dB SNDR、67.1 dB SFDR**，ERBW 2.5 GHz。ADC core 12.2 mW，**失配校准在片外**，不等于整套算法功耗（p. 693）。论文还报告数字部分的功耗估计，不能与芯片实测混为一谈；需结合 Fig. 19–23 和对应测试条件进一步核对（pp. 702–703）。

关联结构：[[7与8路拆分交织及数字时偏修正]] · [[JSSC 2020 Guo 7与8路拆分TI-SAR时偏校准#TI035|总表 TI035]]。未运行任何复现实验。
