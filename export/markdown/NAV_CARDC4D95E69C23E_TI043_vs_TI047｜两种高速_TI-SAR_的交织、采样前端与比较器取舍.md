---
card_id: "CARDC4D95E69C23E"
layer: "NAV"
card_type: "navigation"
title: "TI043 vs TI047｜两种高速 TI-SAR 的交织、采样前端与比较器取舍"
paper_id: "TI043"
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# TI043 vs TI047｜两种高速 TI-SAR 的交织、采样前端与比较器取舍

> [!info] 证据等级
> 基于本轮独立视觉查看的 **Kull JSSC2018 PDF p.2–7 Fig.1/2/6/7/9/13/15、Table I** 与 **Frans JSSC2017 PDF p.4–8 Fig.10/11/12/14/15/16/19、Table I**。对比只说明技术异同，不表示技术引用、因果演化或同条件功耗优劣。

| 维度 | TI043 — Kull 2018 | TI047 — Frans 2017 |
|---|---|---|
| 主要对象 | 独立超高速 ADC | 56Gb/s PAM4 RX 内 ADC |
| 结构 | 16 sampling switches×4 SAR = 64 | 四相7GHz S/H×8 SAR=32 |
| fs / 标称分辨率 | 24–72GS/s，8bit | 28GS/s，8bit |
| 第一级采样 | 16个 NMOS direct samplers+feedthrough补偿+source follower | 4相7GHz S/H，两个共享 buffer 的相位必须non-overlap |
| 第二级 | 每 sampler 驱动4个分时SAR CDAC bootstrapped input | 每相分成8个875MHz top-plate SAR |
| SAR comparator | 每SAR **8个 comparator** 顺序触发，减去中间 reset penalty | 每SAR **1个 preamp + StrongArm** 多次判决 |
| CDAC 特点 | mixed differential/single-sided switching、fractional VREF | 8b SAR但实际仅7b top-plate CDAC，127个Cu（Cu≈0.4fF） |
| Clock skew knob | Fig.7 pass-gate pulse + 5bit binary Cskew，10–20fs设计步长 | Fig.11 R-2R DAC→Vctrl→M1/C1，<100fs设计目标；Fig.12 PVT simulation ±3.7ps |
| Interchannel calibration的参数求解 | 片外启动阶段正弦波求gain/skew/BW设置 | 实测校准/均衡由片外 FPGA 参与，PRBS31 数据可用于live sequence |
| 主要输入瓶颈 | interleaver input bandwidth、source follower、接口共模、clock jitter、CDAC寄生 | 两级采样沿alignment、7GHz clock skew、CDAC reference、preamp noise与高速PAM4残余ISI |
| ADC功耗口径 | 48GS/s 97mW、72GS/s 235mW（interleaver+SAR阵列） | 28GS/s ADC280mW（Table I含ADC clock），全transceiver550mW不含DSP |
| 近Nyquist图示成绩 | 72GS/s p.7 Fig.15 SNDR30.51/SFDR44.12dB | 28GS/s p.7 Fig.19 SNDR31.5/SFDR39.1dB |
| 测量信号 | 高速 ADC sine FFT，供电和输入摆幅随fs变化 | ADC-only测试第二RX lane **旁路CTLE**；先PRBS31校准后正弦FFT |

## 原始图快速定位

- TI043：TI043 16路直接采样与feedthrough补偿 → Fig.6、PDF p.3；TI043 5bit电容式时偏微调 → Fig.7、p.4。
- TI047：TI047 7GHz R2R-RC时偏调节器 → Fig.11、PDF p.4；TI047 preamp与StrongArm比较器 → Fig.16、p.6。

> [!warning] 测量不可直接排名，原文差异保留
> 图中输入频率、供电、输入摆幅、时钟分配与参考缓冲范围不同，因此 **97/235mW 与 280mW 不宜直接作能效排名**。TI043 Table I 的 72GS/s 输入幅度为0.65V、Fig.13扫频标0.6V；TI047 Fig.19/Table I 低频ENOB6.5，而正文p.8写6.3，均原样保留。

## 对新的 TI-SAR 电路设计的可验证假设

1. **先做三级带宽归因**：外部输入→front sampler，sampler→source follower/THA，THA→子SAR/CDAC；单独模拟与级联结果可能相差很大。不能看到总 3dB bandwidth 就把损失全归为 bootstrap。
2. **以相位图驱动实际 non-overlap 检查**：TI043 的 1/8 duty、TI047 的 40% 7GHz clock 和 3UI 子脉冲控制的不是同一组开关。要对照输入/保持节点检查每个相邻相位是否串通。
3. **分离硬件调时偏和系数估计**：binary-C vs R2R-RC 是电路差异；“后台算法可处理PRBS”不是等价于“该测试芯片内含完整片上背景 LMS”。
4. **比较器数与 CDAC 寄生**：八 comparator 时比较器输入寄生、clock负载与EM不同；单 comparator+preamp/SA 时关注 preamp settling、reset memory、kickback。
5. **FFT 条件固定后再跨文献比较**：full-scale、input fin、aperture jitter、pre/post-cal、抽取、reference driver/DSP boundary 需先统一。

## 尚未完成的验证

没有从 Fig.6 或 Fig.16 得到完整晶体管尺寸，也没有各自的 PVT transistor simulation／PLL clock jitter实测数据；上述假设是**后续可执行验证框架**而非已验证的设计改进。两个主结构卡的 compares_with 仅说明“比较关系”，derived_from 均为空。

TI-SAR结构 043 2018 已核对核心图文 · TI-SAR结构 047 2017 已核对核心图文 · TI-ADC 结构关系图.canvas · 原图来源索引
