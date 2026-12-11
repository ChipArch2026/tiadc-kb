---
sndr_db: 26.4
review_stage: "selected_original_PDF_circuit_and_measurement_pages_verified"
resolution_bits: "7-bit raw pseudo-differential SAR; ~4.6 ENOB at low input, ~4.1 ENOB at 25GHz"
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2014
author: "Yida Duan; Elad Alon"

pdf_page: "JSSC2014 PDF p.2 Fig2 p.3 Fig3/4, p.7 Fig10-12, p.9 Fig14/15, p.10 Fig16/17"
architecture: "32-way hierarchical TI-SAR"
fs_gss: 12.8
channels: 32
power_mw: 162
process: "65 nm CMOS"
power_scope: "162mW ADC excludes digital I/O and initial clock buffers for lab interfacing; 1.2V/1.1V dual-supply, sampler43.5+SAR36.4+clock81.2mW approx"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 055 2014 核心图文文献卡", "TI-SAR 055 2014 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "foreground"
research_group: "伯克利_斯坦福_UCLA"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "输入缓冲与宽带接口", "交织时钟与时偏调节"]
mismatch_focus: ["timing_skew", "bandwidth_mismatch"]
paper_id: TI055
---
# A 12.8 GS/s Time-Interleaved ADC With 25 GHz Effective Resolution Bandwidth and 4.6 ENOB

## 原始图文范围
> [!info] JSSC 2014 独立 PDF p.2/3/7/9/10，实际查看 Fig.2–4 层级采样和cascode sampler、Fig.11 时钟、Fig.15–17 硅片测试/功耗。建模 Eq.1 等源文本核对，但不是已经验证设计模型。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- **32-way hierarchical TI-SAR**，三 rank sampling 令第一 rank 12.8GHz 采样后、第二/三 rank 采样在 hold plateau，从而免于对全部32个慢速 SAR 施加极端低jitter要求。Fig.2/3 的 samplers 与 clock phase 需在复现时严格分离。
- Fig.4 p.3 的 **cascode sampler** 将采样控制并入缓冲放大器，避免 conventional source follower→series switch 两串联 Ron 限制开关网络的 settling；此结论来自小信号模型和电路设计，并非“所有工艺都比bootstrapped switch更优”。
- 每个下游子ADC pseudo-differential SAR、single-ended DAC switching；跨通道 offset/gain mismatch 前台**片外数字校准**，相位采样 skew 主要靠层级采样时序约束；不宜称具有完全自动背景 skew-calibration。

## 实测频带与范围
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- 65nm GP CMOS，**12.8GS/s**，模拟有效分辨率带宽 **3dB ERBW >25GHz**（不是 Nyquist 6.4GHz），低输入频率 SNDR≈**29.4–29.5dB**，`fin=25GHz` **SNDR26.4dB**（约4.1 ENOB）；论文名中 4.6ENOB 为另一频点/有效带宽描述，不能强制归于25GHz实测。
- p.9：外部 RF signal generation，12.8GHz clock external 20fs rms jitter，片上 clock buffer jitter约100fs 是**post-layout simulation**；FFT4096 points并在约39kHz sub-sampled readout；前台 offset/gain 校准使用 `fin≈3.1GHz` pilot，不能在25GHz上当作已经校准每个新频点。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- **162mW 双供电1.2V/1.1V**（**不含 digital I/O 和测试用初始 clock buffers**）；sampling network43.5mW、sub-ADCs36.4mW、clock gen/distribution81.2mW（分项四舍五入不必严密相加），core area **0.23mm²**。p.10 Fig.16 input frequency SNDR vs; p.10 Fig.17 power breakdown。
- Fig.18 对未来25.6/51.2GS/s的扩展是作者**推导/结构预测**，不是此颗12.8GS/s芯片实际测到51.2GS/s。

## 原始来源
[[TI-SAR结构 055 2014 已核对核心图文]] · [[TI055 JSSC 2014 Duan 12.8GSps 32路 TI-SAR#TI055|TI055]]
