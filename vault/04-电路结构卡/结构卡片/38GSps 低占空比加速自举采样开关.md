---
type: ic_structure
structure_id: "ST129"
category: "采样与自举开关"
year: 2023
venue: "JSSC"
process: "22 nm FinFET"
source_paper: "[[JSSC 2023 Zhu 38GSps 自举开关和流水SAR]]"
status: 已核对核心图文
aliases: ["bootstrap", "bootstrapped switch", "自举开关", "38GS/s"]
contains: []
part_of: []
compares_with: ["ST001"]
derived_from: []
relation_status: 技术对照，不表示直接继承
tags: [电路结构, ti-adc, ti-sar, bootstrap]
module_types: ["采样与自举开关"]
paper_id: TI029
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
calib_mode: "calibration_free_or_uncalibrated"
venue_group: "JSSC"
research_group: "其他高校与工业界"
mismatch_focus: ["none_or_single_channel"]
topology_note: "采样开关"
---
# 38GSps 低占空比加速自举采样开关

> [!info] 原文定位
> [[JSSC 2023 Zhu 38GSps 自举开关和流水SAR]]，Fig. 5–7，印刷 pp.2303–2304（PDF pp.181–182）；Rank-2 负载组成见印刷 p.2302。该卡描述论文中的采样前端与开关方案，不代表已获得晶体管网表或器件尺寸。

## 设计动机：降低输入负载与快速启动之间的矛盾

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 5(a) 可见第一 Rank 的 T/H、source-follower buffer、长布线、第二 Rank 开关及 $C_{DAC}$ 负载；Fig. 5(b) 是 Rank-1 hold 期间的 Rank-2 小信号模型。正文给出的 layout-extracted Rank-2 buffer 负载约 151 fF：routing 约 64%、source-follower 输出电容约 17%、四个 bootstrapped switches 约 19%（JSSC 印刷 p.2302）。

25% duty-cycle 让同一时刻导通的 Rank-1 采样支路变少，有利于放宽输入 buffer 带宽和降低 interleaver 功耗；代价是 T/H 启动窗口缩短。Fig. 5(c) 的 7-bit settling 模型对比约 9 GHz（25% duty）与约 15 GHz（50% duty），图中 hold time 分别为 157 ps 和 105 ps。Fig. 5(d) 显示 $\tau_{unit\_ADC}$ 从 6.25 ps 增到 13.25 ps 时，settling time 由 105 ps 增至 128 ps。以上数字属于提取负载/模型分析，不是独立硅测量。

## Fig. 6：开关启动增强路径

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

原图与正文显示：时钟相位 $\phi$ 直接驱动 $M_{N1}$ 的栅节点；低阈值 $M_{N1}$ 把 boost 电压传给主开关 $M_{NSW}$ 的栅极，$M_{N5}$ 在进入 track 后快速拉高该节点。$M_{P1}$、$M_{P2}$ 的 N-well loading 仍引起电容分压，因此实际栅压不能假设为理想 $V_{DD}$。作者的版图后 transient 仿真报告更宽开关脉冲、更快 startup 和更好的跟踪；在 38 GS/s 的 4.75 GHz 有效 $f_s/8$ T/H 下，相对传统开关的 ENOB 仿真改善为 20 GHz 输入约 0.75 bit、30 GHz 输入约 1.1 bit。均是仿真，不是开关或 ADC 芯片独立实测。

## Fig. 7：保持期馈通

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

相反输入极性的 dummy switch 配合 gate-grounding network，目标是使 dummy 栅网络阻抗接近主 $M_{NSW}$ 栅网络。Fig. 7 和正文报告 Nyquist 输入 T/H 仿真中的 hold-phase feedthrough 从 1.7 mVppd 降至 36 µVppd，作者称约改善 1 bit ENOB。不可将该仿真数字写作硅上实测性能。

## 整机指标边界

TI029 是 32 路、38 GS/s、7 bit、22 nm FinFET pipeline-SAR ADC。Fig. 20 在 18.99 GHz 输入处给出 SNDR 35.6 dB、SFDR 43.7 dB，正文 SFDR 为 43.8 dB；保留图文差异。Table I 总功耗为 119.7 mW，其中 unit ADC+clock generation 82.65 mW@0.85 V，interleaver 37.05 mW@0.9 V。它不是单独 bootstrap switch 功耗；各 unit ADC offset 在片外扣除。详见 [[JSSC 2023 Zhu 38GSps 自举开关和流水SAR]]。

## 设计对照与复现

- 与 [[72GSps 双路径自举采样开关]]是技术对照、非演化关系：TI029用低占空比启动加速和 dummy grounding 抑制保持期馈通；TI007复制驱动路径改善栅节点上升/下降。当前没有证据表明两者直接引用或继承。
- 复现先搭两级 T/H+buffer+第二 Rank 负载模型，扫 25%/50% duty、buffer 带宽和 $\tau_{unit\_ADC}$；再按 Fig. 6 实现 startup 路径，最后按 Fig. 7 扫 dummy switch polarity 和 grounding-network impedance。将 track、hold feedthrough、settling、ENOB 分开测量。
- 151 fF 和 Fig. 5 的 settling 曲线可作模型锚点；器件尺寸、PDK、版图寄生及独立开关测试数据未齐，当前不能称为可直接复现的 transistor-level implementation。

## 阅读范围

本卡直接核对了原 PDF pp.181–182 的 Fig. 5–7 及对应正文；整机指标来自 Fig. 20/Table I。属于关键图文分析，不代表全篇逐页精读。

## 结构导航与原论文（自动索引）

- **原论文**：[[JSSC 2023 Zhu 38GSps 自举开关和流水SAR]]；**总表**：[[JSSC 2023 Zhu 38GSps 自举开关和流水SAR#TI029|TI029]]
- **功能分类**：[[按电路功能查原始论文#采样与自举开关|采样与自举开关]]
- **相似方案（技术对照，非引用/演化）**：[[72GSps 双路径自举采样开关]]、采样前端跨架构技术对照_20261105.canvas
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
