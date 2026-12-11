---
power_mw: 11.44
sfdr_db: 76.78
sndr_db: 64.69
review_stage: visually_verified_key_original_pdf_pages_not_full_paper
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-09
venue: "A-SSCC"
year: 2025
author: "Peizhe Li; Danfeng Zhai; Chixiao Chen; Wenning Jiang"

pdf_page: '物理 pp.279–280（印刷 pp.241–242）；Eq.(1)–(2) 在 p.279；Fig.1–6 在 p.280'
architecture: "2-way TI, two-stage 7b+7b pipelined SAR, 1-bit overlap, 32x interstage gain, RDA"
fs_gss: 0.8
resolution_bits: 13
channels: 2
process: "28 nm CMOS"
power_scope: "1V, 1.6Vpp-diff full-scale; 11.44mW reported ADC breakdown = clock 2.50 + stage1 2.33 + stage2 0.88 + reference 1.61 + RA 4.12mW; paper does not explicitly state whether test-purpose input buffer is included; off-chip digital interchannel offset/gain calibration is not included"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 025 2025 核心图文文献卡", "TI-SAR 025 2025 摘要文献卡"]
venue_group: "A-SSCC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["dac_or_interstage_nonlinearity"]
paper_id: TI025
---
# An 800MS/s 13b 2× TI Pipelined SAR ADC Using Rapid Digital Amplification with Residue-Aware Reference

> [!info] 原始证据范围
> 直接检查本地 A-SSCC 2025 原 PDF 物理 pp.279–280（印刷 pp.241–242）。Eq.(1)–(2) 在物理 p.279；Fig.1–6 全在物理 p.280。整页 300 dpi 渲染、八张局部裁图及 bbox 见 原图来源索引。这是两页会议论文的关键图文分析，不是晶体管级复现。

## 一句话结论

这篇论文在两路 400MS/s、两级 7-bit SAR（含 1-bit 级间重叠）的 800MS/s TI-Pipeline-SAR 中，用 **rapid digital amplification (RDA)** 调节 cancellation CDAC，内部压低 residue amplifier 的 inter-stage gain error (ISGE)。它用残差相关参考电压帮助设置取消电容，并把 RA 复用为极性检测前置放大器。实测 800MS/s、345MHz 输入下 SNDR/SFDR 为 64.69/76.78dB，功耗 11.44mW；交织通道 offset/gain 的数字补偿仍在片外。

> [!important] 必须区分的三件事
> 1. RDA 处理的是流水线级间增益误差；它不等于 TI 通道 offset/gain/skew 的整套后台数字校准。
> 2. Fig.1 的等效开环增益、SQNR、PVT曲线是作者给出的设计/仿真证据；Fig.4–5 才是实测频谱、线性度和 SNDR 曲线。
> 3. Fig.2 的 17 次收敛是作者画出的码值过程，不是论文报告的硅上收敛时间测量。

## 1. 结构与工作原理

### Fig.1：RDA 的三个模块

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.1 可见 cancellation CDAC、residue-aware reference generator (RARG) 和 polarity detector (PD)：

- Stage 1 的 `CDAC1=2pF` 产生 residue；RA 的差分输出标为 `VOP/VON`。
- Stage 2 的 `CDAC2=160fF` 接收放大后的 residue；辅助电容 `CA=40fF` 的电压经 FVF 缓冲，形成 `VRCP/VRCN`，供 cancellation CDAC 使用。
- `CC=165fF` 由图中 `CC/2 ... CC/128` 的八位电容支路控制，码为 `SCC[1:8]`；它作用于 Stage 2 节点，以调节 `VDAC2=VSP2−VSN2`。
- RA 输出被用于 PD 的残差极性判定，因此作者称不需要额外的低噪声 sense comparator。图中端口和开关标号可见，但没有晶体管尺寸、偏置数值或版图寄生数据。

以上电容值同时由 p.279 正文给出；结构连线以 p.280 Fig.1 原图为准。

### Fig.2：逐周期抵消 ISGE

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

作者描述的流程是：

1. **Step 1**：RA 闭环放大 residue；`CA` 保存的 residue 信息由 FVF 变成 `VRCP/VRCN`；`SCC[1:8]` 先清零，PD 读取 `VO=VOP−VON` 的极性。
2. **Step 2**：关闭 RA，更新 `SCC` 并接入 `CC`，调整第二级的 `VDAC2`。计数器从 `11000000` 初始化。
3. **Step 3**：RA 转为开环放大剩余 residue，PD 再次判断极性 `DP`；正文称 `DP=1` 时 counter 加一，否则减一；新码在下一周期用于切换 `CC`。

论文称 17 个 convergence cycles 后，码在 `11010000` 与 `11010001` 两个相邻值间摆动。Fig.2 是过程示意，未标注硅上采集条件。DP 判决与下一周期码更新的边沿/寄存关系需以实现时序确认，不能仅凭示意图反推 RTL。

### Eq.(1)–(2)：等效闭环增益和取消电容下限

p.279 Eq.(1) 定义等效闭环增益：

$$
A_{\mathrm{ECL}}=A_{\mathrm{CL}}\left(1+\frac{2A_{\mathrm{FVF}}C_C N_{\mathrm{CN}}}{255C_{2\mathrm{TOT}}}\right).
$$

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

文中定义 `A_CL` 为 Step 1 中含 ISGE 的闭环增益，`A_FVF=0.75`，`N_CN` 为十进制 counter 值（0–255），`C_2TOT=CDAC2+CC+32·CF/33=400fF`。据此，Eq.(2) 给出实现目标 RA 闭环增益 `K` 时的 `CC` 尺寸条件：

$$
C_C>\frac{C_{2\mathrm{TOT}}\left(\frac{K}{A_{\mathrm{CL}}}-1\right)}{2A_{\mathrm{FVF}}}.
$$

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**复现含义**：先从目标 `K`、实测/仿真的 `A_CL` 与 FVF 增益估算 `CC`，再在电容离散码、残差极性和第二级负载下做瞬态/Monte Carlo 验证。论文没有给出 `K` 的唯一数值、完整器件尺寸和版图寄生，因此 Eq.(2) 不能单独生成可直接流片的电路。

### Fig.3：TI 架构、RA 与失调影响

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 总采样率 800MS/s，由两路各 400MS/s 交织得到；每路为 7-bit SAR1 → `32×` interstage gain / RA → 7-bit SAR2，含 1-bit inter-stage redundancy。7+7 个子级位数不等于 14-bit 输出；作者标称 13-bit。
- 原图画出两级 bias-free cascaded inverter-based RA（器件标号 M1–M18）及各级 CMFB；正文报告开环增益 43dB。此图足以确认宏观拓扑，不能补写 W/L、偏置电流或 transistor sizing。
- offset/yield 曲线与 p.279 文字明确是仿真：1σ input-referred offset 为 FVF 1.36mV、comparator 4.19mV、RA 1.68mV；作者称 FVF offset 影响小，而 comparator/RA offset 可明显降低 SQNR，因此 comparator 与 RA 做 power-on foreground offset calibration。
- FVF 输入参考噪声 272.6nV²、`CA` 采样噪声 207nV²，以及 FVF 在 PVT 下 THD>45dB，均为作者给出的设计/仿真结果。

## 2. 实测结果与测试口径

### Fig.4：频谱和速率/输入频率扫描

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

原图标注 65536-point FFT、数据 125× decimated。RDA ON/OFF 对照为：

| 条件 | RDA | SNDR | SFDR | 性质 |
|---|---|---:|---:|---|
| `fs=800MS/s, fin≈47MHz` | ON | 65.04dB | 81.65dB | 实测 |
| 同上 | OFF | 59.54dB | 73.49dB | 实测对照 |
| `fs=800MS/s, fin≈345MHz` | ON | 64.69dB | 76.78dB | 实测，接近 Nyquist |
| 同上 | OFF | 58.36dB | 73.90dB | 实测对照 |

图中另有 `fin≈47MHz` 下的采样速率扫描（约 200–840MS/s），以及 `fs=800MS/s` 下的输入频率扫描（47–490MHz）。正文说根据 autocorrelation-based skew detection 将时序失配通过片上 clock de-skew 减小；检测本身的片上/片外位置没有明确说明。

### Fig.5：线性、温度/电源及功耗

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- RDA ON 的实测 DNL：+0.565/−0.542LSB；INL：+2.66/−2.78LSB。OFF 曲线是对照，不应和 ON 指标混写。
- Fig.5 曲线覆盖 `VDD=0.95–1.05V` 与约 `−40…80°C`；作者报告温度和电源变化下 SNDR 变化约 2.6dB。图中的 PVT 曲线是测量图，不能与 Fig.1 的仿真 PVT 曲线混淆。
- 功耗饼图标注 ADC 11.44mW：clock 22%、stage1 20%、stage2 8%、reference 14%、RA 36%。正文给出 2.50+2.33+0.88+1.61+4.12=11.44mW。
- Fig.3 把 input buffer 标成 “For test purpose”；11.44mW 的正文分项没有单列该 buffer，所以**是否包含测试输入 buffer 未明确**。片外数字通道校准的能耗也不在所报芯片功耗中。

### Fig.6：标称指标和对比表

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

本文这一列报告：28nm、两通道、800MS/s、13bit、1V、Nyquist SNDR/SFDR 64.69/76.78dB、11.44mW、Walden FoM 10.20fJ/conv.-step、Schreier FoM 170.13dB、面积 0.037mm²。对比列来自不同工艺、速率、位数和 RA 架构，不能仅按 FoM 或 SNDR 排名。

## 3. 校准边界（分任务记录）

| 误差/任务 | 文中方法 | 位置与证据 | 当前边界 |
|---|---|---|---|
| 级间增益误差 ISGE | RDA 根据 residual polarity 调 `CC`，作者称无需额外 ISGE calibration | Fig.1–2、Eq.(1)–(2)，物理 p.279–280 | 内部环路的实现边沿、PVT收敛分布未给全 |
| Comparator / RA offset | power-on foreground offset calibration | Fig.3、物理 p.279 | FVF offset 的处理未描述成同一校准环 |
| 通道时偏 | autocorrelation-based skew detection；片上 clock de-skew | 物理 p.279、Fig.3 | skew 检测逻辑归属未明确 |
| 通道 offset / gain | 数字域校正 | 物理 p.279 | 明确为 off-chip；不属于片上 11.44mW 的校准能耗 |

## 4. 创新点、证据等级与限制

- **作者提出的机制**：用 RA 检测 residue 极性；FVF 根据 `CA` 的 residue 生成 `VRCP/VRCN`；八位 cancellation CDAC 按计数码更新。通过引用 Stage 2 attenuation capacitor，作者称不额外增加 RA 负载。
- **作者的仿真/架构主张**：等效 OL gain enhancement 25dB、ADC SQNR enhancement 20dB；8-bit `CC` 下 gain error≤2.3%、ADC SQNR≥75.5dB across PVT；这些不是 Fig.4–6 的硅上实测结果。
- **硅上测量支持**：Fig.4 的 RDA ON/OFF 频谱/动态指标；Fig.5 的 DNL/INL、供电/温度 SNDR 曲线；Fig.6 的面积、功耗与 FoM。
- **局限**：论文篇幅只有两页，未给完整开关级相位逻辑、器件尺寸、偏置、RDA跨 PVT 的码值分布、数字实现面积/功耗，也未说明测试 buffer 是否计入 11.44mW。现有证据不能直接还原完整版图或声称完成 Cadence 复现。

## 5. 建议复现顺序（尚未执行）

1. 用 MATLAB/Python 按 Eq.(1)–(2) 建理想电容/增益模型，扫 `CC`、`NCN`、`A_CL` 与 `A_FVF`，重现相邻码收敛条件。
2. 在 Virtuoso 单独验证两级 inverter-based RA、FVF、PD 输入极性判定与 `CC` 开关网络；检查 200ps 额外延迟、噪声、CMFB 稳定性及电容寄生。
3. 加入 7b+7b/1-bit overlap 两级 SAR behavioral model，验证 32× residue gain、后级噪声余量和满幅建立；再分别跑 foreground offset、clock de-skew 和片外 channel gain/offset 校正。
4. 用 `fs=800MS/s`、`fin≈47/345MHz`、65536点 FFT、125× decimation 对齐测量口径；分开记录 RDA ON/OFF 和片上/片外功耗。

上述是复现计划，不是已经运行的仿真或芯片结果。

## 6. 相关笔记与关系边界

- 结构卡：[[TI-SAR结构 025 2025 已核对核心图文]]
- 完整总表：[[TI025 A-SSCC 2025 Li 800MSps 13b 2路 TI-Pipeline-SAR#TI025|TI025]] · TI-ADC 论文总表：结构与指标
- **技术对照，不表示引用或继承**：[[TI-SAR结构 018 2026 核心图文]]、[[TI-SAR结构 023 2025 核心图文]]、[[TI-SAR结构 044 2018 已核对核心图文]]
- 原始图页和裁图 bbox：原图来源索引

> [!note]- 原始论文整页 300 dpi 渲染
> *（原文图未随公开版分发，请按图注中的图号查阅原论文）*
> *（原文图未随公开版分发，请按图注中的图号查阅原论文）*
