---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2016
author: "Chi-Hang Chan; Yan Zhu; Sai-Weng Sin; Seng-Pan (Ben) U; Rui Paulo Martins"

pdf_page: 1
architecture: "4× TI 3 b/cycle SAR"
fs_gss: 5.0
process: "65 nm CMOS"
power_scope: "5 GS/s、1 V 含片上校准 5.5 mW；6 GS/s、1.2 V 为 10.6 mW。"
tags: [paper, ti-sar, core-reviewed]
channels: 4
sndr_db: 30.76
sfdr_db: 43.12
power_mw: 5.5
resolution_bits: 6
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "foreground"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
circuit_modules: ["TI-ADC整机与交织组织", "比较器与异步SAR", "CDAC与参考网络", "数字校准与失配修正"]
mismatch_focus: ["offset_mismatch"]
paper_id: TI050
---
# A 6 b 5 GS/s 4 Interleaved 3 b/Cycle SAR ADC

> [!info] 阅读范围
> 已由 Luna 渲染并视觉检查关键原图与测量图；以下记录是核心图文阅读，不代表每个器件、所有公式均已核验。

- **作者**：Chi-Hang Chan; Yan Zhu; Sai-Weng Sin; Seng-Pan (Ben) U; Rui Paulo Martins
- **年份／来源**：2016 / JSSC
- **结构／通道**：4× TI 3 b/cycle SAR / 4
- **采样率／位数／工艺**：5GS/s / 6 bit / 65 nm CMOS
- **SNDR／SFDR／功耗**：30.76 dB / 43.12 dB / 5.5 mW
- **输入条件／范围**：2.413 GHz；4096 点 FFT；625 倍抽取；5 GS/s、1 V
- **功耗口径与备注**：5 GS/s、1 V 含片上校准 5.5 mW；6 GS/s、1.2 V 为 10.6 mW。
- **原文**：PDF 第 1 页。

## 摘要定位证据

This paper presents a 4× time-interleaved 6-bit 5 GS/s 3 b/cycle SAR analog-to-digital converter (ADC). Hardware overhead induced by a 3 b/cycle architecture is eased by an interpolation technique where around 1/3 of the hardware is saved. In addition, complicated switching controls are simpli- ﬁed with a proposed fractional DAC array switching scheme, thus reducing the design complexity and the hardware burden. A boundary detection code overriding (BDCO) is introduced to reduce error probability at the large error magnitude, by utilizing the extended time when the comparator is at reset and the DAC at settling. The ﬂoorplan of the front-end is optimized for impor- tant interleaving clock di

## 结构入库与后续

[[TI-SAR结构 050 2016 核心图文]] · [[TI050 JSSC 2016 Chan 5GSps 6b 4路 TI-SAR#TI050|总表 TI050]]。已核查核心图文；其他图表和完整校准条件仍需继续复核。


## 原始 PDF 关键页面

**PDF 第 2 页（整页，含 Fig. 2–3、14–15 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**PDF 第 10 页（整页，含 Fig. 2–3、14–15 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*


## Luna 图文阅读记录

# TI050｜6b 5GS/s 四路交织、每周期 3b SAR ADC

## 来源与阅读范围

- 题名：*A 6 b 5 GS/s 4 Interleaved 3 b/Cycle SAR ADC*。
- 作者：Chi-Hang Chan、Yan Zhu、Sai-Weng Sin、Seng-Pan (Ben) U、Rui Paulo Martins。
- PDF pp. 1–13，印刷 pp. 365–377。

## 架构与转换流程

**Fig. 2，PDF p. 2（印刷 p. 366）**：总体框图包括输入 bootstrapped switch、DAC array、3b/cycle SAR logic、decoder；下方时序把一次采样后两段预充/比较阶段及开关阶段画出。7 个比较器/动态前置放大器在 DAC 码边界上完成插值比较，三位/周期，两个周期形成 6-bit 输出。四个子 ADC 交织实现 5 GS/s。

**Fig. 3，PDF p. 2**：比较电容阵列、锁存器、动态前置放大器输出端插值。作者选择动态前置放大器输出端插值（Fig. 3(c)），目的是避开比较器直接驱动 DAC 阵列所引入的额外 kickback，同时避免在锁存器端插值时因再生延迟而损失速度。属于作者对所提结构的机制解释。

**Fig. 4–6、Table I，PDF pp. 3–4（印刷 pp. 367–368）**：Fig. 4 展示 split DAC 的传统 VCM switching 电路；Fig. 5 对比传统和本文 fractional DAC switching 状态；Fig. 6 画其采样、预充、比较与切换的节点变化。本文把边界电容设为 $1/8C_U$、$7/8C_U$，避免采用额外参考电平。Table I 比较本文与传统控制复杂度：控制位 13→8、开关 33→16、电平 3→2、单位电容 16→8、相位 5→4。上述是论文图表列出的电路/控制计数，不是版图后面积测量。

**Fig. 7–9，PDF pp. 5–6（印刷 pp. 369–370）**：Fig. 7 显示比较器输入差较小时，动态逻辑可能产生非差分 DAC 控制；Fig. 8 给出此错误条件下残差曲线偏差，最大误差约 $V_{ref}/8$（文中折合 8 LSB）；Fig. 9 的 boundary detection code overriding (BDCO) 检查特殊控制组合，命中则用映射码替换普通解码，降低边界错误引发的大残差。论文说明 BDCO 并不能消灭错误，只是在有额外再生时间/逻辑增益时降低概率；其性能受噪声、DNL 和 metastability 影响。

## offset 校准、版图与前端

**Fig. 10，PDF p. 7（印刷 p. 371）**：所示 offset calibration 电路引入 clocked variable-bias transistor pair，使动态前置放大器/锁存器的 offset 可调。校准时短接输入、根据输出翻转调整 bias 电压；重复操作直到判决接近平衡。正文称该 calibration 在片上执行。模拟方式避免给锁存器输出再加数字/模拟校正负载；文中仿真比较在相同 ±20 mV 校正范围下，所提方案速度约改善 15%。该 15% 是仿真对比，不是测量总校准收敛时间。

**Fig. 11–13，PDF pp. 8–9（印刷 pp. 372–373）**：Fig. 11 是 fractional capacitor 的对称 DAC 布局示例，Fig. 12 是四通道交织采样前端 floorplan 和 bootstrapped sampling switch 细节；Fig. 13 为芯片显微照片，图中标出约 300 μm × 300 μm 总芯片尺寸、核心区域和 offset calibration block。正文报告含 ADC 与片上校准有源面积约 0.09 mm²，不含校准约 0.008 mm²。输入采样电容仅 31 fF（含寄生、不含 PAD/ESD），输入为 1 Vpp differential。

## 实测条件与功耗边界

- **Fig. 14，PDF p. 10（印刷 p. 374）**：5 GS/s 下，图示三颗样片在近 Nyquist 测量约 SNDR 30.78/30.76/30.66 dB，SFDR 43.5/43.12/42.95 dB；频率扫描中样片 2 的指标到约 2.8 GHz 保持较平，接近 Nyquist 后下降。正文选样片 2 作为后续典型结果。
- **Fig. 15，PDF p. 10**：频谱图报告 4096 点 FFT、输出 decimated 625×。5 GS/s 时输入 2.413/5 GHz，SNDR 30.76 dB、SFDR 43.12 dB；HD3 是 SFDR 主要限制。提高供电到 1.2 V、采样率为 6 GS/s 时，输入 2.913/6 GHz，SNDR 30.13 dB、SFDR 42.07 dB，作者标注交织 image spur。
- **Fig. 16，PDF p. 11（印刷 p. 375）**：5 GS/s 的 measured BER 随误差幅度变化；作者指出 8 LSB 附近误触发概率低于 $10^{-6}$。正文提醒仪器噪声和 DNL 可能影响此测量，故这不是脱离测量噪声的芯片本征 BER 极限。
- **Table II，PDF p. 11**：本文列示 65 nm、1.0/1.2 V、5/6 GS/s、6 bit；5 GS/s 的功耗 5.5 mW、6 GS/s 为 10.6 mW；表内面积 0.008*/0.09** mm²，脚注分别为不含/含校准。正文说明 5 GS/s、单 1 V 电源下总功耗 5.5 mW，包含片上校准；模拟动态前置放大器、锁存器和采样 bootstrapped circuits 合计约 2.3 mW，逻辑约 2.09 mW、时钟发生器及 buffer 约 1.1 mW。注意功耗随 6 GS/s、1.2 V 工作点升至 10.6 mW，不可将两个速率/供电点混为一值。

摘要和实测段的主结果为 Nyquist SNDR 30.76 dB、SFDR 43.12 dB，5 GS/s，65 nm CMOS，1 V，5.5 mW。6 GS/s 数据是在 1.2 V 下测得，指标略有不同。

## 未确认项与复现边界

本文视觉检查了架构、DAC 切换、错误边界、校准电路、前端布局和测量图，但没有对每只晶体管做版图级复核。论文给出的转换和 BER 是特定样片、FFT/抽取与测试链条件下的数据；没有证据说明所有通道和长期环境漂移都达到相同指标。可复现时需明确 1 V/5 GS/s 和 1.2 V/6 GS/s 两个工况，分开记录 HD3、交织 image spur、offset 校准状态与片上校准功耗。
