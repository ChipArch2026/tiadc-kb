---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "集成电路与嵌入式系统（网络首发）"
year: 2026
author: "赵津；薛仲利；刘汉立；郑飞君"

pdf_page: 2
architecture: "8-channel time-interleaved SAR ADC"
fs_gss: 1.0
resolution_bits: 10
channels: 8
process: "55 nm CMOS"
power_scope: "ADC 报告整体功耗；失配估计在片外，温箱与主机功耗不计入；逐模块功耗未披露。"
tags: [paper, ti-sar, core-reviewed]
sndr_db: 41.80
power_mw: 22.36
venue_group: "Other_Preprint"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "比较器与异步SAR", "数字校准与失配修正"]
mismatch_focus: ["offset_mismatch"]
paper_id: TI016
---
# 1-GS/s 八通道 TI-SAR ADC 的设计与宽温特性表征

> [!info] 阅读范围
> 已由 Luna 渲染并视觉检查关键原图与测量图；以下记录是核心图文阅读，不代表每个器件、所有公式均已核验。

- **作者**：赵津；薛仲利；刘汉立；郑飞君
- **年份／来源**：2026 / 集成电路与嵌入式系统（网络首发）
- **结构／通道**：8-channel time-interleaved SAR ADC / 8
- **采样率／位数／工艺**：1 GS/s / 10 bit / 55 nm CMOS
- **SNDR／SFDR／功耗**：41.80 dB（25°C 低频平均） / — / 22.36 mW
- **输入条件／范围**：25°C；49.9878 MHz，平均 SNDR 41.80 dB；温度全范围 ENOB 6.37–6.79 bit
- **功耗口径与备注**：ADC 报告整体功耗；失配估计在片外，温箱与主机功耗不计入；逐模块功耗未披露。
- **原文**：PDF 第 2 页。

## 摘要定位证据

PDF p.2摘要明确：10-bit、1-GS/s、8-channel TI-SAR，55-nm CMOS；测试输入49.9878MHz和450.0122MHz；摘要报告温度变化下SNR下降值及整体功耗22.36mW，未给绝对SNDR/SFDR。题名与摘要一致。

## 结构入库与后续

[[TI-SAR结构 016 2026 核心图文]] · [[TI016 Other_Preprint 2026 赵津 1GSps 10b 8路 TI-Pipeline-SAR#TI016|总表 TI016]]。已核查核心图文；其余图表和完整校准条件仍需继续复核。


## 原始 PDF 关键页面

**PDF 第 3 页（整页，含 Fig. 1、4–6 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**PDF 第 5 页（整页，含 Fig. 1、4–6 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*


## Luna 图文阅读记录

# TI016｜1-GS/s 八通道 TI-SAR ADC 宽温特性

## 来源与实际视觉核验

- 题名：*Design and Wide-Temperature Characterization of a 1-GS/s, 8-Channel TI-SAR ADC*；中文题名《1-GS/s 八通道 TI-SAR ADC 的设计与宽温特性表征》。
- 作者：赵津、薛仲利、刘汉立、郑飞君。DOI：10.20193/j.ices2097-4191.2026.0081。
- PDF pp. 1–9。论文在线首发日期为 2026-09-22；PDF p. 2 是中英文题名、摘要与正文起始页。
- PDF pp. 1–9 已渲染到 `%TEMP%\ti016_ti048_visual\TI016p1.png` 至 `TI016p9.png` 并实际用图像查看工具检查。实际核看：Fig. 1 p. 3（架构）、Fig. 2 p. 4（1-bit ΔV DAC）、Fig. 3 p. 4（芯片与测试台）、Fig. 4–6 p. 5（温度测试/ENOB/SNR）、Fig. 7 p. 6（输出频谱）、Fig. 8 p. 7（误差功率分解）、Fig. 9 p. 8（95°C 校准迭代）。这些为页面图像核查，不是仅凭抽取文本推断图形内容。

## 架构和时序校准机制

**Fig. 1，PDF p. 3**：图画出 8 路异步 SAR 子 ADC、各路输入开关/参考支路、片上 SRAM 与 SPI 输出，以及上层参考缓冲和时钟生成。正文说明总采样率 1 GS/s，各通道工作于 125 MS/s；各相位由片外 1 GHz 时钟经片上缓冲/分频/占空比调整形成。每路由差分采样器、基于 VCM 的 CDAC、动态比较器和异步 SAR 逻辑组成。

各通道输出经 SRAM/SPI 送到外部软件，失配估计在片外进行；依据估计值写回每通道的可调采样延迟。正文指出这样无需片上估计器，仍可调节采样相位。局部参考缓冲用于降低 CDAC 间参考扰动耦合。作者报告时钟/采样延迟网络、时序估计与码字校正共同工作；不能把“片外估计”误表述成片上全数字校准。

**Fig. 2，PDF p. 4**：1-bit ΔV DAC 简化电路使用 RC 脉冲发生器。正文说明比较器 offset 通过 1-bit ΣΔ 控制器与 1-bit ΔV DAC 校正；RC 时间常数决定脉冲宽度及 DAC 更新步长。两组 RC 常数关系用于让步长比例对工艺/温度变化不敏感，这是论文所述设计机制；图没有给出所有角落实测校正误差。

**Fig. 3，PDF p. 4**：实测芯片显微图和评估板照片。**Fig. 4，PDF p. 5**：温度测试台框图及实物。正文给出的测试方式为温箱 13 个温度点 −25 至 95 °C、每 10 °C 一档；低频/近 Nyquist 输入源分别产生 49.9878 MHz、450.0122 MHz，1 GHz 时钟；每组数据 16,384 个样本并作 FFT。频谱和误差分析按 IEEE 1241-2023 的定义计算 SNR、SNDR、THD、谐波与 ENOB。

## 宽温实测与误差分解

- **Fig. 5，PDF p. 5**：低频输入的平均 ENOB 在 6.58–6.79 bit，450.0122 MHz 输入在 6.37–6.58 bit；两条曲线在 95 °C 均降至最低。图中误差棒代表校准后多次采集结果的 ±1 标准差。
- **Fig. 6，PDF p. 5**：平均 SNR 随温度曲线。−25 至 95 °C，49.9878 MHz 输入平均 SNR 由约 43.80 降至 42.45 dB（降 1.35 dB）；450.0122 MHz 由约 42.46 降至 40.75 dB（降 1.71 dB）。25 °C 平均 SNDR 约 41.80/40.56 dB、SNR 约 42.67/41.20 dB（分别对应低频/近 Nyquist）。这些是论文给出的测试统计量；SNR 不应替换 SNDR。
- **Fig. 7，PDF p. 6**：−25、25、95 °C 三组温度下的 49.99 MHz 和 450.01 MHz 输出频谱。作者观察约 350 MHz 处折叠后 HD3 是显著低阶杂散；近 Nyquist 的折叠频谱复杂，单靠常规 FFT 难以区分谐波与交织镜像。
- **Fig. 8 与 Table 2，PDF pp. 6–7**：作者从测得的 SNR 与 SNDR 反算归一化误差功率，再分为残余背景误差 $p_{BG}$、可识别交织失配 $p_{TI}$、不可解析离散误差 $p_{UD}$ 与谐波失真 $p_H$。这是基于测量的功率分解/归类，不是对每个物理噪声源独立探测。论文报告高温下性能退化主要随 residual background error 增加；温度升高时 $p_{TI}$ 变化较小，不能据此断言所有时偏/增益失配都为零。
- **Fig. 9，PDF p. 8**：95 °C、450.0122 MHz 工况的 128 次校准迭代记录。ENOB 从初始约 3.69 bit 提升并稳定；末尾 16 次迭代的 ENOB 中位数 6.28 bit、标准差 0.066 bit、最大 6.41 bit。作者说明片外估计、校准码回写与片上可调采样延迟在该最严苛工况仍运行。它是特定输入、温度、数据量下的收敛曲线，不等于所有输入和样片的固定收敛时间。

## 工艺、面积、功耗和边界

55 nm CMOS，10 bit、8 通道、1 GS/s；PDF p. 4 的正文报告核心面积约 670 μm × 300 μm，1.2 V 供电下功耗 22.36 mW。摘要将其称为 overall power，未进一步给出模块分项。测量系统及软件失配估计包含片外仪器/计算；22.36 mW 是论文报告的 ADC 整体芯片功耗，不能默认包含片外估计主机或测试平台功耗。摘要没有报告绝对 SFDR，也没有一个可直接与典型 SNDR 表格互换的绝对指标。

## 待核实

论文报告两种输入频率和宽温统计，但没有在本稿已检查的图表中给出完整校准后每一路的 residual skew 分布、输入幅度扫描、所有芯片样本统计和 22.36 mW 的逐模块拆分。后续若引用定量结果，应保留输入频率、温度范围和 SNR/ENOB 指标口径。
