---
type: paper
status: 核心图文已读
review_stage: selected_original_pdf_visual_review_not_full_read
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2017
author: "Yohan Frans; Jaewook Shin; Lei Zhou; Parag Upadhyaya; Jay Im; Vassili Kireev; Mohamed Elzeftawi; Hiva Hedayati; Toan Pham; Santiago Asuncion; Chris Borrelli; Geoff Zhang; Hongtao Zhang; Ken Chang"

pdf_page: "1;4-8 (key figures 4-8)"
architecture: "4x7GHz front-end S/H × 8x875MHz asynchronous SAR; 32 channels; PAM4 ADC-based RX"
fs_gss: 28
resolution_bits: 8
channels: 32
process: "16 nm FinFET"
sndr_db: 31.5
sfdr_db: 39.1
power_mw: 280
power_scope: "280mW ADC including ADC clocks (Table I); 550mW full TX/RX/PLL per lane, excludes on-chip configurable DSP"
tags: [paper, ti-sar, core-reviewed, pam4, wireline, clock-skew]
aliases: ["TI-SAR 047 2017 核心图文文献卡", "TI-SAR 047 2017 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "输入缓冲与宽带接口", "交织时钟与时偏调节", "FFE/DFE与接收均衡"]
mismatch_focus: ["timing_skew", "bandwidth_mismatch"]
paper_id: TI047
---
# Frans et al., JSSC 2017｜A 56-Gb/s PAM4 Wireline Transceiver Using a 32-Way Time-Interleaved SAR ADC

> [!info] 证据等级与原始文件
> 本轮直接查看原始 JSSC PDF 第 **4–8 页**，具体为 Fig.10–16、Fig.19、Table I 和原文 measurement paragraphs；第 1 页用于核实题名/作者/摘要。这是 **ADC 关键结构与芯片指标的图文核查**，不是将整篇 wireline transceiver 每张图都精读、也不是 Virtuoso 复现。原论文印刷页码在 p.1101–1110。

## 1. 为什么接收机要采用 4×8 的两级交织

- **系统**：56 Gb/s PAM4 → ADC 每符号转换 28 GSample/s；16nm FinFET，8-bit nominal ADC，diff input full scale **600 mVpp**（PDF p.4 正文）。模拟 RX 中两级 CTLE（每级 DC gain 约 0 dB，最高约 +7 dB peaking 于 14 GHz）在 ADC 之前；**独立 ADC 实测时旁路 CTLE**，不应把 CTLE 频响叠加到 Fig.19 的 ADC SNDR。
- **Fig.10，PDF p.4 / 印刷 p.1104**：第一级四相 **7 GHz** S/H，每两个相位共享一个输入 buffer，`CLK7G_0` 和 `CLK7G_2`（以及 1/3）非重叠，防止 charge sharing；第二级每相分出 8 路 **875 MHz** 子 ADC：4×8=32。
- **Fig.13–14，PDF p.4–5**：7GHz 脉冲约 40% duty，后级 `CLK875M` 脉冲约 3UI 宽，转换可用约 29UI；**两个级间采样沿的对齐**对防止前一保持样本混入后一组关键。32 相最终重定时至 875MHz 并写入 64kb capture memory。

**Fig.10 交织连接：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.14 7GHz→875MHz clocks：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 2. 采样时偏可调电路：真实拓扑及证据类别

- **Fig.11，PDF p.4**：7GHz 时钟 skew correction 用两级反相器及中间 RC delay；8-bit 代码控制的 **R-2R DAC** 输出 `Vctrl`，调整 NMOS `M1` 对电容 `C1=60 fF` 的充放电电流；由于 R-2R 输出电阻约 4 kΩ，接旁路 `C2=3 pF` 抑制噪声耦合（尺寸来自 PDF p.5 文字）。
- **Fig.12，PDF p.4（仿真）**：考虑 mismatch 后可调范围约 ±3.7 ps；不考虑 mismatch 为约 ±5.5 ps；步长设计目标 **小于 100 fs**，且 Fig.12 明确是 PVT **simulation**，不能标为硅后校准精度实测。
- **Fig.14，PDF p.5**：skew 修正后分支，一路给四相 7GHz 前端 S/H，一路经 ÷8 和脉宽生成驱动后级 32 SAR；不是在 32 个小 SAR 独立盲目调整 32 条模拟输入的时偏。
- **校准地点**：PDF p.5 称用 PAM4 pseudorandom sequence 做可用于 live data 的 gain/offset/skew 校准；**PDF p.8 测量章节明确说明片外 FPGA 周期性读取 64kb buffer 并执行 ADC calibration、CDR 与 equalization adaptation**，再把系数写到片上 DSP。不能把这份芯片验证的校准参数求解称作完全片上背景自适应。

**Fig.11 裁图：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 3. 875MHz SAR / comparator：与 8bit 决策的关系

- **Fig.15，PDF p.5 / 印刷 p.1105**：8-bit asynchronous SAR，采用差分 top-plate sampling 和 **7-bit effective CDAC**，共有 127 个电容单位，约 `Cu≈0.4 fF`；缩减电容数的解释在 PDF p.6 正文，**7-bit CDAC 绝不等价于 7-bit 输出**。一颗 comparator + SAR Logic + Retimer，与 TI043 的每路 8 comparator 完全不同。
- **Fig.16，PDF p.6 / 印刷 p.1106**：比较器是 **preamp + StrongArm latch**；preamp reset 清除前一 bit 的 memory/overdrive 影响，dummy NMOS 输入输出耦合用于减小 kickback；先启动 preamp 再启 latch 以保留建立时间。作者给 `τ≈4 ps` 对应 <1e−15 metastability error 的设计目标，是**基于假设的设计/估算值**，并非单独测试的硅后失败率。
- 片上可编程 `Vref` 提供 32 个 CDAC 的参考，必须确保低阻抗以抑制多路 DAC 同时翻转的电源/参考扰动（PDF p.6–7）。

**Fig.15 SAR：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.16 Comparator：**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 4. ADC-only 硅片测量：不能混合 CTLE 和系统 BER

**Fig.19，PDF p.7 / 印刷 p.1107（硅片实测）**：作者使用第二条 RX lane，**CTLE bypassed**，先用 PAM4 PRBS31 数据做校准，之后切换为差分正弦输入测 FFT；这是**独立 ADC 性能**而非 CTLE+ADC / equalized receive performance。

| 对应原图 | 低频输入 | 接近 Nyquist |
|---|---:|---:|
| fin / fs | 181.5 MHz / 28 GS/s | 13.999 GHz / 28 GS/s |
| SNDR | **40.9 dB** | **31.5 dB** |
| SFDR | **49.8 dB** | **39.1 dB** |
| ENOB（Fig.19 图内） | **6.5 bit** | **4.9 bit** |

> [!warning] 原文 ENOB 6.3 vs 6.5 的差异
> PDF p.7 Fig.19 **低频图内明确写 6.5bit**，PDF p.8 **Table I 也写 6.5@0.18GHz**，但同页正文的 measurement paragraph 却写 **“6.3 at 180 MHz”**。这是一处原文内部不同表述；本卡以 Fig./Table 的 6.5 对应 Fig.19 40.9dB、同时保留正文 6.3，不擅自改掉作者字句。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Table I，PDF p.8 / 印刷 p.1108（实测与口径）**：

- **ADC 280 mW（including ADC clocks）**；该数不等于整个 RX 或 TX+RX，也不能再单独加上同一口径内的 ADC clocks。
- RX **370 mW**，TX **140 mW**，shared PLL/clock distribution/bias **40 mW**，合计完整 transceiver lane **550 mW**，**不含片上 configurable DSP**，也不是包含全部测试仪器的 wall power。
- 56Gb/s 链路在 14GHz 损耗 **31dB**、额外 3.5mVrms crosstalk 约束下报告 BER <1e−8；**该 BER 是完整 TX+channel+CTLE/AGC+ADC+DSP 的链路性能**，不能推断为 ADC 单独 BER/ENOB。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 5. 可复用到 TI-SAR 电路库的关键知识

1. **两级时钟非重叠**：共享 buffer 的 7GHz 抽样相位要避免 overlap，而 S/H ↔ SAR 的 sampling edge alignment 影响混叠/失真；时钟“1/4×1/8”不是任意相位复制。
2. **分开时偏硬件与系数求解**：Fig.11/12 的硬件可调范围是仿真；测量时系数需 FPGA 参与，不能只看 Fig.19 FFT 就宣称自运行背景算法已硬件闭环。
3. **8-bit SAR 的模拟面积**：7-bit CDAC + top-plate sampling，单 comparator 带 preamp / StrongArm，可与 TI043 八 comparator 结构作功能对照，但不得写成演化关系。

未重新测出模拟噪声、SAR capacitor mismatch、PVT 全角落 clock alignment，也没有自动生成 Virtuoso 网表或测试载板。

[[TI-SAR结构 047 2017 已核对核心图文]] · 原图来源索引 · [[TI047 JSSC 2017 Frans 28GSps 8b 32路 TI-SAR#TI047|TI047]]

## 已拆解的电路模块

- [[TI047 7GHz R2R-RC时偏调节器]]：R2R-DAC 控制 RC 延迟及交织时钟调节；原 PDF Fig.11。
- [[TI047 preamp与StrongArm比较器]]：高速前置放大与动态比较器；原 PDF Fig.16。
- 对照 [[TI043 5bit电容式时偏微调]] 时仅表示两种时偏机制的技术比较，而非直接引用/继承。
- 统一入口：[[按电路功能查原始论文]]。
