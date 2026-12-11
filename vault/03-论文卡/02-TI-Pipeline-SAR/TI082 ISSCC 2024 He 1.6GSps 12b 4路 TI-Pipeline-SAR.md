---
type: paper
paper_id: "TI082"
status: 核心图文已读
review_stage: selected_original_PDF_pages_visually_checked_not_transistor_reproduced
venue: "ISSCC 2024 9.3"
year: 2024
author: "Xiyu He; Mingyang Gu; Hanjun Jiang; Yi Zhong; Nan Sun; Lu Jie"

pdf_page: "9–11 (printed 172–173 core pages); Fig.9.3.1–9.3.6"
architecture: "4× interleaved 6b first-stage SAR + shared continuous ring-amp residue integrator + 4× interleaved 8b second-stage SAR, 2b redundancy and first-order NS"
channels: 4
fs_gss: 1.6
resolution_bits: 12
process: "28 nm CMOS"
sndr_db: 71.2
power_mw: 12.5
power_scope: "measured complete ADC 12.5mW@1V, analog5.0+digital4.2+clock3.3mW; input buffer integrated; 200MHz BW, OSR4, measured fin20MHz"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "清华_孙楠_揭路"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["none_or_single_channel"]
---
# A 71dB SNDR 200MHz BW Interleaved Pipe-SAR ADC with a Shared Residue Integrating Amplifier Achieving 173dB FoMs

> [!info] 2026-11-04 本地PDF独立核验
> **TI082** 是全库漏检补录候选 CAND-002 经原始PDF页面视觉与正文交叉检查后确认的正式论文卡。核验范围：9–11 (printed 172–173 core pages); Fig.9.3.1–9.3.6。仅关键架构/时序/测量图已读，不等于全篇每只晶体管级精读，更不等于Cadence实现。

## 原始图版

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 架构、关键电路与测量条件

- **PDF p.9（印刷 p.172），Fig.9.3.1–2（图版 p.10）。** 4-way 第一阶段6b SAR+共享连续 residue integrating amplifier+4-way 第二阶段8b SAR，2b级间 redundancy 得12b before OSR。放大器连续工作，不再在 interleaving 通道间 reset/reconnect Cf，避免常规共享 residue amp 的 memory/crosstalk。

- **Fig.9.3.2，PDF p.10。** 积分器输出经后级 digital differentiation (1−z⁻¹)，形成一阶 noise shaping；积分器边界由反馈比较器控制，不能当开环恒增益的 residue amplifier。

- **Fig.9.3.2–3。** 6b auxiliary SAR first-stage CDAC 约主CDAC的1/8，先做 MSB，使主CDAC只切一次产生residue；two-step reference settling 将 CDAC 的 reference charge redistribution 提前一个时钟相位，让 reference buffer 多一周期建立。

- **Fig.9.3.3，PDF p.10。** flying-capacitor ping-pong bias 改造 ring amp，使连续积分期间 AC-coupling bias 不必 reset；ringamp under PVT <0.5% settling error 是**作者仿真**，非硅后独立测试。

- **校准边界，PDF p.9。** Integrator gain/loss 用 dithering 后台修正；CDAC mismatch 与 comparator offset 为前台；作者称 OSR4 使 interleaving impairment out-of-band、不必另做skew calibration。这三个校准对象不得合写为背景时偏 LMS。

- **Fig.9.3.4/5，PDF p.10 实测。** fs1.6GS/s、信号带宽200MHz、OSR4、fin20MHz的单音 **SNDR71.2dB/SFDR87.7dB**；两音约100MHz IMD3 −82dBc；DR72.6dB。28nm、面积0.04mm²、1V总功耗12.5mW = analog5.0+digital4.2+clock3.3mW，FoMS173.2dB。

## 证据类型/限制

- **分类：**interleaved pipeline-SAR with shared analog residue integrator。
- **功耗口径：**measured complete ADC 12.5mW@1V, analog5.0+digital4.2+clock3.3mW; input buffer integrated; 200MHz BW, OSR4, measured fin20MHz。
- **仍待验证：**图级结构和ISSCC文章正文已直接核实；full circuit bias sizes和寄生闭环未重做；Fig.9.3.7芯片照片可能在后续图版，当前性能/功耗以文章及Fig.9.3.6为准。
- 未修改；新补录的正式论文编号 **TI082**，临时排查编号 CAND-002 仅保留作追溯。

[[TI-SAR结构 082 2024 已核对核心图文]] · [[TI082 ISSCC 2024 He 1.6GSps 12b 4路 TI-Pipeline-SAR#TI082|TI082]] · TI-ADC 全库漏检候选与补录计划
