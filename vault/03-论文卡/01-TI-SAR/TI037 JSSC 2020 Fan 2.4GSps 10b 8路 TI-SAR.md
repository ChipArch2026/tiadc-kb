---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2020
author: "Qingjun Fan; Yi Hong; Jinghong Chen"

pdf_page: "151-161; key figures 153,155,157,159,160,161"
architecture: "8-way TI-SAR; bypass window with bit-cycle skipping and opportunistic comparator-offset calibration"
fs_gss: 2.4
resolution_bits: 10
channels: 8
process: "28 nm FDSOI"
sndr_db: 49.02
power_mw: 9.8
power_scope: "0.9V ADC chip includes on-chip opportunistic comparator-offset calibration; interchannel gain/offset/skew correction processed off-chip"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 037 2020 核心图文文献卡", "TI-SAR 037 2020 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["比较器与异步SAR"]
mismatch_focus: ["offset_mismatch"]
paper_id: TI037
---
# JSSC 2020 Fan｜A Time-Interleaved SAR ADC With Bypass-Based Opportunistic Adaptive Calibration

> [!info] 视觉和阅读范围
> 实际查看本地原始 JSSC_202008.pdf 的 **p.153/155/157/159/160/161**（原论文第 3/5/7/9/10/11 页）及放大关键 Fig.3、9、13、17；其余原文根据 PDF 原生文本验证，不认作全文精读。PDF 为 IEEE accepted version，原文分页为 1–11 页，合订 PDF 页码另记。

## 一、8 路 TI-SAR：绕过窗口与动态判决长度

- 作者在 28nm FDSOI 的 8-way 2.4GS/s、10bit SAR 内构造 bypass window（跳过后续部分 bit-cycle）。Fig.3(a)(b)(c)，PDF p.153，展示分裂/重组 CDAC 使某些码区可以跳过部分决策；由于新的电容序列非纯二进制，加入 redundancy 约束避免 overrange。
- **关键机制**：输入 residue 落入指定 bypass window 时，SAR 减少剩余比较阶段；部分转换提前结束，由此出现不固定长短的转换空档。这个空档不是额外强加的独立校准周期，而是利用于 comparator offset calibration。
- **Fig.9/10，PDF p.157**：全 ADC 8 通道 time interleaving，图内包含 retimer、clock generator、串行 MUX/decimation、local reference reservoir。单通道分别有两套 comparator 路径，随 conversion progression 选择，提前结束的机会与校准调度相关。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 二、片上比较器 offset calibration 与片外交织校准必须分开

- **Fig.13，PDF p.159**：比较器旁有 coarse SCCP 和 fine SCCP switched-capacitor charge pump，基于控制信号 ENCAL 等更新 Vcal；通过自适应 coarse/fine step 与选择校准时隙，修正同一 lane 内用于高速转换的比较器 offset。
- **Fig.5–6，PDF p.155**：阈值与校准步长对收敛/噪声的曲线明确来自 behavioral simulations；不是芯片直接测得的校准时间或功耗。作者报告校准引入 tens μW 级开销和约 0.16mV 典型 IRN，不能误写成对所有输入都恒定。
- **PDF p.160 Measurement Results**：**inter-channel offset/gain/timing mismatch 的校准在片外进行**。offset/gain 在低频输入拟合补偿，sampling skew 使用片内可调时延单元 DCDE，但 **DCDE 的设定值由片外输出正弦拟合求出**（在 2.4GHz 输入下）；数据片内抽取 49 倍用于采集。绝不能把这组频谱称为所有通道失配都已在片上后台自校准。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 三、局部参考电容储能与功耗

- **Fig.11，PDF p.157–158**：为每路 DAC 配 local charge reservoir，样本之间预充参考，减轻分布式参考 buffer 的交织串扰；存在与输出码相关的 reference droop，设计必须保证 DAC 每步建立。不是“理想参考始终不变”的假设。
- **PDF p.160–161**：总 ADC 功耗 **9.8mW@0.9V, fs2.4GS/s**；interleaving overhead 2.93mW，其中 clock generation/distribution 2.68mW、MUX/decimation 0.25mW；比较器连 opportunistic calibration engine 1.58mW；参考刷新开关 0.62mW。未列出的模块不能从这些数字简单反推为实测精确功耗。
- ADC core 面积按原文长度 **217μm ×672μm**（含本地 reference reservoir），不是单纯 CDAC 面积；单端总采样电容约360fF、DAC占约70%。

## 四、实测频谱、条件和仿真边界

- **Fig.17，PDF p.160**：fin=832.29MHz，输出数据已 **49× decimation**；片外交织 mismatch 校准前 SNDR46.46dB、SFDR52.83dB、ENOB7.42bit；之后 SNDR51.61dB、SFDR65.99dB、ENOB8.28bit。
- **Fig.18/正文 p.161**：低输入频率 SNDR约53dB；**Nyquist 附近 SNDR49.02dB**，Walden FoM17.7 fJ/conversion-step，Schreier159.9dB；不同频点不能与 Fig.17 的 832.29MHz 结论混为一处。
- **Fig.16 p.160**：DNL −0.78/+0.67LSB，INL −0.64/+0.96LSB，8.42MHz 略超满幅输入；**Fig.19 p.160**：51MHz 输入下 DR52.1dB；Fig.20 为低频输入的供电与共模扫描。Fig.5/6 的 calibration 影响与 DAC C 数组属于行为仿真和设计分析，不是实测谱线。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 五、复现视角与限制

- 若进行单次输入固定点/RTL 联合校准研究，应分开验证 **lane 内 comparator offset**（片上 SCCP）与 **8-lane offset/gain/skew**（本文数据采集后片外求参），两者不属于同一校准闭环。
- bypass window 令 ADC conversion length 非固定，校准时隙统计与输入幅度及分布相关；不能直接套用固定14-step 或每采样必触发的校准节拍。
- 未执行 Virtuoso OA/网表、完整开关导通时序与 chip-level 寄生仿真。图级证据已复核，不宣称全论文逐晶体管精读。
- [[TI-SAR结构 037 2020 已核对核心图文]] · [[TI037 JSSC 2020 Fan 2.4GSps 10b 8路 TI-SAR#TI037|TI037]] · 原图来源索引
