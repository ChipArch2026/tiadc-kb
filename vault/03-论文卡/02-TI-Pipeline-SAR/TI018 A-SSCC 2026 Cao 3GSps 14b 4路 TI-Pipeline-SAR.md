---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-09
venue: "A-SSCC"
year: 2026
author: "Yue Cao; Yi Shen; Shubin Liu; Lin Ling; Jiatong Xie; Chunjie Liu; Li Dang; Haolin Han; Hongzhi Liang; Dengquan Li; Ruixue Ding; Zhangming Zhu"

pdf_page: "225-227"
architecture: "4-channel TI two-stage pipelined SAR: 5-bit SAR + 8x closed-loop ringamp + 2-way 10-bit SAR backend"
fs_gss: 3.0
process: "28 nm CMOS"
power_scope: "78.6 mW includes input buffer; all digital calibration logic is off-chip; Fig. 7 gives on-chip power breakdown"
tags: [paper, ti-sar, core-reviewed]
channels: 4
sndr_db: 63.5
sfdr_db: 83.4
power_mw: 78.6
resolution_bits: 14
aliases: ["TI-SAR 018 2026 图文文献卡", "TI018 14b 3GS/s ringamp TI-pipelined SAR"]
venue_group: "A-SSCC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "hybrid_fg_bg"
research_group: "西电_朱樟明_刘术彬_沈易"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["dac_or_interstage_nonlinearity"]
paper_id: TI018
---
# A 14b 3GS/s time-interleaved pipelined SAR ADC with a PVT-robust high-gain ring amplifier and hardware-reused inter-stage offset calibration

> [!info] 原文核验范围
> 直接渲染并逐页目视核对 A-SSCC 2026 合订本 PDF 物理 pp. 225–227（印刷 pp. 198–200）：正文、Fig. 1–7。此前仅存的 p. 226 整页图没有覆盖 p. 227 Fig. 7；本卡现已补入芯片显微图与实测功耗拆分。核心图文已读不代表逐管复现。

## 论文主张与架构 — Fig. 1, PDF p. 226

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

作者给出的子通道是 5-bit SAR + 8× 闭环残差增益的 ring amplifier + 10-bit 两路交织 SAR 后级；整机为四通道 TI、3 GS/s、14-bit。这里的 5+10 是两级内部量化位数，不能直接相加为输出位数。

Fig. 1 可见首级差分 CDAC、CMP1、环形放大器、后级 CMP2 和两路 SAR 时钟。图中标注首级采样电容 CS1=650 fF、后级 CS2=50 fF、反馈缩放电容 CF=CS1/8、桥接/缩放电容 CA/CB。时序标出采样约 330 ps、放大约 450 ps，并在 ΦR2 阶段提前复位后级 CDAC2。

**作者的设计解释**：后级 two-way SAR 交替转换可放宽单级转换时间和 comparator-noise 预算，因此级间闭环增益从常规 16 降为 8；CA/CB 缩放后级量化范围，使 50-fF 后级采样电容仍能抑制 comparator kickback、降低 ringamp 负载；提前复位 CDAC2 改善残差建立。上述是论文设计动机，不等同于逐项独立消融测量。

## Ring amplifier 电路与 PVT 证据 — Fig. 2, PDF p. 226

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**图中可见**：A1/A2/A3 三级放大；A3 端有可切换 gain-boosting 支路 S1；A1→A2、A2→A3 之间分别标有 self-mirror current biasing；图中还画有高阈值器件、trapped-charge CMFB 和复位/放大相位。

**原文机理**：不用级间 AC-coupling capacitor，而通过自镜像偏置让电流比例跨 PVT 变化较小。Fig. 2 下方在 28-nm 设计假设下把 I2/I1 写成器件几何比 M 与 μn/μp、μp/μn 的函数，并说明近似稳定；S1 在 RA reset phase ΦR 关断 A3 增益增强支路。MP3/MN3 使用高阈值器件以压低过驱动并缓解 cascode headroom；MPB2/MNB2 也用高阈值器件做电流复制。

**仿真与测量分开**：PVT 仿真条件为 SS/SF/TT/FS/FF、VDD±5%、−40…85 °C；I2/I1 变化 −13.4%…+19.9%，I3/I2 变化 −44.5%…+45.2%。作者报告 ringamp 输出 THD 始终低于 −72.2 dB、闭环增益变化 −0.94%…+0.48%；据此估计最坏 spur 为 −85 dB。它们都是论文中的电路/系统仿真结论，不是全温全压芯片测量。

## 复用 CMP1 和 ringamp 的级间失调校准 — Fig. 3, PDF p. 226

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**图中可见**：放大结束时利用闭环 ringamp 的 virtual-short 关系，检测 CMP1 输入差分电压；随后使 CMP1 再作一次判决，用 DP 的符号控制电荷切换网络，调节 CMP1 preamplifier 的等效失调。

**原文算法描述**：VXP−VXN 近似 VOS,RA，DP=sign(VOS,RA−VOS,CMP1)；经过若干周期后 VOS,CMP1 向 VOS,RA 收敛，补偿级间 offset。作者报告额外开销约为每周期 4%，对应一次额外 comparator decision。

## 硅上测量、供电与指标 — Fig. 4–7, PDF pp. 226–227

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 4 是 Chip 1 的实测 DNL/INL 与输出频谱，输出抽取 127×。65536-point FFT、3 GS/s：fin=33.1 MHz 时 SNDR/SFDR=65.6/83.7 dB；fin=1499.1 MHz（近 Nyquist）时为 63.5/83.4 dB。DNL 范围 −0.58…+0.64 LSB，INL −2.09…+1.85 LSB。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 5 上图为 3 GS/s 下输入频率扫描：作者总结最高约 1.5 GHz 范围内 SNDR≥63.5 dB、SFDR≥76.7 dB。下图是 33.1-MHz 输入、三颗芯片在电源 ±5% 扫描；正文报告实测 SNDR 变化范围 1.1 dB。两种测试条件不合并为同一个最坏点。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 6 性能表给出 28 nm、1-V core、1.4-Vpp input swing、3 GS/s、14-bit、面积 0.1134 mm²、功耗 78.6 mW、Nyquist SNDR/SFDR 63.5/83.4 dB、FoMS 166.3 dB、FoMW 21.4 fJ/conversion-step。表脚注明确功耗包含 input buffer。横向对照来自作者汇总的不同论文/条件，不能视为严格同条件排名。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

此前卡片遗漏的 Fig. 7 位于 PDF p. 227（印刷 p. 200）：图中 die 标注约 270 μm × 420 μm，和 Fig. 6 面积 0.1134 mm² 数值相符；版图标出 CH1–CH4、首级 SAR、RA、两路 SAR、采样开关和输入缓冲。功耗饼图总计 78.6 mW，分项为 input buffer 35.1%、SAR 23.0%、RA 17.8%、reference 9.5%、clock 8.7%、sampling switch 5.9%。该总功耗已含输入缓冲，不含片外数字校准逻辑。

## 校准边界

| 误差项 | 原文描述的方法 | 实现边界 |
|---|---|---|
| Ringamp inter-stage gain 的 PVT 变化 | 高开环增益 ringamp 的设计目标是取消后台 inter-stage gain calibration | 作者称由电路 PVT 仿真支持；不是“无需任何位权校准” |
| CA/CB 固定增益误差与电容失配 | 一次前台 bit-weight calibration | 数字校准逻辑片外 |
| 级间 offset | 复用 CMP1 与 RA 的后台硬件校准，charge switching | 模拟校正路径在芯片上；约4%周期额外判决开销 |
| 通道 offset/gain | 数字域估计与修正 | 所有数字校准逻辑片外 |
| 通道 timing skew | correlation 估计；可调采样边沿模拟修正 | 数字估计片外，边沿调节在模拟域 |

## 可复现边界与下一步

论文给出了架构、ringamp 自镜像偏置推导、CMP1/RA 复用校准机理和硅上指标；但两页会议正文仍未提供完整晶体管尺寸、寄生提取数据、全部校准搜索细节、各模块电源电压/电流和原始 FFT 码流。复现时应：

1. 先搭建 4-way TI 行为模型，分别参数化 5-bit 首级、8× 残差增益、2-way 10-bit 后级、级间冗余、channel offset/gain/skew 和 bit-weight mismatch。
2. 按 Fig. 1 逐阶段验证 sample→SAR1→early CDAC2 reset→ringamp amplification→交替后级 conversion 的占用时序。
3. 单独验证 Fig. 2 self-mirror current ratio、A3 reset power-down、输出线性和 PVT 下闭环增益；文中数值分成仿真目标与芯片测试。
4. 按 Fig. 3 实现 CMP1/RA offset decision 与 charge-switch update，检查收敛和每周期额外判决，再与片外数字校准区分。
5. 以 3 GS/s、1 V core、1.4 Vpp、fin=33.1/1499.1 MHz、65536 FFT、127×抽取作对照；功耗比较要包含输入缓冲，片外校准逻辑另列。

器件尺寸、版图寄生、ringamp 稳定性补偿以及数字校准实现均需结合目标 PDK 自行设计和仿真，不从相似论文补值。

关联结构卡：[[TI-SAR结构 018 2026 核心图文]] · [[TI018 A-SSCC 2026 Cao 3GSps 14b 4路 TI-Pipeline-SAR#TI018|总表 TI018]]。
