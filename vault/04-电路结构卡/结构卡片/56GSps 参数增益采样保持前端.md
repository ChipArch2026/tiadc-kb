---
type: ic_structure
structure_id: "ST004"
category: "采样与自举开关"
year: 2019
venue: "JSSC"
process: "28 nm"
source_paper: "[[JSSC 2019 Sun 56GSps 宽带前端与频响校准]]"
status: 已核对核心图文
compares_with: ["ST003", "ST005"]
derived_from: []
relation_status: 明确区分组成与对照
aliases: ["parametric", "track hold", "采样保持", "寄生电容", "TH"]
tags: [电路结构, ti-adc]
module_types: ["采样与自举开关", "输入缓冲与宽带接口", "TI-ADC整机与交织组织"]
paper_id: TI012
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
calib_mode: "calibration_free_or_uncalibrated"
venue_group: "JSSC"
research_group: "清华_孙楠_揭路"
mismatch_focus: ["bandwidth_mismatch"]
topology_note: "层级采样"
---
# 56GSps 参数增益采样保持前端

> [!info] 原文定位
> [[JSSC 2019 Sun 56GSps 宽带前端与频响校准]]，Fig. 2 与 Table III，印刷 p.823（PDF p.88）；Fig. 3，印刷 p.824（PDF p.89）。下述寄生电容/增益机制来自原图、表和正文；器件尺寸、版图寄生文件及独立T/H测试数据未提供。

## 电路结构与器件分工

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 2 显示 input buffer、parametric T/H amplifier 和 switched buffer。按正文 p.823：$M_1$ 是采样开关；常关的 $M_2$ 用于 signal-feedthrough compensation；$M_3$ 用于 clock-feedthrough compensation；$M_4$ 是驱动后级 sub-ADC 的 source follower；$M_5$ 的 falling-edge clock feedthrough 被设计来抵消不需要的电压升高。Hold 时 switched buffer 打开，$M_4$ 源极从地电位切换到驱动电压，这一电位变化是 T/H 输出增益机制的一部分，同时会压缩该 buffer 的线性输出范围。连接按原 Fig.2 与正文解释，不补造版图或器件尺寸。

## Table III：track/hold 寄生电容重分布

| 电容项 | Track 电容 / 工作区 | Hold 电容 / 工作区 |
|---|---:|---:|
| $C_{d,M1}$ | 11.1 fF / Linear | 8.5 fF / Cutoff |
| $C_{d,M2}$ | 8.5 fF / Cutoff | 8.5 fF / Cutoff |
| $2C_{d,M3}$ | 10.5 fF / Weak inversion | 9.3 fF / Cutoff |
| $C_{g,M4}$ | 34.6 fF / Cutoff | 23.8 fF / Saturation |
| $2C_{d,M5}$ | 14.0 fF / Linear | 9.2 fF / Cutoff |
| $C_{metal-routing}$ | 22.1 fF | 22.1 fF |
| **合计 $C_S$** | **100.8 fF** | **81.4 fF** |

Table III（PDF p.88）将 M3 标成 PMOS、M5 标成 NMOS；正文解释其工作区变化使相关电容在 hold 时降低。表内是作者给出的设计电容/工作区分析，不是独立硅测量。Routing 电容在两相保持相同，变化主要来自器件工作区及端电容改变。

在总电荷近似守恒的简化模型下，电容由 track 的 $C_T=100.8$ fF 变为 hold 的 $C_H=81.4$ fF，则

$$
\frac{V_H}{V_T}\approx\frac{C_T}{C_H}=\frac{100.8}{81.4}\approx1.24,
\qquad 20\log_{10}(1.24)\approx1.86\text{ dB}.
$$

这是依据 Table III 做的电荷守恒推导；论文报告约 24% 输出电压增长、1.9 dB gain。它表示采样保持前端的电压增益，不等同 ADC 的 SNDR、SFDR 或 ENOB 改善。开关馈通、注入、漏电、实际寄生及 buffer 输出摆幅都会让理想比例偏离。

## Fig. 3：时域仿真和边界

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 3，印刷 p.824（PDF p.89）：图中红色虚线为 T/H 输入，蓝色阶梯线为输出。作者报告 75°C、137 MHz、500 mVppd 输入下，提取瞬态仿真的输出摆幅约 620 mVppd。这个结果是 extracted simulation，不是芯片上独立测得的采样增益。Fig. 4 的频率扫描与 Fig. 5 的开关电阻温度曲线也属于仿真；不能把图中趋势升级为测量或任意输入摆幅下的保证。

## 系统指标与设计权衡

该结构用于 TI012 的层级采样前端。整芯片为 64 路、56 GS/s、8 bit、28 nm CMOS；27.1 GHz 输入下报告 SNDR/SFDR 33/42 dB，702 mW 是整芯片功耗，不能归到 parametric T/H 单块。其后还有 switched buffer 与前台 FIR/位权拟合，数字拟合在片外执行。

作者提出以时变寄生电容实现被动 parametric gain，避免用有源放大器直接获得该增益；代价是对工作区、电容变化、clock feedthrough、M1 charge injection 和 $M_4$ 输出线性范围敏感。复现时必须同时记录 T/H 增益与线性度，不能只确认输出变大。

## 复现检查点

1. 在目标 PDK 下按 Fig. 2 建立 M1–M5 与 switched-buffer testbench，分别保存 track/hold 工作区和节点电容；以 Table III 的 100.8/81.4 fF 作为论文设计分析的核对锚点，不把它们当作工艺无关常数。
2. 做 transient 仿真，先复现 75°C、137 MHz、500 mVppd 下约 620 mVppd 的提取仿真参考；同时检查 M2/M3/M5 的 feedthrough compensation、M1 charge injection 与采样电荷是否仍稳定。
3. 扫输入频率、输入共模、温度、clock edge 和负载，分别记录电压增益、SFDR/THD、settling 与 switched-buffer 线性范围；Fig. 3–5 是仿真参考，不是硅测量验收条件。
4. 当前缺少原 PDK、器件尺寸、版图寄生网表和作者 raw data，不能声称已复现或完成 transistor-level matching。

## 结构关系

与 [[12GSps 层级共享欠采样前端]]、[[38GSps 低占空比加速自举采样开关]]、[[72GSps 层级交织采样前端]] 可按输入负载、时变采样节点、feedthrough 与 buffer 分时策略作技术对照；这些链接不表示作者引用或技术演化。

## 结构导航与原论文（自动索引）

- **原论文**：[[JSSC 2019 Sun 56GSps 宽带前端与频响校准]]；**总表**：[[JSSC 2019 Sun 56GSps 宽带前端与频响校准#TI012|TI012]]
- **功能分类**：[[按电路功能查原始论文#采样与自举开关|采样与自举开关]] · [[按电路功能查原始论文#输入缓冲与宽带接口|输入缓冲与宽带接口]]
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：[[12GSps 层级共享欠采样前端]]、[[38GSps 低占空比加速自举采样开关]]、[[72GSps 双路径自举采样开关]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
