---
type: paper
status: 核心图文已读
created: 2026-11-03
updated: 2026-11-09
venue: CICC
year: 2026
author: Zijian Liu; Minglei Zhang
doi: 10.1109/CICC65509.2026.11509493
architecture: HSI-TI-time-domain
channels: 4
fs_gss: 12
sndr_db: 36.2
sfdr_db: 43
power_mw: 96.5
power_scope: 论文列片上模块合计；后台数字校准实现及功耗边界需核实
tags: [paper, ti-adc, zhang-minglei, sub-sampling, front-end]
venue_group: "CICC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "采样与自举开关"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
circuit_modules: ["采样与自举开关", "TI-ADC整机与交织组织"]
mismatch_focus: ["timing_skew"]
paper_id: TI003
---
# CICC 2026 Liu 张明磊 12GSps 层级共享欠采样ADC

> [!info] 来源和阅读范围
> Zijian Liu、Minglei Zhang、Yannan Zhang、Zehang Wu、Yan Zhu、Rui P. Martins、Chi-Hang Chan，*A RF Sub-Sampling ADC with Hierarchical Sharing Interleaver Achieving >34.5/41dB SNDR/SFDR for Up to 40GHz Ka-Band Inputs*，CICC 2026，DOI 10.1109/CICC65509.2026.11509493。本地 PDF：四页全文可读；已视觉核查 Fig. 2、4、6 和测量页，器件级电路尺寸与全部非理想条件未披露。

## 1. 一句话理解：为什么 12 GS/s 能看 33 GHz

ADC 采样输入时会发生频谱折叠。对已知频带、满足带通欠采样条件且前端具有足够带宽的信号，可以用低于两倍载波频率的采样率将高频信号折叠到较低频率，再做数字处理；必须靠前级滤波／频率规划避免不同频段重叠。12 GS/s 不是 33 GHz 输入频率的两倍，也不能说明任意 0–40 GHz 宽带信号都能不混叠地恢复（Fig. 1，p. 1）。

论文用一个公共首级高速采样点将信号锁存，再通过被动电荷共享和较慢的分支缓冲送给四个 3-GS/s 子 ADC，试图减少由多个首级采样器独立响应引起的相对时偏与频率响应差异。

## 2. 为何引入层级共享

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 2，p. 2 比较 in-line demux、master T/H、传统层级交织和本文 HSI。本文操作链是 $\Phi_1$ 首级采样 → $\Phi_2$ 分支被动共享 → $\Phi_3$ 子缓冲建立并送入单路 ADC。被动共享把高速采样节点与子缓冲输入隔开，使子缓冲得到更长建立时间；论文对四路结构提出可达原有基准 $t_0$ 的 7 倍，这是架构时序上限而非所有工作点都实测 7 倍（Table I、Fig. 3，p. 2）。

共享不是没有代价：文中报告共享幅度衰减约 0.67，随后差分双倍采样（D2S）的有效增益约 1.65 用于恢复幅度；D2S 与寄生也会引入自己的噪声和失配。$0.67\times1.65\approx1.11$ 只是按文中约数的粗略乘积，不能据此断言精确的系统增益或噪声系数。

## 3. 单通道与时序

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 4、pp. 2–3：首级采样电容 $C_1$ 约 40 fF，四个支路通过共享开关、采样电容和子 buffer 依次取得保持值。12 GHz 片外时钟送入首级低抖动 clock buffer，其余相位经片上分频与选择产生。单路 ADC 包含两个 4-bit 时间域量化器、1-bit 冗余；ping-pong passive residue transfer（P3RT）只复制交替共享电容路径，而第二级时间量化器保持单套，作者希望兼顾速度、面积和通道一致性（p. 3）。两组电容具体开关极性与器件尺寸尚需详细仿真验证。

## 4. 芯片结果和校准范围

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 6、p. 3：12 GS/s 时，5.9995 GHz 输入得到 38.1 dB SNDR、54.2 dB SFDR；33.001 GHz 输入得到 36.2 dB SNDR、43.0 dB SFDR。FFT 为 16384 点，图中数据经 1875 倍抽取；横轴为抽取后频率。芯片 28 nm、面积 0.035 mm²、功耗 96.5 mW；Fig. 5 将其分为 46.5 mW HSI、21.2 mW 时钟和 28.8 mW 单路 ADC 阵列。片外测试及后台数字校准的完整功耗边界在四页摘要中未明确。

论文报告单通道 offset、级间增益和 MSB 位权前台校准后固定，剩余 TI offset/gain 做数字后台校准；作者称不需要 timing skew 和带宽失配校准（p. 3）。这是在该架构和测试条件下的作者主张，不代表所有源、后级、温度和非理想条件下时偏严格为零。Fig. 8 的扫频数据支持其给定条件下至 40 GHz 的性能，不能替代宽带多音/调制信号在各种通道占用下的完整系统验证。

> [!note] 2026-11-09 原PDF指标、功耗与位数复核
> PDF p. 3 Fig. 5–6：12 GS/s、5.9995 GHz输入测得38.1/54.2 dB，33.001 GHz输入测得36.2/43.0 dB；均为16384点FFT、1875×抽取。Fig. 5的96.5 mW由HSI 46.5 mW@1.1 V、clock 21.2 mW@0.9 V、unit ADC 28.8 mW@0.9 V组成；p. 4 Table II的front-end power 67.7 mW=HSI+clock。前台校准offset、inter-stage gain、MSB bit-weight，剩余TI offset/gain后台校准；短文未单列数字校准功耗。两级4-bit量化器加1-bit冗余不足以独立确定名义输出位数，故保持未注明。

## 5. 与 72-GS/s 工作的联系

[[JSSC 2025 72GSps 论文扩展版与校准条件]] 以 2×8×4 层级网络支持近 Nyquist 36 GHz 输入；本论文以一个首级采样节点和被动共享支持 33–40 GHz 欠采样输入。两者速率、量化与应用条件不同，尤其欠采样依赖信号频带规划，不能单以 FoM 排序。可比较的机制是：前级采样负载、支路建立时间、带宽误差如何转化成镜像杂散。

## 6. 可复现实验

1. 用相同 12 GS/s、四路和相同有效输入带宽，建立传统层级与 HSI 的开关电容时序模型；匹配总电容、buffer 静态电流和实际非重叠间隔。
2. 逐步注入首级开关 $R_{ON}$／电容失配、共享后衰减、支路 buffer 建立常数及 ADC 加载，记录首级节点、四路保持电压与频谱 spur；比较有没有公共采样节点。
3. 以 6 GHz 和 33 GHz 单音及有限带宽双音测试频谱折叠；说明混叠规划、输入功率、频率、FFT、时钟抖动和实际滤波。未做这些仿真时，不宣称复现。

关联：张明磊教授论文与TI ADC研究入口、TI-ADC 总调研表与入门总结。


## 已入库的电路结构

- [[12GSps 层级共享欠采样前端]]
