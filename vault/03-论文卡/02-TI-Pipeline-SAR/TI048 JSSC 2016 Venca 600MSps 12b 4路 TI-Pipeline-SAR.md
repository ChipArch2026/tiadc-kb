---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2016
author: "Alessandro Venca; Nicola Ghittori; Alessandro Bosi; Claudio Nani"

pdf_page: 1
architecture: "TI subranging hybrid: coarse SAR + incremental ΔΣ fine"
fs_gss: 0.6
resolution_bits: 12
channels: 4
process: "28 nm CMOS"
power_scope: "17.5 mW ADC + 9 mW 输入缓冲，合计 26.5 mW；高频 58 dB 去嵌 PLL jitter。"
tags: [paper, ti-sar, core-reviewed]
sndr_db: 60.7
power_mw: 26.5
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "流水线、残差与噪声整形", "输入缓冲与宽带接口", "CDAC与参考网络"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI048
---
# A 0.076 mm² 12 b 26.5 mW 600 MS/s 4-Way Interleaved Subranging SAR-ΔΣ ADC With On-Chip Buffer in 28 nm CMOS

> [!info] 阅读范围
> 已由 Luna 渲染并视觉检查关键原图与测量图；以下记录是核心图文阅读，不代表每个器件、所有公式均已核验。

- **作者**：Alessandro Venca; Nicola Ghittori; Alessandro Bosi; Claudio Nani
- **年份／来源**：2016 / JSSC
- **结构／通道**：TI subranging hybrid: coarse SAR + incremental ΔΣ fine / 4
- **采样率／位数／工艺**：600MS/s / 12 bit / 28 nm CMOS
- **SNDR／SFDR／功耗**：60.7 dB（2 MHz） / — / 26.5 mW
- **输入条件／范围**：2 MHz：60.7 dB；265 MHz 原始约 46 dB，去嵌 PLL jitter 后高频约 58 dB
- **功耗口径与备注**：17.5 mW ADC + 9 mW 输入缓冲，合计 26.5 mW；高频 58 dB 去嵌 PLL jitter。
- **原文**：PDF 第 1 页。

## 摘要定位证据

4-way TI; coarse SAR followed by incremental ΔΣ fine converter. SNDR 60.7 dB low-frequency / 58 dB high-frequency; 26 mW.

## 结构入库与后续

[[TI-SAR结构 048 2016 核心图文]] · [[TI048 JSSC 2016 Venca 600MSps 12b 4路 TI-Pipeline-SAR#TI048|总表 TI048]]。已核查核心图文；其余图表和完整校准条件仍需继续复核。


## 原始 PDF 关键页面

**PDF 第 4 页（整页，含 Fig. 4–5、16–19 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**PDF 第 9 页（整页，含 Fig. 4–5、16–19 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*


## Luna 图文阅读记录

# TI048｜600-MS/s 四路交织 subranging SAR-ΔΣ ADC

## 来源与实际视觉核验

- 题名：*A 0.076 mm² 12 b 26.5 mW 600 MS/s 4-Way Interleaved Subranging SAR-ΔΣ ADC With On-Chip Buffer in 28 nm CMOS*。
- 作者：Alessandro Venca、Nicola Ghittori、Alessandro Bosi、Claudio Nani。JSSC 51(12)，印刷 pp. 2951–2962，DOI 10.1109/JSSC.2016.2591553。
- PDF pp. 1–12。

## 架构与转换机制

该设计将粗量化与细量化分工：每个 lane 先由 9-bit 等效分辨率的非二进制 coarse SAR ADC 转换，再由一阶增量 ΔΣ 子 ADC 对残差解析剩余约 3 bit，并加入 1-bit overrange 冗余。四路交织构成 600 MS/s 总速率，单 lane 为 150 MS/s。

- **Fig. 1，PDF p. 2（印刷 p. 2952）**：增量 ΔΣ ADC 框图和时序，输入经 T/H 后在固定长度的 $N$ 个时钟周期内积分，之后 latch/decimation filter 输出。正文解释其热噪声由环路积分器与 DAC/环路噪声传递函数高通整形，再由 FIR 滤波抑制带外量化噪声。
- **Fig. 2，PDF p. 2**：左为 SAR；右为一阶 ΔΣ 的简化框图及电路级实现。比较对象关注动态比较器/动态积分器与 CT 积分器的热噪声。论文分析用于电路选择，不应当误说成芯片实测分解。
- **Fig. 3，PDF p. 3（印刷 p. 2953）**：SAR 与增量 ΔΣ 的积分时间对照。粗 SAR 有约 10 个时钟周期逐次比较；细 ΔΣ 相位约 8 个周期。作者用该时间比解释细转换可降低积分器热噪声。
- **Fig. 4–5，PDF p. 4（印刷 p. 2954）**：Fig. 4 是 SAR-ΔΣ lane 框图和时序；可见 T/H、SAR coarse path、integrator/latch、ΔΣ DAC 与 output recombination。图标出 10$T_{clk}$ 的 SAR 段与 8$T_{clk}$ 的 ΔΣ 段；整 lane 周期约 6.67 ns。Fig. 5 展示复用 comparator/latch 与重配置实现的最小额外硬件路径。

## DAC/参考和校准

- **Fig. 6–9，PDF pp. 4–6（印刷 pp. 2954–2956）**：分析电荷再分配 DAC 参考纹波及其对高分辨率的约束。Fig. 9 可见 CS-DAC 和 T/H 共用采样电容进行电荷分享；参考在 track 阶段采到 CDAC，SAR 转换期间与 CDAC 断开，降低参考纹波进入比较器的方式。作者指出 CS-DAC 面积效率低于普通 CR-DAC，但可降低参考 buffer 的要求。
- **Fig. 10，PDF p. 7（印刷 p. 2957）**：混合 DAC 可见 4 个 MSB 使用 charge-sharing DAC (CS-DAC)，其余 6 个 LSB 用 charge-redistribution DAC (CR-DAC)，另有 ΔΣ DAC。正文称方案为 4-bit CS DAC + 6-bit CR DAC，并用参考分离减少参考电容需求。
- **Fig. 11，PDF p. 7**：4-way SAR-ΔΣ ADC 框图和 calibration 标注。包括 foreground SAR+ΔΣ DAC calibration、foreground lane gain calibration，以及 background latch offset calibration / lane offset calibration。正文描述两阶段校准：启动时前台校正 lane offset/gain 及 SAR-DAC mismatch；锁存器 offset 和 lane offset 由片上后台方式跟踪，避免 ΔΣ 子 ADC 饱和。数字校准功耗报告小于 0.2 mW。
- **Fig. 12–13，PDF p. 8（印刷 p. 2958）**：分别为带 reset 的积分器电路和输入 buffer OTA。Fig. 14 芯片显微图把 ADC core、数字、参考 buffer 与输入 buffer 区域分开；面积总计 0.076 mm²，核心 ADC 0.04 mm²。

## 测量图表与条件

- **Fig. 15，PDF p. 8（印刷 p. 2958）**：2 MHz 输入，校准前 ΔΣ off 的输出频谱读数 SNR 44 dB、SNDR 42 dB；打开 ΔΣ 子 ADC 并完成前台校准后，SNR 61.13 dB、SNDR 60.7 dB。校准后图还标出 HD3 与 residual gain errors。SNR/SNDR 分属不同量，不能互换。
- **Fig. 16，PDF p. 9（印刷 p. 2959）**：低频 SNR 61.13 dB 的噪声/失真贡献饼图：input buffer 42%、reference and DAC 19%、kT/C 15%、integrator 9%、latch 4%、quantization 6%、12-bit truncation 5%。这是一项论文误差/噪声预算图；文中未说明每个扇区均由独立测量逐项隔离，因此不把它报告成各模块独立实测功率或噪声。
- **Fig. 17，PDF p. 9**：265 MHz 输入频谱，图标 −0.5 dBFS、SNDR/SNR 约 46 dB，并注明 PLL jitter dominated；它是包含实际 PLL 抖动的原始频谱示例，不代表去嵌后的最终高频性能。
- **Fig. 18–19，PDF p. 9**：Fig. 18 为 600 MS/s 下随输入幅度变化的 SNR，含 2 MHz 与 265 MHz 测量/小信号外推；Fig. 19 为输入频率扫描，并比较 PLL jitter included/excluded。正文称片上 PLL 抖动约 3 ps rms，去嵌其影响后，高输入频率下最终 SNDR 约 58 dB。这是作者依据 jitter 测量和频率响应外推/去嵌的性能，必须与 Fig. 17 的 265 MHz 原始 jitter-limited 约 46 dB 区分。
- **Fig. 20–21，PDF pp. 9–10（印刷 pp. 2959–2960）**：FoM 比较和总体参数表。表中列出 28 nm CMOS、12 bit、600 MS/s、1.2–1.5 V、最大 1.5 Vpp differential、低频/高频 SNDR 60.7/58 dB、功耗 26.5 mW、面积 0.076 mm²；高频工作指标并非摘要中明确的单一输入频率点。

## 功耗边界和实测总结

测量部分称 ADC 本体消耗 17.5 mW，来自双电源 1.2/1.5 V（1.5 V 供参考发生器与积分器）；on-chip input buffer 驱动 1.5 Vpp 差分输入，消耗 9 mW。总功耗 26.5 mW，含输入 buffer、reference generator 和 bias；不需外部模拟 buffer/参考元件。数字校准功耗另称小于 0.2 mW。因为输入 buffer 不可旁路，所报告测量中的噪声/失真包含其贡献。

低频校准后 2 MHz 输入 SNDR 60.7 dB；高频 265 MHz 频谱受 3 ps-rms PLL jitter 限制，论文在去嵌 PLL jitter 后报告高频 SNDR 58 dB。工艺 28 nm，4-way interleaving、600 MS/s；表中面积 0.076 mm²（ADC core 0.04 mm²）。题名写 26.5 mW，摘要四舍五入为 26 mW，两者相符于精度差异。

## 未确认与比较注意

此草稿依据图文阅读，尚未复现噪声外推或校准硬件；Fig. 16 噪声分项性质应以作者完整方法为限。对比其他 ADC 时要固定高频指标是否去嵌 PLL 抖动、是否计入 9 mW 输入 buffer、以及 1.2/1.5 V 供电条件。未经去嵌的 Fig. 17 读数不能直接和 Fig. 21 的 58 dB 高频 SNDR 对比。
