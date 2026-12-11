---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-09
venue: JSSC
year: 2025
author: Josef Heel
doi: 10.1109/JSSC.2025.3598874
architecture: single-first-rank-TH-4way
channels: 4
fs_gss: 12.8
power_mw: 87
power_scope: 前端功耗；不含测试用模拟抽取器和输出缓冲，不含ADC量化器
tags: [paper, ti-adc, front-end, sub-sampling, sampling-switch]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "采样与自举开关"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关"]
mismatch_focus: ["timing_skew"]
paper_id: TI005
---
# JSSC 2025 Heel 12点8GSps 欠采样前端

> [!warning] 这是采样前端，不是完整 ADC
> Josef Heel 等，*A 12.8-GS/s Time-Interleaved Sub-Sampling ADC Front End With 38-GHz Input Bandwidth and >39-dB SNDR for 1–32 GHz in 22-nm FDSOI*，JSSC 60(12)，pp. 4321–4335，DOI 10.1109/JSSC.2025.3598874。已阅读关键系统、电路、测量及局限段落并查看 Fig. 4、9、16、19 原页；其余图与公式仍需逐项核对。原型含两级 T/H 和测试用模拟抽取器，**不含完整后端 ADC 量化器**；不能把其动态指标和功耗直接视为完整 ADC 成绩。

## 1. 问题与采样结构

目的：在 12.8 GS/s 下采样远高于 6.4 GHz 的射频输入，并将 27–31 GHz 一类已限定频带的信号折叠到低频处理。欠采样需要事先控制信号带宽和混叠，不能将 38 GHz 的前端带宽理解为无条件支持 0–38 GHz 同时无混叠转换。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 4、p. 4324：作者比较直接交织、只有公共首级开关，以及具有完整公共首级采样保持 STH1 的方案。单个高速 STH1 先采样，高频输入随后不再由四个二级通道分别直接追踪；第二级在保持后的信号上采样，电压斜率通常更小，因此其时间误差造成的瞬时电压误差可以减小。

**但不是所有失配消失**：Fig. 4(d–f) 明确分析二级建立不充分时，二级时间偏差与时间常数不一致仍产生 spur。文中以 100 次 Monte Carlo 及简化模型比较，图中既有模型、仿真也有单颗芯片测量曲线，不能将其混为一项实测改善。作者用固定 gain 修正获得可比较的 spur 数据（图注及脚注、p. 4324）。

## 2. 为什么使用有源自举

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 9、p. 4327：主、辅助推挽 source follower 分别驱动采样信号路径及开关栅极路径，使 track 阶段两路径电压变化尽量一致，从而让采样开关的 $V_{GS}$ 尽量稳定。图中的主、辅助偏置支路和其工作供电不同；不可只看一个栅极高电压就认定全频段过驱动恒定。

Fig. 10–11 的版图后仿真分析不同工艺及随机失配下的幅相匹配；文中示例的 $|V_G-V_{TH1}|<25$ mVpp 和相位差 <14° 是模型／仿真条件下的结果，而不是所有芯片的逐点实测。高速欠采样的跟踪带宽需求取决于**输入频率**，不能只用较低采样率的建立时间证明前端足够快（p. 4327）。

## 3. 测量链决定了结果能说明什么

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 16–17、pp. 4330–4331：两级 T/H 输出连接片上模拟抽取器，再由测试输出缓冲驱动示波器，PC 重采样并做 FFT。抽取比 $N_{DEC}=85=21\times4+1$，目的是让四个通道依次出现在低速输出中，保留对通道失配的可观察性；约 150.6 MS/s 的测试输出不是完整 ADC 数字输出。

抽取器和测试输出缓冲的噪声、失真**没有从测量中扣除**；论文估计其噪声贡献小于总噪声功率的 10%，而 87 mW 功耗**不包括**这两个测试模块（p. 4331–4332）。这个边界使该前端与 [[CICC 2026 Liu 张明磊 12GSps 层级共享欠采样ADC]] 的 96.5 mW 完整原型不能直接比较。

## 4. 关键结果

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 19、p. 4332：芯片样品的单音测试报告在 12.8 GS/s 下、1–32 GHz 输入范围 SNDR >39 dB；示例 30.2 GHz 测得约 40.9 dB SNDR、49.6 dB SFDR。前端带宽约 38 GHz，作者由测量估算总时钟／孔径抖动约 25 fs；这不是直接测量每一级单独 jitter。Fig. 19(b) 的 4.8–15.2 GS/s 采样率扫描在 30.2 GHz 输入下 SNDR 变化 <1.3 dB，是特定输入和测量设定，不代表任意调制信号或温度。

> [!note] 2026-11-09 原PDF指标与功耗边界复核
> PDF pp. 12–13（印刷pp. 4332–4333）：Fig. 19(e)在30.2 GHz、12.8 GS/s下给出SNDR/SNR/SFDR/THD=40.9/42.3/49.6/−47.2 dB；FFT输出采用N_DEC=85。Table II/正文写总功耗87 mW，Fig. 20(c)图中标86.8 mW，保留原文精度差异；两者均不含测试decimator和输出buffer。Fig. 20(c)功耗占比为main buffers 38%、interstage 29%、auxiliary/bootstrap 15%、clock与digital 18%。Table II列出的offset calibration为off-chip，作者称无需skew/BW mismatch calibration；约25 fs孔径抖动为估计且含clock source。

## 5. 和张明磊教授团队 HSI 的区别

Heel 方案：公共首级 T/H 后由子缓冲驱动四个二级 T/H，主要证明前端可采样高频输入。Liu 等 HSI：公共首级采样后加入被动共享，再通过各支路子缓冲驱动四个已集成的 3-GS/s 时间域 ADC；论文强调缓解子缓冲建立时间与负载。两者输入频率、工艺、供电、测试链和后端是否集成都不同，不能把 87 mW 与 96.5 mW 直接排名。

## 6. 可复现实验

1. 用统一首级 $f_s$、相同输出负载和输入幅度，对比四路独立直接采样与公共 T/H 两种行为模型；分别扫二级建立时间、通道时间常数差和二级时偏，观察残余交织 spur。
2. 在 Virtuoso 中将 Fig. 9 的两条驱动路径单独作幅频／相频和瞬态比较，记录采样开关实际 $V_{GS}$、共模、负载及 PVT；尺寸未公开，需要建立自己的约束模型。
3. 显式加入 85 倍模拟抽取和有限示波器带宽，核对单音别名位置；测试误差、时钟源、量化器及实际 ADC 输出分别建模。以上均为后续建议，尚未仿真。

关联：TI-ADC 总调研表与入门总结、[[CICC 2026 Liu 张明磊 12GSps 层级共享欠采样ADC]]。
