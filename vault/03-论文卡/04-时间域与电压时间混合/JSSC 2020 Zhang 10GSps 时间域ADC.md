---
type: paper
status: 核心图文已读
created: 2026-11-03
updated: 2026-11-09
venue: JSSC
year: 2020
author: "Minglei Zhang; Yan Zhu; Chi-Hang Chan; Rui P. Martins"
architecture: TI-time-domain
channels: 4
fs_gss: 10
resolution_bits: 8
sndr_db: 40.1
power_mw: 50.8
power_scope: 不含一对时钟接收器与输出数据组合及降采样
process: "65 nm CMOS"
sfdr_db: 52.8

pdf_pages: "85–94"
tags: [paper, ti-adc, zhang-minglei, time-domain]
venue_group: "JSSC"
arch_family: "time_domain_adc"
signal_domain: "time"
primary_category: "时间域VTC/TDC与时量化"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
circuit_modules: ["TI-ADC整机与交织组织", "时间域VTC/TDC与时量化"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI011
---
# JSSC 2020 Zhang 10GSps 时间域ADC

> [!warning] 阅读状态
> 已核查系统架构 Fig. 1–3、测量 Fig. 17/20、Table II 与校准/功耗正文；晶体管级连接仍未逐节点核对。

张明磊等，*An 8-Bit 10-GS/s 16× Interpolation-Based Time-Domain ADC With <1.5-ps Uncalibrated Quantization Steps*，JSSC 55(12), pp. 3225–3235，DOI 10.1109/JSSC.2020.3012776。四路 TI、每路 2.5 GS/s，65 nm CMOS；Fig. 17 在 4.9719 GHz（近 Nyquist）测得 40.1 dB SNDR、52.8 dB SFDR，在 18.092 GHz 测得 37.6/46.7 dB。50.8 mW@1.0 V 不含一对时钟接收器的 4.9 mW，也不含输出数据组合/降采样（PDF pp. 93–94）。

作者摘要提出 16 倍时间插值实现时间域级间增益与细步长，并用延长时间的余量传递减少亚稳态影响。PVT 无需校准是论文针对所述级间增益和量化步长的主张，不能扩展成整个 TI ADC 完全无校准；原文 p. 3232 还说明 VTC offset 做过一次前台校准。



复现重点：先建VTC增益、16×时间插值、coarse/fine TDC与延长余量传递行为模型，再加入时间步长非线性、通道偏差、失配与亚稳态；具体晶体管级细节仍须回到原文 Fig. 10–14（PDF pp. 88–91）逐图确认。


## 单通道怎样工作

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 2，p. 3227：输入首先由采样保持电路捕获，然后 VTC 把电压差转换成时间差，粗 TDC 得到粗码，time residue transfer 把剩余时间信息交给精 TDC，最后数字对齐。图中每路采样电容为单端 45 fF，单路速度 2.5 GS/s，采样时段标为约 100 ps；四路交织才构成总计 10 GS/s。图中 4-bit coarse 与 5-bit fine 含冗余，不能直接相加为 9-bit 输出。

## 16 倍插值是什么意思

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 3，p. 3228：四层 2× 相位插值逐步细分两个时间边沿间隔。论文给出 22 ps 输入间隔经 16 等分产生约 1.375 ps 的标称步长。它不是把某个物理时间间隔直接放大 16 倍：对粗细级数字权重而言，细化比率构成等效级间增益。实际插值仍有非线性、负载和器件失配，不能因为结构比例固定就忽略这些误差。

Fig. 5 对 Vernier 差分延时和插值方案做行为仿真比较；它反映建模设定下的随机误差敏感性，不能代替硅片 PVT/失配测量。Fig. 10 的余量传递及 metastability 抑制关系到定时，但当前笔记尚未完整逐器件复核，复现时应先回到原图（pp. 3228–3230）。

## 实测结果、PVT 与校准边界

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig. 17，PDF p.92（印刷 p.3232）。** 10 GS/s 下的 8192 点输出频谱以 375× decimation 显示。近 Nyquist 输入 4.9719 GHz 时 SNDR/SFDR 为 40.1/52.8 dB；18.092 GHz 输入时为 37.6/46.7 dB。后一个点说明该采样前端支持高于 Nyquist 的输入频率，不能把它当作标准 Nyquist 测试值。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig. 20，PDF p.93（印刷 p.3233）。** 两颗芯片在 −55 至 125°C 温度变化下 SNDR 变化小于 0.5 dB，在电源 ±5% 变化下小于 0.6 dB；该图是在共同输出摆幅条件下比较。正文还报告输入信号功率变化分别小于 1.1 dB 和 0.9 dB。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Table II，PDF p.93。** 表中给出 61.5 fJ/conversion-step Walden FoM、150.0 dB Schreier FoM。对比对象的功耗边界并不完全一致，不能只按功耗数字直接排序。

校准并非“整机无校准”：PDF p.92（印刷 p.3232）说明 VTC offset 进行一次前台校准；通道 gain、剩余 offset、time skew 和 residue-transfer offset 在后台校准，偶尔开启以跟踪温度/电源慢漂。论文主张不校准的是 16× 插值架构的时间量化步长及级间增益。50.8 mW 分项见 PDF pp.93–94：多相时钟 12%、ADC 前端（S/H+VTC）14%、coarse TDC 与 residue-transfer 30%（二者按估计 0.58:0.42 分配）、fine TDC 44%；未计一对时钟接收器和输出数据组合/抽取。

## 复现建议

先构造 VTC 增益、粗 TDC 量化、时间余量和细 TDC 的行为模型，逐步加入时间步长失配、插值非线性和粗细重叠；测试对总输出码与 SNDR 的影响。之后再以工艺实际器件建立单个插值单元，测输入边沿间隔、输出时刻、摆幅与负载变化。原文的“步长无需校准”与 VTC offset 前台校准并存。
