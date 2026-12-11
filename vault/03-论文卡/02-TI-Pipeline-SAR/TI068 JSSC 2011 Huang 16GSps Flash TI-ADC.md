---
type: paper
paper_id: TI068
title: "A CMOS 6-Bit 16-GS/s Time-Interleaved ADC Using Digital Background Calibration Techniques"
authors:
  - Chun-Cheng Huang
  - Chung-Yi Wang
  - Jieh-Tsorng Wu
venue: JSSC
year: 2011
doi: 10.1109/JSSC.2011.2109511
status: 核心图文已读
architecture: "8-way 6-bit flash TI-ADC; 2 GS/s per channel; background comparator-offset and timing-skew calibration"
channels: 8
fs_gss: 16
resolution_bits: 6
enob_bits: 4.9
process: "65 nm CMOS"
sndr_db: 30.8
sndr_conditions: "fs=16 GS/s; fin=170 MHz; Table I. Also 28.0 dB at fin=3 GHz."
sfdr_db: 40.4
sfdr_conditions: "fs=16 GS/s; fin=3 GHz; Table I. Also 37.4 dB at fin=170 MHz."
power_mw: 435
power_scope: "Measured total excludes I/O; paper also states 54 mW per ADC channel. No separate calibration-power item is given."

pdf_pages: "1-11; key architecture/circuit/measurement figures on pp.2-10 (print pp.849-857)"
tags: [ti-adc, time-interleaved, flash, background-calibration, timing-skew, non-ti-sar, jssc]
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "交织时钟与时偏调节"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["交织时钟与时偏调节"]
mismatch_focus: ["timing_skew"]
---

# A CMOS 6-Bit 16-GS/s Time-Interleaved ADC Using Digital Background Calibration Techniques

> [!abstract] 一句话结论
> 这是一颗 **8 路、每路 2 GS/s、6-bit Flash TI-ADC**，以 16 GS/s 总速率工作。它把校准拆成两条并行但目标不同的后台环：随机斩波锁存比较器的输入失调校准，以及利用片上辅助信号过零统计、再调相位延迟的时偏校准。实测证明两类校准能改善静态线性和高输入频率 SNDR；它是高速 Flash 架构与 TI 时偏校准的对照资料，**不是 TI-SAR**。

> [!warning] 证据边界
> 下面分别标出作者文字、原图直接可见的信息和复核推导。表格中的性能来自原文 Table I/II；校准拓扑和信号方向按 Fig.1–20；性能曲线只按原文标注读取，不从图上额外估计数据。物理页码指当前本地 PDF 页码，括号内为 JSSC 印刷页码。

## 论文入口与证据范围

- 正式记录：[[TI068 JSSC 2011 Huang 16GSps Flash TI-ADC#TI068|TI068]] · 总表 · TI-ADC 原始80条待二次核验队列 2026-11-04
- JSSC vol.46 no.4，pp.848–858 (2011)，DOI: 10.1109/JSSC.2011.2109511。
- 全文文字提取覆盖 PDF pp.1–11；整页视觉核验 PDF pp.2–10，涵盖 Fig.1–23 与 Table I–II。25 张 300-dpi 局部裁图逐一与原页核对，bbox 和来源列在 TI068 图源记录。
- 状态为“核心图文已读”：不是逐器件尺寸复刻，也没有实际运行 Cadence/MATLAB 仿真。

## 1. 系统架构：8 路 Flash 交织

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

原文 Fig.1（PDF p.2 / 印刷 p.849）显示：参考时钟进入片上 DLL，生成 8 个等间隔采样相位 φ1–φ8，经 B1–B8 时钟缓冲送往 8 个 ADC 通道；8 路数字数据经解复用形成输出。模拟输入 s(t) 进入各量化通道。图中还画出片上校准信号发生器 x(t)、每通道的辅助采样/比较路径、校准处理器和送回各缓冲器的数字延迟控制 T1–T8。

原文 p.2 给出的关系是：单通道采样时钟 fc=2 GHz，时钟周期 Tc=500 ps；8 相交织后总采样率 fs=8fc=16 GS/s，相邻理想采样间隔 Ts=Tc/8=62.5 ps。图和正文说明是 8 个独立 Flash 通道，不是共享一个 SAR 核心的结构。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.2（p.2）直接显示单通道 Flash：输入采样管 M1、由电阻串形成的 63 个比较阈值、63 个 BCC（background-calibrated comparator）、thermometer-code edge detector (TCED) 和 encoder。每个比较器只有锁存器式再生比较核心，没有常规前置放大器；比较器输出先形成 thermometer code，再由 TCED 找到边沿码，最终编码为数字输出。8 路共享参考端点电压 VRT、VRB，但各自有通道量化器。

**读图解释**：6-bit Flash 需要 2^6−1=63 个判决门限，因此约 63 个比较器/通道；8 路总计 504 个 BCC。比较器数随分辨率指数增加，这是该结构换取高速并行判决的代价。后一条是对结构数量的直接计算，不是作者报告的功耗分项。

## 2. 比较器失调：随机斩波与数字累积

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.3（PDF p.3 / 印刷 p.850）显示 BCC 由随机斩波锁存器 RCL 和校准处理器 CP 组成。q[k]∈{+1,−1} 控制比较器前后的斩波；两种状态交换输入/输出映射，使比较器自身失调在数字相关统计中改变符号，而真实输入差值被保留。CP 将判决结果 D_c[k] 与 q[k] 相乘，送入 accumulation-and-reset (AAR) 和 accumulator (ACC)，输出数字修正码 T[k] 控制锁存器的可调失调。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.4（p.3）以输入概率密度函数解释失调检测：比较器失调使输出为 1 的输入区间边界发生位移，斩波状态改变时统计面积差 ΔP 的符号随失调极性反转。作者不是直接测量锁存器模拟失调电压，而是从数字判决统计中估算校正方向。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.5（PDF p.4 / 印刷 p.851）显示 AAR/ACC 如何把统计结果变成锁存器 trim：AAR 在 ±NC 阈值处产生方向脉冲，ACC 改变控制码，LAT 的等效失调按 ΔVOS 步进。作者给出的关系式为：

$$
\tau_{c,os}=N_C\frac{V_{FS}}{\Delta V_{OS}}T_C \tag{1}
$$

对本 6-bit 设计，VFS=2^6ΔVR、NC=16、ΔVOS=0.25ΔVR，因此作者算得 τc,os=4096TC，offset 统计噪声标准差为 0.13ΔVR。**原文单位不一致**：同段 p.4 印刷写 4τ≈8.2 nsec；但按 p.2 的 fc=2 GHz、TC=500 ps 代入，4×4096×500 ps=8.192 μs，和“nsec”相差 1000 倍。笔记保留原文读数，并把公式复算单独列出；不把推算单位伪装成论文原值。

原文 p.4 还说明：上电时用满幅正弦做初始 offset 校准，先调 coarse、再调 fine；正常运行后在后台继续微调 fine control。Coarse 控制步长为 32 mV，fine 步长为 0.25ΔVR≈3.2 mV，fine 范围约 ±51 mV。作者用 Monte Carlo 仿真得到 latch offset σ≈28.5 mV，并据此估计校准覆盖超过 ±4σ、504 个 BCC 的成功校准率为 96.86%；这些是**仿真统计**，不是 504 个硅上比较器的逐一测量。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.6（PDF p.5 / 印刷 p.852）给出随机斩波锁存器的晶体管示意。原文说明 RCL 是三级流水锁存器串联；最前级包含两组源耦合输入对，CK 有效时 M1/M3 提供恒定电流，以降低输入共模变化对锁存器的影响；后两级与第一级类似，并提供额外增益以减小亚稳态风险。细调由 16 对等权 nMOS varactor pair 改变锁存器节点负载，粗调由 4 对 pulling-source 控制；图上器件连线按原示意记录，未推断未标出的 W/L 或版图寄生。

## 3. 采样时钟时偏：辅助过零统计 + 可编程延迟

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.7（PDF p.6 / 印刷 p.853）展示核心思想：相邻相位 φj 与 φj+1 对同一个辅助信号 x(t) 采样；若两次采样间发生过零，两个采样点的极性会不同。对于周期性且与采样时钟不同步的 x(t)，观测到过零的概率与相邻采样时间间隔成比例，因而可用过零统计反映间隔长短。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.8（p.6）中的基础 ZCD1 由两路采样开关、比较器和 XOR 逻辑组成：比较器输出极性不同即标记一次过零。其弱点是比较器输入失调可能使固定输入附近的极性错误。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.9（p.6）改为 ZCD2：两个 comparator bit stream 分别经过一阶一位高通差分 1−z⁻¹，再由 ZC logic 判决。作者称该方案对比较器 offset 较不敏感；从图中可以看到它使用连续样本的变化而不是只看静态输出极性。不能据此推断它对所有 x(t) 波形、噪声或频率都无偏。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.10（p.6）是 timing-skew calibration processor (TSCP)：φ1 作为参考并固定 T1=0；7 个校准通道比较其余相位与相邻相位的过零统计，将测得的采样间隔同 ZC recorder 得到的名义平均间隔 m[k] 比较，再通过 AAR/ACC 产生 T2–T8，调节 B2–B8 的延迟。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.11（PDF p.7 / 印刷 p.854）显示 ZC recorder 累加来自各 ZC detector 的过零事件，每累计 8 次过零产生一次 m[k]=1 脉冲；该平均事件率用作名义采样间隔参考。校准不是直接读取每路模拟波形的绝对相位，而是利用相邻相位过零事件率差异修正各路延迟。

## 4. DLL、电路实现与物理组织

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.12（p.7）显示参考时钟进入 DLL，依次通过 D1–D8 延迟单元生成 8 相时钟；各 B1–B8 再由 TSCP 数字控制码调整。Fig.13 的延迟单元是电流控制反相器级联；Vcn 由 charge pump 生成，Vcp 由共享电流镜生成，图中 M2/M6/M8 等器件帮助避免延迟范围外的错误锁定。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.14（p.7）是 arbiter-type phase detector 与 charge pump：PD 比较 CK1/CK2 上升沿次序，up/dn 驱动 CP 对 CL 充放电，生成 Vcn。作者说明复位状态下用 M5/M6 drain 电压减小 timing dead zone。图中能看到两个交叉耦合判决支路和互补 up/dn 路径。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.15（p.7）为三反相器级联的数字可调时钟缓冲器，以 MOS varactor 改变前两级输出电容；粗调和 6 位二进制加权细调合计为 7-bit 控制。Fig.16 在 2 GHz 时钟下展示**仿真**延迟步长约 0.4 ps；不是硅上直接测得的分辨率。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.17 的片上 x(t) 发生器是 7-NAND ring oscillator。p.7 的校准设计参数选 fx=0.25fc=500 MHz；p.8 又说明本实现中通过 VXC 手动调到约 400 MHz。将这两个数分别保留为设计参数与实现描述，不把差异合并成单一“实测频率”。作者称 x(t) 不需精确频率或特定波形，抖动本身不显著影响精度；随机频率抖动有助于避免 x(t) 与采样时钟同步。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.18（PDF p.8 / 印刷 p.855）芯片照片显示 8 个 ADC 宏块围绕中心 DLL，右侧可见 resistor string、BCC array 与 encoder/PRNG/clock-generation 区域。作者报告 65 nm CMOS、active area 0.93×1.58 mm²，Table I 四舍五入为 1.47 mm²。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.19–20（p.8）分别给出 VRT/VRB 参考布线和 s(t)/x(t) 信号布线。作者强调相同通道采样点附近的 s(t)、x(t) sampler 应有相同 turn-off 时刻，二者布线要屏蔽并留间距以减小串扰；s(t) 差分路径采用近似等长、等形状 routing。该布线安排是作者给出的实现要求，论文没有单独给出其串扰改善的量化硅测量。

## 5. 原文实测指标与测量边界

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.21（PDF p.9 / 印刷 p.856）标题明确为**单个 Flash A/D channel 的测量 DNL/INL**：校准前 DNL −1.0/+4.9 LSB、INL −4.3/+5.4 LSB，出现 missing codes；offset calibration 后 DNL −0.5/+0.6 LSB、INL −0.4/+0.7 LSB。该图不能当作 8 路合并输出的完整静态线性结果。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.22（p.9）为 fs=16 GS/s、输入 fin=2.9 GHz、full-swing 正弦的实测输出谱。开启 skew calibration 后，大部分时偏相关 spur 被抑制；输出频谱的 spur 位置因输出抽取与重采样而发生搬移。作者指出残余谐波主要来自非理想输入路径，例如功分器失真、布线寄生和采样开关不匹配；不能把这些残余全部归因于时钟校准误差。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.23（p.9）是实测 SNDR 随输入频率曲线：skew calibration 在低频影响较小，接近有效分辨率带宽时改善明显；作者报告 ERBW=3 GHz，受输入采样开关带宽限制，在靠近 ERBW 处 SNDR 从 19.8 dB 提升到 28.0 dB。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

| 指标 | 原文值 | 原文位置与条件 |
|---|---:|---|
| 工艺、位数、通道 | 65 nm CMOS；6 bit；8 路 Flash | Table I；Fig.1–2 |
| 总采样率 | 16 GS/s；每通道 2 GS/s | p.2 Fig.1 及正文 |
| 输入负载 / 供电 | 1.8 pF 每输入 pin；1.5 V | Table I |
| 差分输入范围 | 0.813 Vpp | Table I；正文由 63×约12.9 mV reference spacing 得到 |
| SNDR | 30.8 dB @ fin=170 MHz；28.0 dB @ fin=3 GHz | Table I；fs=16 GS/s |
| SFDR | 37.4 dB @ fin=170 MHz；40.4 dB @ fin=3 GHz | Table I；不要跨输入频率单独挑最高值排名 |
| ENOB / ERBW | 4.9 bit / 3 GHz | Table II；ENOB 为低输入频率有效位数，ERBW 为 ENOB 下降0.5 bit处频率 |
| 功耗 | 435 mW total；文中称每通道 54 mW | Table I 与 p.9；total 明确排除 I/O；无单独校准电路功耗项 |
| 有源面积 | 0.93×1.58 mm² ≈1.47 mm² | p.8 与 Table I |
| FOM | 2.6 pJ/step | Table II；作者以 ENOB 和 ERBW 定义，横向排名前需统一定义 |

测量路径有一个容易漏掉的边界：p.9 说明 8 路数字输出先按 1/64 降采样，再送到片外逻辑分析仪；后续把采集数据重采样，等效抽取比为 1/64.125。因此 FFT 数据经过片外采集/重采样，不能把测量后端当成片上 16-GS/s 完整数字记录器。

## 6. 论文主张、可见证据与分析推断

| 主题 | 原文支持 / 可见证据 | 分析与边界 |
|---|---|---|
| 去除比较器前置放大器 | p.3 文字及 Fig.2–3：锁存器直接比较，RCL 后台补偿输入失调 | 减小每个比较器的前置放大功耗，但 63×8 个 latch 和校准控制仍有面积/开关功耗；未提供单块功耗分解 |
| 比较器失调后台适配 | Fig.3–6、Fig.21 校准前后 DNL/INL 测量 | Fig.21 是单通道静态线性；offset 校准效果有硅测证据，但没有独立 offset 收敛曲线或校准时间实测 |
| 采样时偏后台校准 | Fig.7–17；Fig.22/23 开关校准前后频谱与 SNDR | 机制可追溯，性能改善已测；残余时偏的 ps 级数值没有在图表中直接给出，不能用设计分辨率0.4ps代替残差测量 |
| 片上辅助信号 | Fig.17 是 7-NAND ring oscillator；p.8 报约400MHz，校准参数段选500MHz | 两处数值对应的实际设置口径未完全解释；模型复现宜分别扫400/500MHz，并检查同步锁定与输入依赖 |
| 线性与带宽 | Table I、Fig.21、Fig.23 | ERBW 受输入采样开关限制；不能由 16 GS/s 推断可保持 8 GHz 模拟输入带宽 |
| 芯片面积/功耗 | Table I 与 Fig.18 | 435mW排除I/O；论文没有独立列出校准功耗，不应用其他论文的校准比例估算 |

## 7. 与 TI-SAR 研究的关系：只作架构和校准对照

- **非 TI-SAR**：量化核心是每通道 63 个 Flash comparator，而非逐次逼近 DAC/comparator 回环。它可帮助理解高速 TI-ADC 如何并行量化并处理 inter-channel skew，但不能把 BCC 直接称为 SAR comparator 校准。
- 与 [[JSSC 2011 El-Chammas 12GSps Flash TI-ADC#TI066|TI066]] 的关系属于**书目引用与版本对应提示**：TI068 p.10 Ref.[11] 引用 El‑Chammas/Murmann 的 VLSI 2010 12-GS/s Flash TI-ADC；题名和作者与 TI066 的 JSSC 2011 扩展稿一致。图中只登记 TI068→TI066 的书目箭头，并注明会议/期刊版本映射；不推断两种时偏电路完全相同或存在直接技术继承。
- TI068 p.10 Ref.[13] 列出 Huang/Wang/Wu 自己的 VLSI 2010 “16-GS/s 6-bit TI-ADC with digital background calibration”。这很可能是本文的会议短稿，但本地没有找到独立会议PDF可逐图比较，因此只记录版本线索，不给它新 TI 编号，也不添加自环或“TI068→TI076”关系。原始机器候选中对 TI076 的低分标题匹配不符合论文身份。
- 从技术上可借鉴的研究问题是：辅助 x(t) 能否在 SAR 子 ADC 中稳定提供 skew 可观测性；注入信号的采样路径是否增加 kickback、额外负载或串扰；ZCD 对 comparator offset、ring-oscillator jitter 和输入频谱的敏感性；采样开关带宽是否仍成为主要 ERBW 上限。这些是后续可验证的研究问题，不是本论文已证明的 TI-SAR 结论。

## 8. 复现路线与最低验证集

### MATLAB / Python 行为级

1. 建立 8 路交织采样模型：fc=2 GHz、相位间隔62.5 ps，单独注入每路 offset、gain、static skew 和带宽差异。
2. 实现 6-bit Flash 的 63 个判决阈值与 thermometer/edge/encoder；用随机斩波 q[k] 和 AAR/ACC 模型实现 comparator offset trim。
3. 生成与采样时钟异步的 x(t)，先取400 MHz、再取500 MHz；实现 ZCD1/ZCD2、ZC recorder、名义间隔估计和延迟码更新，观察 lock-in、噪声及输入频率依赖。
4. 对齐论文测试：差分 full-scale 0.813 Vpp；测试 170 MHz、2.9 GHz 和3 GHz附近输入；比较 offset calibration 开关对 Fig.21 型单通道静态线性、skew calibration 开关对 Fig.22/23 型动态性能的作用。所有数字结果需标“模型”，不可冒称论文测量。
5. 为 FFT 复现增加1/64抽取和1/64.125等效重采样设置；分别报告芯片输入输出指标与片外采集处理。

### Cadence 分块

1. 先复现单个 RCL 锁存器、前后斩波和 fine/coarse offset 控制；扫输入共模、差分过驱动、offset trim码和温度，检查失调符号翻转统计。
2. 再复现 arbiter PD、CP、DLL current-controlled delay cell 和 B1–B8 MOS-varactor delay buffer；用 transient 验证可调范围、单调性和 metastability/dead-zone。
3. 最后连 8 路 Flash + shared VRT/VRB + sampler/clock routing，再评估采样开关带宽对3-GHz ERBW的限制。论文可见部分拓扑和参数，但不能替代65-nm PDK、完整器件尺寸、版图寄生和测试PCB。

## 9. 图源与关系证据

25 张局部图均从本地 JSSC PDF 的原始矢量页面按 PDF-point bbox 直接裁切，300 dpi；每张都先对照整页、再检查裁图标签和轴线：TI068图源索引。

- **已核书目引用**：TI068 PDF p.10 Ref.[11] → TI066（VLSI 2010会议版与JSSC 2011扩展版题名/作者匹配；保留版本说明）。
- **会议版线索**：TI068 自身 p.10 Ref.[13]。未新增论文节点；会议稿身份尚未独立比对。
- 不新增 SAR 结构卡、主结构 Canvas 节点或技术继承边。

[[00-从这里开始|TI-ADC 文献库首页]] · [[TI068 JSSC 2011 Huang 16GSps Flash TI-ADC#TI068|TI068正式记录]] · [[TI068 JSSC 2011 Huang 16GSps Flash TI-ADC#TI068|引用核验记录]] · 最新交接
