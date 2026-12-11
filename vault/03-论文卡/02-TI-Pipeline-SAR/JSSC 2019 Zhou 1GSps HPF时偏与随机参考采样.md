---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2019
author: Yuan Zhou; Benwei Xu; Yun Chiu
architecture: 4x-TI-pipeline-SAR
channels: 4
fs_gss: 1
resolution_bits: 12
power_mw: 31.5
power_scope: ADC core 含参考 ADC、HPF及九个片上参考缓冲；数字校准计算在PC上
tags: [paper, ti-sar, skew, calibration]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "数字校准与失配修正"
calib_mode: "hybrid_fg_bg"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "交织时钟与时偏调节", "数字校准与失配修正"]
mismatch_focus: ["timing_skew"]
paper_id: TI039
---
# JSSC 2019 Zhou 1GSps HPF时偏与随机参考采样

> [!info] 来源与阅读范围
> Yuan Zhou、Benwei Xu、Yun Chiu，*A 12-b 1-GS/s 31.5-mW Time-Interleaved SAR ADC With Analog HPF-Assisted Skew Calibration and Randomly Sampling Reference ADC*，JSSC 54(8)，pp. 2207–2218。PDF 第 105–116 页。已检查首页、系统及校准 Fig. 1、3 的原页和测量正文；其余晶体管级原图未逐项复核。

## 做了什么

四路 250 MS/s 两级流水 SAR 交织成 1 GS/s、12 bit ADC；用辅助参考 ADC 估计静态误差，并用模拟高通滤波器提取输入斜率符号，结合参考路径和主通道输出估计时偏（Fig. 1、3；pp. 2208–2209）。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 1 区分片上模拟/采样和片外数字处理：每路 DCDL 在芯片上，位权、增益、失调计算与 DCDL 控制更新在桌面 PC 上。**芯片设计支持后台操作，不意味着测量中的数字算法全部片上实现。**

## 时偏如何与增益误差区分

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 3、Eq. 5–8，p. 2209：对小采样误差近似 $e_{skew}\approx(dV_{in}/dt)\Delta t$。在输入频率低于高通极点的近似范围，RC 高通输出近似输入斜率乘以 $RC$；比较器提取斜率符号，再与参考和待校准 ADC 的数字误差联合，累计误差并控制 DCDL。小斜率、噪声、比较器 offset 和所需输入条件仍需考虑，不能保证任意输入都能正确收敛。

参考 ADC 小采样电容约 30 fF，并随机跳变采样频率以分散对主输入的周期性加载与 kickback 杂散（Fig. 4–6，p. 2210）；它不表示干扰能量消失。单路两级分别为 5 bit 与 8 bit SAR，位权重建与冗余按原文 Eq. 1–4 理解，不能简单当成 13 bit 输出（p. 2209）。

## 测量和边界

- 65 nm CMOS；ADC core **31.5 mW** 包括九个片上参考缓冲、参考 ADC 和 HPF 路径；桌面 PC 的数字校准不计入该芯片数值（摘要 p. 2207；Fig. 1、17）。
- 摘要报告峰值 **65.3 dB SNDR**，校准后 0–500 MHz SFDR >70 dB；这不是同一输入点的完整成对 SNDR/SFDR（p. 2207）。
- 主输出经 **15 倍抽取**。背景静态校准用 3 MHz，时偏校准用 300 MHz；扫频时固定已提取的系数且参考 ADC 保持运行（pp. 2214–2215，Fig. 18–22）。实验时主时钟源约 400 fs rms 抖动限制高频 SNDR。
- 参考 ADC 的版图错误限制其线性度，因此后台模式对低频 SFDR 存在限制；作者另外报告前台 radix 校准，二者不能混为同一组背景校准结果（pp. 2214–2215）。

## 结构和后续

[[HPF辅助斜率检测与随机参考ADC时偏校准]] · [[JSSC 2019 Zhou 1GSps HPF时偏与随机参考采样#TI039|总表 TI039]]

后续须继续检查 Fig. 7–15 的晶体管级电路、Fig. 18–23 的精确频谱数值及对应校准状态；尚未运行任何复现实验。
