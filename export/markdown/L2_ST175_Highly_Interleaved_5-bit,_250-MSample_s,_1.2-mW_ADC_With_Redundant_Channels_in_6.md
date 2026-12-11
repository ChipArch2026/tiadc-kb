---
card_id: "ST175"
layer: "L2"
card_type: "structure_card"
title: "Highly Interleaved 5-bit, 250-MSample/s, 1.2-mW ADC With Redundant Channels in 65-nm CMOS"
paper_id: "TI075"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "伯克利_斯坦福_UCLA"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "TI-ADC整机与交织组织"
source: "tiadc-kb 0.9.0-preview.1"
---

# Highly Interleaved 5-bit, 250-MSample/s, 1.2-mW ADC With Redundant Channels in 65-nm CMOS

## 全局无源顶板采样与残余时偏
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **原图可见｜PDF p.5 Fig.7(a)(b)**：普通每通道顶板开关被拆成共享全局开关 $S_G$ 与每通道开关 $S_{Ti}$。两者同时导通时采样；$S_G$ 先断开并定义共同采样时刻，因此理想情况下各通道的 clock skew 不再直接决定采样瞬间。
- **误差项｜PDF p.5 Eq.(5)–(6)**：共享节点寄生 $C_{par}$ 仍把 per-channel switch 的时间误差耦合为残余电压误差。原文定义
 $$
 a=\frac{C_{par}}{C_{par}+C_{Si}}.
 $$
- $a$ 越小，通道开关时偏通过电容分压耦合到采样电压的比例越小。文中按每个 14 通道 block 设置一个采样网络（共 3 个 $S_G$），使贡献 $C_{par}$ 的布线/扩散负载来自 14 路而不是全部 42 路。
- **扩展采样窗口｜PDF p.5 Fig.8**：增加 $S_{TPi}$ 预采样阶段，让窗口可跨通道重叠以缓解短窗口建立问题；代价是多个通道会同时作用于共享网络，需要管理电荷注入、串扰、节点瞬态和输入驱动负载。原文指出顶板方案在高于 8-bit 时难以把 $C_{par}$ 压低，需考虑 bottom-plate global switch 或其他方案。

## 冗余通道组织
- **论文报告｜PDF p.4 Fig.5–6**：42 个物理通道分 3 个 block，每 block 12 active + 2 redundant；一次运行 36 路，冗余选择用于筛除制造失配较大的通道。
- **校准边界｜PDF p.9 Table V**：冗余通道选择在 test time 片外完成，运行期间不持续执行该项选择。24 颗样品的 yield 从 10/24 提高到 21/24；这是论文报告的样本结果，量产 yield 需要额外统计验证。

## 实测指标与复现重点
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **实测｜PDF p.7 Table II**：250 MS/s、$f_{in}=117$ MHz 时 SNDR 28.4 dB、SFDR 47.5 dB。
- **功耗｜PDF p.7 Table II**：约 1.2 mW，来自 0.8 V core 与 1.2 V sampling 双电源；外部 I/O 和片外冗余筛选开销不计入。
- **复现重点**：$S_G/S_{Ti}/S_{TPi}$ 的开关顺序、采样电容和 $C_{par}$ 比例、重叠窗口内的 charge injection/crosstalk、block 输入电容，以及 test-time channel scoring 的可观测量。分析时保留理想共享采样时刻与芯片上寄生电容残差这两个层次。

**原论文笔记**：TI075 JSSC 2008 Ginsburg 250MSps 5b TI-SAR
## 结构导航与原论文（自动索引）

- **原论文**：TI075 JSSC 2008 Ginsburg 250MSps 5b TI-SAR；**总表**：TI075
- **功能分类**：TI-ADC整机与交织组织、采样与自举开关
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、56GSps 参数增益采样保持前端、72GSps 层级交织采样前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
