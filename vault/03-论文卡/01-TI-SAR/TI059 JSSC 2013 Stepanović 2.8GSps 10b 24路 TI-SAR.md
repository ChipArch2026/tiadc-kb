---
sndr_db: 50.9
review_stage: "verified_selected_original_pdf_architecture_calibration_and_measurement_pages"
resolution_bits: 10
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-09
venue: "JSSC"
year: 2013
author: "Dušan Stepanović; Borivoje Nikolić"

pdf_page: "原PDF物理 p.3 Fig.2–4；p.9 Fig.15/17；p.11 Fig.24/Table I；p.1 Abstract；核心图已直接查看"
architecture: "24-way TI-SAR + SAR0/SARt reference channels; 11-bit radix-1.85 CDAC; digital bit-weight/offset and timing LMS"
fs_gss: 2.8
channels: 24
power_mw: 44.6
process: "65 nm CMOS"
power_scope: "44.6mW is the reported ADC total at 2.8GS/s/1.2V with calibration running; Fig.24 assigns 23% to calibration. The ~10mW calibration RTL synthesis/P&R number is an estimated component within that breakdown, not an extra or a separate silicon measurement."
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 059 2013 核心图文文献卡", "TI-SAR 059 2013 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "数字校准与失配修正"
calib_mode: "background"
research_group: "伯克利_斯坦福_UCLA"
circuit_modules: ["数字校准与失配修正"]
mismatch_focus: ["timing_skew", "offset_mismatch"]
paper_id: TI059
---
# A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 3 dB Effective Resolution Bandwidth of 1.5 GHz in 65 nm CMOS

> [!important] 阅读范围
> 已核验原 PDF 的架构、校准和测量关键页；属于核心图文阅读，不代表全文逐晶体管精读或已在 Cadence 复现。架构图和关键指标直接对应 PDF 第 3、9、11 页。

## 研究动机和架构

作者将极小 CDAC 电容设到热噪声约束附近以降低输入负载与功耗，并用数字校准应对 50 aF 量级电容和交织通道的失配（Abstract，PDF p.1）。系统包含 **24 路交织 SAR 通道**，另有 SAR0、SARt 两个参考/校准通道。TI 通道按 $f_s/24$ 采样；参考通道按 $f_s/25$ 采样，每 24 个参考样本对应 24 路各一次校准步骤。SARt 输入路径串有 $\Delta R$ 用于时序校准（Fig.2，PDF p.3）。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

每个 SAR 通道是全差分实现；Fig.3 为简化单端图，包含 11-bit 电容 DAC（名义 radix 1.85）、比较器、SAR 逻辑和开关。作者报告 LSB 电容为 50 aF（Abstract，PDF p.1；电容实现讨论见 p.7）。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 位权校准和公式

SAR 的原始位 $d_i$ 经数字系数 $C_{d,i}$ 加权求和，再叠加通道偏置项 $V_{os,d}$；作者给出的关系为（Eq. 1，PDF p.3）：

$$
D_{out}=\sum_{i=0}^{N-1} C_{d,i}d_i+V_{os,d}.
$$

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

线性校准用直接/反向开关两种转换模式产生误差，LMS 更新数字位权；参考通道借助伪随机模式选择估计误差。时序校准由独立的 timing LMS 估计通道时偏，再通过可编程延迟微调采样时钟边沿（Fig.2，PDF p.3；Fig.15，PDF p.9）。加权求和逻辑需持续运行；LMS 收敛后可停机、周期运行或持续运行。该样片在约 900 MHz 正弦信号下训练，然后冻结系数进行后续频率测试（PDF p.9）。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 实测指标与功耗边界

Fig.17 的输入频率为 1379.56 MHz：校准前 SNDR/SFDR 为 31.6/39.2 dB，校准后为 49.7/59 dB（PDF p.9）。Table I 报告 2.8 GS/s、峰值 SNDR 50.9 dB、SNDR >48 dB 至 1.5 GHz、SFDR >55 dB 至 2 GHz、ERBW 1.5 GHz、输入带宽 >3 GHz，1.8 Vpp-diff 输入、1.2 V 供电；表中分辨率为 11-bit 输出，10-bit 时 SNDR 损失小于 0.5 dB（PDF p.11）。Abstract 的带内指标写作 SNDR >48.2 dB；Table I 写 >48 dB，保留原文两种精度。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**功耗纠正：** PDF p.11 将 44.6 mW 明确写作 2.8 GS/s、1.2 V、校准运行时的 ADC 总功耗。Fig.24 将总功耗分为校准 23%、SAR logic 43%、clock 19%、input/comparators 12%、references 3%。PDF p.9 另给 RTL 综合和 place-and-route 的校准逻辑功耗估算约 10 mW。这个估算是总功耗拆分中的校准分项估计，不应再加到 44.6 mW 上，也不是单独的硅上实测数值。训练使用约 2.2 Vpp-diff、约 900 MHz 正弦信号；后续测量在室温、2.8 GS/s、1.2 V 下进行，输入幅度通常为 1.8 Vpp-diff（PDF p.9）。

## 复现检查点

1. 先搭建 24 相交织与两路参考通道时序，分别检查 $f_s/24$ 和 $f_s/25$ 的采样关系。
2. 在行为模型中加入 radix-1.85 CDAC 位权误差、比较器偏置和通道时偏；数字输出按 Eq.1 加权。
3. 分开验证 direct/reverse switching 的线性 LMS 和 clock-edge timing LMS，检查冻结系数后跨频测试的表现。
4. 性能对照时固定 FFT、输入幅度、采样率和校准状态，并单独记录 RTL/P&R 估算与芯片总功耗。

晶体管尺寸、延迟单元版图参数和完整 LMS 定点实现需要回到全文及工艺设计环境确认；当前卡片没有补造这些细节。

[[TI-SAR结构 059 2013 已核对核心图文]] · [[TI059 JSSC 2013 Stepanović 2.8GSps 10b 24路 TI-SAR#TI059|TI059]] · 原图来源索引

