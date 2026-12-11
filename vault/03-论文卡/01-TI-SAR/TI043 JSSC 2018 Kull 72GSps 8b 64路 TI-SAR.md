---
type: paper
status: 核心图文已读
review_stage: selected_original_pdf_visual_review_not_full_read
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2018
author: "Lukas Kull; Danny Luu; Christian Menolfi; Matthias Brändli; Pier Andrea Francese; Thomas Morf; Marcel Kossel; Alessandro Cevrero; Ilter Ozkaya; Thomas Toifl"

pdf_page: "1-7 (关键图 2-7)"
architecture: "16-way direct sampling, each drives 4 of 64 asynchronous 8-bit SAR ADCs"
fs_gss: 72
resolution_bits: 8
channels: 64
process: "14 nm FinFET"
sndr_db: 30.4
sfdr_db: 44.1
power_mw: 235
power_scope: "ADC interleaver + SAR array at 72 GS/s: 77 + 158 mW; 48GS/s 97mW; voltage and input swing differ between points"
tags: [paper, ti-sar, core-reviewed, high-speed-sampling, timing-skew]
aliases: ["TI-SAR 043 2018 核心图文文献卡", "TI-SAR 043 2018 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "交织时钟与时偏调节", "比较器与异步SAR"]
mismatch_focus: ["timing_skew"]
paper_id: TI043
---
# Kull et al., JSSC 2018｜A 24–72-GS/s 8-b Time-Interleaved SAR ADC With 2.0–3.3-pJ/Conversion

> [!info] 来源与阅读等级
> 已由本次会话实际渲染、目视核验原始 JSSC PDF **p.2–7**（Fig.1–16 中关键架构、电路、时钟、测量图和 Table I）；p.1 题名/摘要、正文按原始 PDF 可检索文字辅助。**核心图文已读，不代表每个 MOS 规格、模型或全文公式都复现**。原文印刷页 p.3508–3514；以下“PDF p.”均是该独立 PDF 的页号（1-based）。

## 1. 16 路直接采样 / 64 路异步 SAR 的层级关系

**Fig.1，PDF p.2 / 印刷 p.3509**：外部 ADC 输入经过终端/ESD，进入 16 路并行 sampler，输出接 64 个 8-bit SAR；总共有 512 个数字输出位进入能存 **16384 samples** 的 shift-register memory。这个 16384 是**芯片上的采集存储深度**，不是某次 FFT 自动满足的样本条件，也不是 16384 路 SAR。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.2，PDF p.2**：16 个 sampler 使用短脉冲时钟 `ck16`，每个 sampler 的电压经过 buffer/source follower 提供给 4 个不同相位 `ck64` 的 SAR 子 ADC。即 **16×4=64**，不是 64 份采样开关直接并接在外部输入。每相 `ck16` 约 **1/8 duty cycle**，精确的采样沿为下降沿。

**Fig.3–5，PDF p.2–3**：作者比较 direct sampling 与 inline demux 的输入带宽/保持时间，采用前者以优化高频损失。这是作者模型与设计权衡，不能把 Fig.4–5 的曲线标成芯片实测带宽。

## 2. 原始 transistor-level sampler 与接口

**Fig.6，PDF p.3 / 印刷 p.3510**：差分 `V_IP/V_IN` 经 NMOS `M1/M2` 采到 `Cs1/Cs2`；`M3/M4` 是 feedthrough compensation 路径，抵消输入切换时对保持节点的注入；后接含 `M6–M9` 的源跟随驱动，使低输入共模转为 SAR 比较器适用的共模。图中还标出与另一相 `ck16<14>` 相联的 `M5`，具体跨相静态功能不能仅凭这一张图归纳为自举开关。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**重要边界**：Fig.6 的主采样开关 `M1/M2` 不是作者 Fig.9 讨论的 SAR CDAC 输入处 bootstrapped switch；后者是 **source follower → SAR CDAC** 的二次采样开关。两级不能当作同一 bootstrap。

## 3. 低抖动时钟与 offset/gain/skew 边界

**Fig.7，PDF p.4 / 印刷 p.3511**：四相时钟通过 pass-gate 挑选采样短脉冲，`ck16int` 节点装 5-bit 二进制加权 `Cskew`（1×/2×/4×/8×/16×），经过两个强反相器恢复边沿。作者正文称 **10–20 fs 调节步进**，这是电路设计参数，不是从相噪仪直接测量的 jitter。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.8–10，PDF p.4–5**：`ck64` 子时钟驱动各异步 SAR，内部各 bit 由**独立比较器**驱动，共 8 个 comparator；Fig.9 可见逐比较器依次触发与 `Cal & Reset Logic`，在每次转换末尾可触发 comparator switched-capacitor offset 校准（见正文 p.5）。八比较器结构移除了复位时间对连续位周期的串联限制，但会增加 comparator 负载和面积，CDAC 的寄生也需要额外考虑。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 每路 SAR 有本地 reference DAC 和独立 super-source-follower reference buffer，减少各路 CDAC 切换互扰（正文 PDF p.5）。
- **转换器级 comparator offset 校准**存在片上逻辑与开关电容调节；**interleaver 的 gain、skew、bandwidth mismatch** 由片上可调器件执行修正，但**求取校准最优设置的算法在片外运行、启动阶段用正弦输入校准**（PDF p.6 测量章节）。因此不是完整片上背景 skew 自适应。
- **CDAC 切换**：前 4 bit 全差分，后续部分位单端切换，并通过分数参考电压减小单位电容数量（PDF p.4）；原图的全部数字电平还需逐状态表复核。

## 4. 实测指标：必须按输入频率/供电/采样率配对

**Fig.13，PDF p.6 / Table I，PDF p.7（作者测量）**：

| 工作条件 | 48 GS/s | 72 GS/s |
|---|---:|---:|
| Interleaver / SAR supply (Table I) | 0.75 / 0.65 V | 0.9 / 0.8 V |
| 差分输入幅度 (Table I) | 0.5 V | 0.65 V |
| 低输入频率 SNDR | 40.9 dB | 39.3 dB |
| 高频输入 | 24.1 GHz | 36.1 GHz |
| 对应高频 SNDR | 34.4 dB | 30.4 dB |
| 实测功耗 | **97 mW** | **235 mW** |
| 单次转换能量 | 约 2.0 pJ | 约 3.3 pJ |
| 3-dB 模拟带宽 | 20 GHz | 21 GHz |

> [!warning] 不同图表的标称差异
> Table I 对 72GS/s 列出的 differential input range 为 **0.65 V**；Fig.13 对 68–72GHz 扫描区标记 `V_in,ppd=0.6V`。表列与 sweep 注记并不相同，不能直接合并成单个无条件的全幅定义。

**PDF p.6 正文**：72GS/s 总功耗 235mW 可分为 interleaver **77mW@0.9V** 与 SAR array **158mW@0.8V**；48GS/s 优化供电后总 97mW。这是 ADC 的前端与 SAR 阵列的功耗，不自动等同于串行 I/O、外部仪器、存储读出系统的全部功耗。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.15，PDF p.7 / 印刷 p.3514**：两个频谱都在 72GS/s 测得。低输入端：SNR40.36、SNDR**39.30**、SFDR**46.67**、ENOB6.24；近 Nyquist：SNR30.79、SNDR**30.51**、SFDR**44.12**、ENOB4.77。Table I 的 30.4dB 是汇总/近似值，不必强行同值。此处 SFDR 的输入点不能与 48GS/s 的 SNDR 配对。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **带宽不能混淆**：PDF p.6 正文中 72GS/s 的 **9-dB bandwidth≈36GHz**，而 Table I 列出的 **3-dB bandwidth≈21GHz**；二者是不同衰减准则。
- **版图**：Fig.12，PDF p.6 的 ADC 尺寸 250μm×590μm（约 0.1475mm²，面积为尺寸推算，不把粗算值冒充表格独立测量）。
- **非测量**：Fig.4–5 配置比较是模型/仿真；Fig.13–16、Table I 为作者的芯片测量/报告。恢复频带与输入损失的近 Nyquist 机制不可从一个频谱唯一反推出 skew 和 jitter 占比。

## 5. 应用于 TI-SAR 研究的启发和待办

- 对高速 20–40GHz 输入，**输入 sampler / buffer / SAR 二级采样之间的共模接口、开关寄生和 clock edge shape** 是独立于 SAR radix 的限制因素。
- 八 comparator 取消单 comparator reset，适合速度优先而非极低功耗/极小面积；其中校准时隙和 comparator 多路输入没有与其它论文自动对应。
- 尚未完成 Fig.6 每个 MOS 的 W/L、Fig.9 全部模拟时序、远端 reference/sampler 的 post-layout 仿真；没有调用 Virtuoso OA 或自动网表。

[[TI-SAR结构 043 2018 已核对核心图文]] · 原图来源索引 · [[TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR#TI043|TI043]]

## 已拆解的电路模块

- [[TI043 16路直接采样与feedthrough补偿]]：输入采样网络、寄生馈通补偿；原 PDF Fig.6。
- [[TI043 5bit电容式时偏微调]]：电容式时偏调节；原 PDF Fig.7。
- 对照 [[TI047 7GHz R2R-RC时偏调节器]] 时，仅对比方法，不主张直接论文演化。
- 统一入口：[[按电路功能查原始论文]]。
