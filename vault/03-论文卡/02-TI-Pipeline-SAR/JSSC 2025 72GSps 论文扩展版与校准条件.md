---
type: paper-extension
status: 核心图文已读
created: 2026-11-03
updated: 2026-11-09
venue: JSSC
year: 2025
author: Yannan Zhang; Minglei Zhang
doi: 10.1109/JSSC.2025.3624240
tags: [ti-adc, zhang-minglei, pipeline-sar, paper-version]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "采样与自举开关"
calib_mode: "background"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "数字校准与失配修正"]
mismatch_focus: ["timing_skew"]
paper_id: TI007
---
# JSSC 2025 72GSps 论文扩展版与校准条件

> [!info] 身份与来源
> Yannan Zhang、Minglei Zhang 等，*A 72-GS/s 9b Time-Interleaved Pipeline-SAR ADC Achieving 55.3/49.3-dB SFDR at 20-GHz/Nyquist Inputs in 16-nm FinFET*，JSSC 60(12)，pp. 4515–4531，DOI 10.1109/JSSC.2025.3624240。原文作者、采样率、工艺、性能与参考文献 [20] 表明它是 [[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]] 的期刊扩展，属于同一成果，不在总表重复计为独立芯片。已阅读主要架构、前端、采样、单通道、测量及附录段落；视觉核对 Table II、Fig. 11、20、21。剩余图和公式还需要逐项核查。

## 1. 为什么是 2 × 8 × 4

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Table II，p. 4518：作者比较 64 通道的多种层级划分。论文选择 $M$-$N$-$K=2$-$8$-$4$，即两个输入 buffer、每个 buffer 驱动 8 个首级 T/H，每个 T/H 后接 4 个 ADC，总计 64 个通道；首级 track 为 27.78 ps。更少输入 buffer 会减小输入负载，却使首级 track 缩短；更多 buffer 会增加输入寄生及失配来源（Fig. 2–3，pp. 4518–4519）。这是带参数化负载、仅计输入缓冲功耗的特定仿真模型，不是任何工艺和应用的全局最优解。

## 2. 高速自举开关到底优化哪里

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 11，印刷 p. 4522：从 conventional 到 auxiliary-path，再到 fully split，关键变化是把除采样开关 $M_{SW}$ 外的控制器件移出 $V_{BST}$ 主控制环，降低其电容负载。Fig. 11(c) 的 $C_{B1}=284$ fF、$C_{B2}=200$ fF，总计 484 fF，与 Fig. 11(a)/(b) 的 $C_B=484$ fF 相同；这是在相同总电容预算下重新分配 overdrive。给 $C_{B1}$ 分配更多 boosting capacitance 可提高 $M_{SW}$ 的栅驱动、降低 $R_{ON}$；$M_{4A}/M_{4B}$ 加快 turn-on。hold 阶段 normally-off dummy booster 将交叉采样开关栅极拉到地以抵消 feedthrough，dummy 省略 $C_{B1}/C_{B2}$。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 12，印刷 p. 4522：在 0.8 V、600 mVppd 的 post-layout 条件下，fully split 相对前一 bootstrap 方案约提升 6–10 dB SFDR；同时 $V_{BST}$ 高约 150 mV、turn-on 窗口多于 5.2 ps。非自举 NMOS 基线使用 1.1 V、$V_{CM}=0.30$ V，供电/共模不同。4.5 GS/s 下 1.96 mW 是 bootstrap switch 连同 clock driver 的仿真功耗；0.3 mW 是非自举方案的 clock-driver-only 功耗，不能直接相减或宣称总功耗差。以上为单元电路/版图后仿真，非硅上独立开关测量。进一步的复现边界见 [[72GSps 双路径自举采样开关]]。

## 3. 同一成果的两版校准表述需分开

> [!warning] 会议信息与期刊测量文字不能混写
> - **会议 digest** p. 436：称 ISG 不需校准；测量部分写 TI offset/gain 和级间 offset 前台校准、时偏由 Nyquist 输入片外估计并片上一次修正，带宽失配和 ISG 不校准。Fig. 24.5.5 的供电扫描标注不同供电下重新校准 TI artifacts。
> - **JSSC** p. 4526：明确写 unit ADC 的 offset 和 ISG 通过片上 8-bit 调节做前台校准，测量期间冻结；文中第二级参考电压的调节码用于 ISG correction。剩余通道 offset/gain 在片外后台数字修正，时偏在片外后台估计、由片上数字控制延迟修正；对每个输入频率和供电条件执行时偏及残余 offset/gain 校准。带宽失配不校准，393.6 mW 不含片外估计功耗。
> - 另一个特定实验 **JSSC Fig. 22(a)** p. 4527：供电从 −5% 到 +10% 时，文中称固定所有 tuning codes，只做残余 offset/gain 数字校准。它不同于把所有校准系数都冻结。
>
> 两版的 ISG 和时偏处理描述存在明显差异，现有材料不足以判断是测量流程变化、术语范围差异还是文字问题；应保留双方原意，向作者确认，不能无依据断定哪版错误，也不能再概括成“完全无 ISG 校准”或“完全没有后台估计”。

## 4. 两音测试为什么重要

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 20、p. 4526：35.6704 GHz 输入下，−4.0 dBFS 时 SNDR 为 37.0 dB；同频率幅度 −7.2 dBFS 时为 34.7 dB。仅比较“Nyquist SNDR”而忽略输入幅度会掩盖这一条件。输出已降采样 2295 倍。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 21、p. 4527：5.3569 GHz / −6 dBFS 和 31.0473 GHz / −7 dBFS 双音同时输入，作者报告 timing spurs 低于 −55 dB。文章指出单音时 timing skew 与残余 gain 校准可能部分掩盖带宽失配，所以双音可以提供更有用的补充证据；它仍不足以证明所有宽带调制信号均满足同一性能。

## 5. 适合当前研究的实验

1. MATLAB 建立 64 路 2×8×4 的采样调度，分别注入频率无关采样时偏和通道 RC 差异；使用一致的校准码比较单音及双音镜像。记录校准前后、带宽失配是否启用。
2. 建立不同信号与电源条件下的测试矩阵：固定全部代码、仅重新调整数字 offset/gain、重新估计 skew 三组分别测，不能把它们归为一个 PVT 曲线。
3. Virtuoso 单独对比 Fig. 11 三种开关时，匹配总自举电容、负载、输入幅度、供电和时钟边沿，记录 $V_{BST}$、采样开关栅源电压、实际 track 时间、器件应力与失真。再逐步加入布线和输出负载；当前尚未仿真。

关联：TI-ADC 总调研表与入门总结、张明磊教授论文与TI ADC研究入口。

