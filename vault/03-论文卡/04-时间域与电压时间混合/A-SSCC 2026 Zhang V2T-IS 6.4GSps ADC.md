---
type: paper
ti_id: TI019
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: A-SSCC
year: 2026
author: "Wei Zhang; Minglei Zhang; Yan Zhu; Rui P. Martins; Chi-Hang Chan"
architecture: "2-way TI V2T-IS time-domain pipeline ADC"
channels: 2
fs_gss: 6.4
resolution_bits: 10
process: "28 nm CMOS"
sndr_db: 48.2
sfdr_db: 65.8
power_mw: 41.34
power_scope: "41.34 mW incl. input buffer; time-skew calibration engine is off-chip"

pdf_pages: "216–218 (printed pp. 189–191)"
tags: [paper, ti-adc, ti-time-domain, asscc, zhang-minglei]
venue_group: "A-SSCC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
circuit_modules: ["流水线、残差与噪声整形", "交织时钟与时偏调节"]
mismatch_focus: ["timing_skew"]
paper_id: TI019
---
# A-SSCC 2026：6.4 GS/s V2T-IS 时间域流水 ADC

> [!warning] 阅读状态与证据边界
> 已阅读 digest pp.216–218 并查看 Fig. 2、4–7 和性能表；结论限定在短文公开的架构框图、测量曲线和正文说明，不推断未画出的晶体管连接。

**论文**：*A 6.4GS/s 10b Pipeline ADC Featuring V2T-Integration-Sampling-Based Ahead Quantization and Frequency-Insensitive Time Skew Calibration*。作者 Wei Zhang、Minglei Zhang、Yan Zhu、Rui P. Martins、Chi-Hang Chan；A-SSCC 2026，PDF pp.216–218（印刷 pp.189–191）。这是张明磊共同作者的工作；仅据作者署名记录，不据此推断具体个人分工。

## 结构：先在时间域获得前级量化信息

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig. 2，PDF p.217。** 图示两路 time-interleaved pipeline，前端使用 V2T integration-sampling（V2T-IS），后接时间域量化链。正文描述 3b+3b+4b 的级间分配、级间 1b 冗余、约 6× 电压增益和 4× 级间时间增益；图中还标出参考 ADC 与片外时偏校准引擎。图示及文字支持的是总体信号链，无法从 digest 还原每个采样开关或比较器的完整晶体管连接。

## 频谱、校准与输入频率

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig. 4，PDF p.217。** 在 Fs=6.4 GS/s、fin=3.199 GHz（接近 Nyquist）的单音测试中，16384 点 FFT、343× 抽取，未校准与校准后 SNDR/SFDR 分别为 43.7/46.1 dB 和 48.2/65.8 dB。双音输入 fin=3.199 GHz 与 2.492 GHz、−7 dBFS 时，图中 timing spur 从 47.0 dB 改善到 72.2 dB，interleaving spur 从 49.1 dB 改善到 74.0 dB。spur 抑制是图上校准前后读数，不等同于对所有输入条件的保证。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig. 6，PDF p.217。** 比较表列出 6.8 GHz 输入时 SNDR 41.3 dB、SFDR 58.6 dB。它与 3.199 GHz Nyquist 附近结果处于不同输入频率，不应放进同一列作无条件排名。

## PVT、线性度和功耗

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig. 5，PDF p.217。** 实测 DNL 为 +0.600/−0.588 LSB、INL 为 +0.873/−0.902 LSB；两颗芯片的频率扫描最高接近 6.8 GHz。温度 −40 至 85°C 的 SNDR 变化标为 2.24 dB，供电 ±5% 时标为 2.16 dB。按图中两项变化分别记录，不推断图上未给出的联合最坏角。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig. 7，PDF p.218。** 总功耗 41.34 mW（1.1 V），含输入缓冲；分项为输入 buffer 10.80、DDRA 12.84、TDC 10.17、V2T-IS 3.37、CM-SS 2.61、CDAC 1.548 mW，合计约 41.34 mW。时偏校准引擎在片外，因此该数字不包含片外算法计算功耗。

## 复现建议与证据限制

先在 MATLAB 建立两路时间交织与 V2T-IS 的行为模型，用 1b 冗余与数字校准分别观察单音 SNDR、timing/interleaving spur、PVT 变化；再将公开框图中 V2T-IS、DDRA 和 CM-SS 分别做模块级仿真。A-SSCC 三页 digest 未提供完整器件尺寸、偏置和版图寄生，不能把该笔记当作可直接 tape-out 的网表说明。

与 [[JSSC 2020 Zhang 10GSps 时间域ADC]] 的 16× 时间插值 TDC 可作时间域量化思路对照；两者是相似研究问题，不据此建立技术继承关系。
