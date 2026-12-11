---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-09
venue: JSSC
year: 2023
author: "Yuanming Zhu; Tong Liu; Srujan Kumar Kaile; Shiva Kiran; Il-Min Yi; Ruida Liu; Julian Camilo Gomez Diaz; Sebastian Hoyos; Samuel Palermo"

pdf_page: 178
architecture: 32-way TI pipeline-SAR
channels: 32
fs_gss: 38
resolution_bits: 7
sndr_db: 35.6
power_mw: 119.7
power_scope: ADC power；偏移校正在片外，完整校准功耗待核实
tags: [paper, ti-sar, front-end, bootstrap]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "采样与自举开关"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "CDAC与参考网络"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI029
---
# 2023 Zhu 38GSps 层级TI Pipeline-SAR 与高速自举开关

> [!info] 原文和阅读范围
> Yuanming Zhu 等，*A 38-GS/s 7-bit Pipelined-SAR ADC With Speed-Enhanced Bootstrapped Switch and Output Level Shifting Technique in 22-nm FinFET*，JSSC 58(8)，正文印刷 pp.2300–2311；参考文献延至印刷 p.2312。合订本 PDF 正文 pp.178–189，References 续页为 p.190。本文完成的是关键图文核验，不是逐页全文或晶体管尺寸级复现。

## 32 路层级采样架构

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 3–4，印刷 p.2302（PDF p.180）：第一层 8 路 T/H 和 buffer，每一支驱动 4 路 unit ADC，共 32 路；奇偶分组时钟不重叠，用于降低采样串扰。38 GS/s 时首级相位为 4.75 GHz，子 ADC 时钟 1.1875 GHz（Fig. 8，p.2304）。首级与次级 buffer 的寄生和建立会影响带宽及线性。

## 自举开关的负载与建立时间（Fig. 5）

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 5(a) 把第一级 T/H、source-follower buffer、长布线、第二级开关和子 ADC 的 $C_{DAC}$ 负载放在同一等效前端中；Fig. 5(b) 给出 Rank-1 hold 期间的 Rank-2 小信号模型。正文 p.2302 报告 layout-extracted Rank-2 buffer 负载约 151 fF，其中长布线约 64%、source-follower 输出电容约 17%、四个 bootstrapped switches 约 19%。这是作者的提取/建模结果，不是独立开关实测。

Fig. 5(c) 的横轴为建立时间、纵轴为归一化误差，黑线标出 7-bit settling 门限；Fig. 5(d) 扫描 unit-ADC 时间常数。作者称 25% duty-cycle 下约 9 GHz Rank-2 带宽可达到 7-bit settling，50% duty-cycle 下约需 15 GHz；图中相应 hold time 标为 157 ps 与 105 ps。Fig. 5(d) 还显示 $\tau_{unit\_ADC}$ 从 6.25 ps 增至 13.25 ps 时，所需 settling time 从 105 ps 增至 128 ps。作者的设计动机是 25% 占空比时同时导通的 Rank-1 采样负载较少，可放宽输入 buffer 带宽并降低 interleaver 功耗；代价是 T/H 启动时间更短。以上是模型/仿真和作者解释，不能等同硅上独立量测。

## 开关启动增强拓扑（Fig. 6）

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 6，印刷 pp.2303–2304（PDF pp.181–182）：作者将主开关 $M_{NSW}$ 的栅极连接改为由时钟相位 $\phi$ 直接驱动 $M_{N1}$ 的栅节点；低阈值 $M_{N1}$ 导通后把 boost 电压传到 $M_{NSW}$ 栅极，$M_{N5}$ 在进入 track 时快速拉高该节点。正文同时指出 $M_{P1}$、$M_{P2}$ 的 N-well loading 仍造成电容分压，因此不应把栅极描述为理想地达到完整 $V_{DD}$。

版图后瞬态仿真显示更宽的开关导通脉冲、更快启动和更好的高速跟踪。对 38 GS/s 对应的 4.75 GHz 有效 $f_s/8$ T/H，作者报告相对传统 bootstrap 的有效位数改善：20 GHz 输入约 +0.75 bit、30 GHz 输入约 +1.1 bit；外推到 16 GHz 时钟的仿真约 +1.8 bit。这里均是 T/H/ADC 仿真比较，不是独立开关测量或硅上 ENOB 增益。

## 保持期馈通补偿（Fig. 7）

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 7，印刷 p.2304（PDF p.182）：图中对比有/无 dummy grounding 的保持期波形及局部放大。作者在相反输入极性的 dummy switch 上加入 gate-grounding network，使其阻抗与主 $M_{NSW}$ 栅网络相近；正文称在 Nyquist 输入的 T/H 仿真中，保持期馈通从 1.7 mVppd 降到 36 µVppd，并称约有 1-bit ENOB 改善。图中曲线和数值属于仿真结果，不是芯片独立测量。

## 子 ADC 输出电平切换

Fig. 10–11、印刷 pp.2305–2306：动态残差放大器先将差分输出存储到第二级 CDAC 两端，约建立至目标一半后切换底板到共模，通过电荷保持实现快速电平变换。作者分析称其需要约常规 CML 完整建立时间的 33%；这是文中模型/时序下的结论，不能直接当作任意负载下的实测速度提升。每级四位且有 1 bit 冗余，整机标称 7 bit。

## 芯片测量与口径

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 20，印刷 p.2310（PDF p.188）：38 GS/s、2.366 GHz 输入时 SNDR 38.52 dB、SFDR 49.8 dB；18.99 GHz 输入时图中标注 SNDR 35.6 dB、SFDR **43.7 dB**，正文写 **43.8 dB**，保留图文 0.1 dB 差异。DFT 32768 点，输出先作 1089 倍抽取。Table I，印刷 p.2311（PDF p.189）列 20 GHz 3-dB 带宽；正文 Fig. 22 报告包括键合线影响约 20 GHz，去嵌后约 28 GHz 是估计值。

Table I 报告 ADC 总功耗 119.7 mW，其中 82.65 mW 是工作于 0.85 V 的 pipeline-SAR unit ADC 与 clock generation，37.05 mW 是工作于 0.9 V 的 interleaver；不得把整机功耗写成开关功耗。测量中各 unit ADC offset 在片外扣除；其他校准和处理功耗边界未由本轮证据完整厘清，保留待核。

## 参考文献与关系边界

- Ref. [13]，PDF p.189：Y. Zhu et al., CICC 2022, “A 38 GS/s 7 b time-interleaved pipelined-SAR ADC with speed-enhanced bootstrapped switch in 22 nm FinFET”。题名与本文设计高度相似，属于会议版/前作待查线索；本地尚未找到 CICC 原文 PDF，暂不登记为已确认的 `same_design` 或技术继承关系。
- Ref. [18]，PDF p.190：A. S. Yonar et al., VLSI 2022, “An 8-bit 56 GS/s 64x time-interleaved ADC with bootstrapped sampler and class-AB buffer in 4 nm CMOS”。它是作者列出的相关先前工作；目前仅据 JSSC References 记录书目信息，不补造其电路细节或性能。
- 与 [[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]] 的双路径自举开关属于同一设计问题的技术对照：TI029强调低占空比启动增强与保持期馈通，TI007强调复制驱动路径改善栅节点转换；没有在本轮确立二者的引用或直接演化关系。

## 复现检查点

1. 先按 Fig. 5 的两级采样链搭建行为/小信号模型，使用 151 fF 作为论文报告的 Rank-2 buffer 负载起点，并分别记录布线、source-follower 输出电容和四只开关的贡献；扫 Rank-2 带宽和 25%/50% duty-cycle。
2. 按 Fig. 6 原图和正文建立开关级实现，分开测 startup、track settling、栅压与 N-well 寄生效应；复现论文 4.75 GHz 的 T/H 条件。器件尺寸、PDK、供电摆幅及版图寄生未由论文笔记完整确认，不能据此声称复现论文结果。
3. 按 Fig. 7 比较 dummy switch polarity 与 gate-grounding network，记录 Nyquist 输入下 hold-phase feedthrough 的峰峰值；把 1.7 mVppd → 36 µVppd 作为作者仿真参照，不当作硅上验收指标。

[[38GSps 低占空比加速自举采样开关|对应结构卡]] · [[JSSC 2023 Zhu 38GSps 自举开关和流水SAR#TI029|总表 TI029]] · 前端技术对照图
