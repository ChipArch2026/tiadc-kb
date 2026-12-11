---
type: paper
status: 核心图文已读
created: 2026-11-03
updated: 2026-11-03
venue: CICC
year: 2026
author: Yue Cao; Yi Shen
doi: 10.1109/CICC65509.2026.11509551
architecture: shared-TH-TI-MDAC-SAR
channels: 4 MDAC and 8 backend SAR
fs_gss: 4
resolution_bits: 12
sndr_db: 58.3
sfdr_db: 77.9
power_mw: 79.8
power_scope: 包括片上输入缓冲；后台校准算法片外，功耗不计
tags: [paper, ti-adc, pipeline-sar, shared-sampling, calibration]
venue_group: "CICC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "西电_朱樟明_刘术彬_沈易"
circuit_modules: ["流水线、残差与噪声整形", "数字校准与失配修正"]
mismatch_focus: ["offset_mismatch"]
paper_id: TI002
---
# CICC 2026 Cao 单采样四路MDAC与后台位权校准

> [!info] 来源与进度
> Yue Cao、Yi Shen 等（西安电子科技大学），*A Timing-Skew-Free 12-bit 4-GS/s Pipelined TI-SAR ADC with a T/H-Based TI MDAC and a Combined Bit-Weight and Offset Background Calibration*，CICC 2026，DOI 10.1109/CICC65509.2026.11509551。四页全文已阅读；视觉核对 Fig. 2–8，尚未对所有元件逐节点复核，也没有补充电路尺寸或完整芯片仿真。

## 一、先说设计动机

传统流水转换器的第一级要在很短的一个时钟相位内完成余量放大，4 GS/s 时周期仅 250 ps，留给放大器稳定的时间尤其有限。本文让**一个共享的前端采样保持电路**工作在全速，之后用四套 MDAC（乘法数模转换器，用于产生并放大残差）轮流处理保持值，再由八路后级 SAR 转换。这样延长每个 MDAC 的可用时间，却不需要给每个支路单独安排直接输入采样时刻。

## 二、如何运作

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 2、p. 2：输入先由单个 T/H 与 3-bit flash 并行采样；保持的信号以电荷共享被动传到选择的一个 MDAC，衰减约 0.5 倍。四路 MDAC 交替工作，给残差放大约 700 ps（约 $2.8\times250\,\mathrm{ps}$）。后端是 8 路、每路 10-bit SAR；与前级含 1-bit 冗余后形成标称 12-bit 输出。

该时间预算不是说整个 ADC 的采样周期变成 700 ps：前端仍以 250 ps 周期接收新样本，各个 MDAC 在不同流水周期重叠工作。共享 T/H 避免常规多路直接输入采样造成的那一类通道间 timing skew，但 flash 与 T/H、共享开关、信号路径及后端仍有非理想，不能推断零抖动或零失配。

设计前端 $C_S=500\,\mathrm{fF}$、输入约 1.4 Vpp；作者设环形放大器闭环增益 10.28、乘上约 0.5 的共享衰减得到有效级间增益约 5.14，而不是混为同一个放大器增益（p. 2）。Table I 是仿真噪声预算：总输入等效噪声 163.5 nV²、其中 kT/C 噪声占 54.4%；这是设计仿真，不是单独实测噪声分解。

## 三、如何复用后台校准数据

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 3–5、p. 3：每个 flash 比较器附近设置 proximity detector，只在输入接近决策阈值时用伪随机 PN 替换比较结果，并使 LMS 统计后级码。在两个 PN 状态下分别学习 $W_{i,0}$ 和 $W_{i,1}$；两者的**差**反映对应 thermometer code 的有效位权，用来修正数字输出；两者均值

$$
D_{CM,i}=\frac{W_{i,0}+W_{i,1}}{2}
$$

用于识别第一级偏置，把该值向论文的目标码 511.5 对齐来调整对应 flash 比较器 offset。论文指出增益误差、电容失配映射为位权误差，flash/RA offset 和量程失配会消耗冗余。本文复用同一组统计数据做两类校正，但输入是否访问各阈值窗口会影响可获得的数据和收敛；不能据单一正弦测试就断言所有输入都能收敛。

## 四、实测与功耗边界

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 7–8、pp. 3–4：12.11 MHz 输入下示例位权学习约 1000 万样本收敛；该图对应第一后端通道的输出，不能直接泛化为全部输入或所有通道的最坏收敛时间。4 GS/s、1999.11 MHz 输入时，图中 SNDR/SFDR 为 58.3/77.9 dB；低频 12.11 MHz 为 59.6/78.2 dB。FFT 为 65536 点，输出按 255 抽取，横轴为抽取后的频率。

28 nm 原型 79.8 mW 包括片上输入缓冲，面积 0.108 mm²；**位权、offset、交织 gain 等后台校准算法在片外实现**（p. 2），所以芯片功耗不是完整片上校准系统功耗。论文用“timing-skew-free”描述这一公共采样方案，应理解为设计避免了相关通道间采样 skew 并无需对应校准，而不是证明随机时钟 jitter、flash/T-H 时差或所有后级动态误差为零。

## 五、与其他论文的关系和复现

与 [[CICC 2026 Liu 张明磊 12GSps 层级共享欠采样ADC]] 一样采用公共首级采样和后级分时处理，但本文主要将四路 MDAC 放大窗口延长并联合位权／offset 后台校准，后者面向 33–40 GHz 欠采样前端与两级时间域量化；速率、输入频率、结构、数字功耗口径不同，不能只按 FoM 比较。

先用 MATLAB 构建一个共享采样、四套增益略不同的 MDAC 和八路后端的事件驱动模型；分别注入共享衰减、位权及 offset，验证 PN 窗口覆盖、均值／差值和重建码。扫描静态输入、低幅值和缺失某些阈值的信号，记录未访问窗口导致的失观测。再在独立 Virtuoso testbench 测量实际共享前后电压、700 ps 内放大建立、采样噪声和参考节点。以上是建议方案，未运行。

关联：TI-ADC 总调研表与入门总结、[[TI-ADC 技术地图]]。


关联结构：[[共享T-H四路MDAC与联合校准]]。
