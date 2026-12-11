---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2023
author: "Mingtao Zhan; Lu Jie; Yi Zhong; Nan Sun"

pdf_page: 290
architecture: "Pipelined and time-interleaved SAR hybrid ADC"
fs_gss: 1.0
process: "28 nm CMOS"
power_scope: "ADC core 6.9 mW；参考缓冲另 3.7 mW；合计 10.6 mW。"
tags: [paper, ti-sar, core-reviewed]
sndr_db: 62.5
sfdr_db: 80.5
power_mw: 10.6
resolution_bits: 12
venue_group: "JSSC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "清华_孙楠_揭路"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["dac_or_interstage_nonlinearity"]
paper_id: TI028
---
# A 10-mW 10-ENoB 1-GS/s Ring-Amp-Based Pipelined TI-SAR ADC With Split MDAC and Switched Reference Decoupling Capacitor

> [!info] 阅读范围
> 已由 Luna 渲染并视觉检查关键原图与测量图；以下记录是核心图文阅读，不代表每个器件、所有公式均已核验。

- **作者**：Mingtao Zhan; Lu Jie; Yi Zhong; Nan Sun
- **年份／来源**：2023 / JSSC
- **结构／通道**：Pipelined and time-interleaved SAR hybrid ADC / 4（后端）
- **采样率／位数／工艺**：1 GS/s / 12 bit (abstract); title says 10-ENoB / 28 nm CMOS
- **SNDR／SFDR／功耗**：62.5 dB / 80.5 dB / 10.6 mW
- **输入条件／范围**：499.6 MHz，131072 点 FFT，5 倍抽取
- **功耗口径与备注**：ADC core 6.9 mW；参考缓冲另 3.7 mW；合计 10.6 mW。
- **原文**：PDF 第 290 页。

## 摘要定位证据

PDF p.290摘要：12-bit 1-GS/s pipelined/TI-SAR hybrid，28nm CMOS；Nyquist输入SNDR 62.5dB；总功耗（含参考缓冲）10.6mW。题名称10-mW/10-ENoB；摘要给出10.6mW和12-bit，且未给ENoB，保留标称12-bit并在此标注题名差异。

## 结构入库与后续

[[TI-SAR结构 028 2023 核心图文]] · [[TI028 JSSC 2023 Zhan 1GSps 12b TI-Pipeline-SAR#TI028|总表 TI028]]。已核查核心图文；其他图表和完整校准条件仍需继续复核。


## 原始 PDF 关键页面

**PDF 第 295 页（整页，含 Fig. 14、19 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**PDF 第 296 页（整页，含 Fig. 14、19 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*


## Luna 图文阅读记录

# TI028 图文阅读草稿：Ring-amp pipelined TI-SAR ADC

> 状态：已对原 PDF 指定页面进行高分辨率渲染，并用图像查看工具逐页核对。此文件是独立草稿，不代表全文精读。

## 文献信息

- 题名：A 10-mW 10-ENoB 1-GS/s Ring-Amp-Based Pipelined TI-SAR ADC With Split MDAC and Switched Reference Decoupling Capacitor
- 作者：Mingtao Zhan、Lu Jie、Yi Zhong、Nan Sun
- 来源：IEEE Journal of Solid-State Circuits, vol. 58, no. 12, Dec. 2023, pp. 3576–3584；DOI: 10.1109/JSSC.2023.3307435
- 
- 摘要给出的实现：28 nm CMOS，12-bit 1 GS/s；62.5 dB SNDR（Nyquist）；10.6 mW 总功耗（含 reference buffer）。题名的“10-ENoB”是 ENOB 主张，不能当作标称量化位数替代摘要的 12 bit。

## 一句话概括

这是一个前端 3-bit flash 判决与 3-bit ring-amp MDAC、后接四路交织 10-bit SAR 的混合 pipeline/TI-SAR。MDAC 采用 P/N 分割的 split-capacitor 输入来提高低电压下 ring-amp 速度与 PVT 稳健性；reference buffer 输出的 20-pF 去耦电容只在放大后段接回，以兼顾参考 settling 与高频 PSRR。测量的 6.9 mW 是 ADC core；另有 3.7 mW reference buffer，合计 10.6 mW。

## 原图核验记录

### Fig. 1 — 混合架构对照（PDF p.291，印刷 p.3577）

- **实际可见事实：**(a) 先例画出 2.5-bit MDAC、OTA、×4 增益和 8-bit SAR bank；(b) 本文图示为 3-bit MDAC、ring-amp、×8 增益和 10-bit SAR bank。图中有明确箭头/连接从 VIN 经 MDAC/放大器至多个 SAR。该图是架构对照示意，不足以单独确定各通道采样时序。
- **机制（结合正文）：**增益 8 的残差交给 backend SAR；backend TI 用于功耗和复杂度折衷，作者称该 hybrid architecture 避免 interleaving sampling skew。
- **边界：**图 1 是简化架构示意。通道数和时序细节应以 Fig. 14 为准。

### Fig. 4–6 — split MDAC 与输入对（PDF p.292，印刷 p.3578）

- **实际可见事实：**Fig. 4(a) 画既有 A1 complementary input；Fig. 4(b) 将 NMOS/PMOS 输入偏置分开；Fig. 4(c) 两组 Monte Carlo 直方图对比 w/o / w/ input split 的 phase margin 与 PSRR。后者的分布明显更集中。Fig. 5(a) 可见 split CDAC 分别产生 BP1、BN1 偏置到 A1 输入；Fig. 5(b) 将 MDAC 分成 P-part、N-part，并显示两路虚地 Vrp/Vrn 进入 ring-amp。Fig. 6 是归一化 gm 比值随温度仿真曲线，不是实测曲线。
- **机制：**正文说明拆分 first-stage CDAC 以分别偏置互补输入对，扩大低电压/慢角的过驱动余量、提高速度；P/N 两路必须匹配。作者称温度范围内输入对 gm 比值变化小于 5%；该数字来自仿真。
- **未确认：**图页不足以独立确认晶体管版图寄生或每个开关的非理想导通顺序；不据示意图推断这些细节。

### Fig. 7–9 — replica bias 与完整 ring-amp（PDF p.293，印刷 p.3579）

- **实际可见事实：**Fig. 7(a)/(b) 对比旧 A1 CMFB 与本文 replica-bias CMFB，(c) 比较 −40 °C / 125 °C 下输出 common-mode 和 gain 的 Monte Carlo 分布；Fig. 8 画完整 ring-amp：A1、split DAC 输入、A2/A3 输出级及采样/放大相位电容；Fig. 9 对比旧与新 ring-amp 的闭环阶跃响应。
- **机制：**正文描述采样相位 φS 采样 VCM 与 VB 到 CCM，放大相位 φA 经 CCM 将输出共模反馈给 M1；replica bias 帮助稳定 A1 输出共模。作者说无需 ring-amp bias tuning，只需后台 interstage-gain calibration 补偿有限开环增益（标称 50 dB）。
- **边界：**图中仿真角落和 Monte Carlo 分布只支持设计鲁棒性论证，不是 silicon 的 PVT 测量证据。

### Fig. 10–13 — switched reference de-cap（PDF p.294，印刷 p.3580）

- **实际可见事实：**Fig. 10(a) 无去耦电容，(b) 常接 20-pF CDEC，(c) 由 φR 控制开关的 switched CDEC。Fig. 12 的 VREF transient 曲线显示 switched CDEC 初始下陷较大，但恢复较快；放大后再接上 CDEC。Fig. 11 中常接电容使高频 PSRR 曲线更低（改善），但会牺牲恢复速度。Fig. 13(a) 仿真、(b) 实测频谱比较 switched CDEC 与无 CDEC，(c) 对比 THD 与 reference-buffer power。
- **机制：**正文称 ring-amp slewing 初期 CDEC 开关断开，让 buffer 快速供给主要电荷；延时 td 后接回 CDEC 吸收余下电荷、稳定 VREF。作者称 20-pF CDEC 在 3 GHz 可增加约 10 dB PSRR；测得 450-MHz reference-supply interference 下的混频 spur 约降低 6 dB。图 13(a) 的仿真干扰为 450 MHz、25 mVpp；正文没有把 25 mVpp 明确作为实测设置，故不把它写成实测条件。
- **边界：**图 13(c) 的 THD 对 reference buffer power 曲线不等于 ADC 总功耗对功率的 sweep；两者不要混为一谈。

### Fig. 14–17 — ADC 系统时序与 backend SAR（PDF p.295–296，印刷 p.3581–3582）

- **实际可见事实：**Fig. 14 的系统图显示 VIN buffer、flash、MDAC、四路 SAR bank、Gain/OS calibration 与输出合并；时序块区分 φS/φA 及后级 SAR 异步转换。正文称输入 0.5 Vpp full-swing，使用 1-V reference；MDAC interstage gain 为 8，backend 为 10-bit SAR。Fig. 17 显示 backend SAR 的采样电容、比较器、锁存/逻辑与 CDAC 开关控制。
- **机制：**3-bit flash 结果控制 MDAC sampling capacitors；ring-amp 放大残差，后端四路 SAR 交织。reset 下一路 SAR sampling cap 可给 ring-amp 更多 settling 时间。正文称 flash comparator 采用三阶段动态比较器，post-layout 模拟的 aperture 可达 10 ps；因此作者认为细心布局下 MDAC skew calibration 到 Nyquist 不需要。
- **边界：**Fig. 14 的时钟简图不能替代实际版图时钟树；该文结论针对其设计和测量，不应泛化为 pipeline TI-SAR 一般都无 skew。

### Fig. 19–22 / Table I — 测量（PDF p.296–297，印刷 p.3582–3583）

- **Fig. 19 实测频谱：**图上标注 Fs = 1 GS/s、20.5-MHz 输入 SNDR = 63.5 dB、SFDR = 84.5 dB；499.6-MHz 输入 SNDR = 62.5 dB、SFDR = 80.5 dB。caption 说明 131,072 点并 decimated by 5；正文称两输入为 1-Vpp differential。摘要用 62.5 dB SNDR 描述 Nyquist 结果。
- **Fig. 20：**输入频率 sweep 显示 first Nyquist zone 的 SNDR 高于 62 dB；这是读图/作者文字范围描述，未从曲线估读每一个点。
- **Fig. 21：**供电和温度 sweep。正文称不重新校准 interstage gain 时，±50 mV（5%）供电变化引起 SNDR 变化在 0.5 dB 内；进行 gain calibration 后，10% supply variation、超过 80 °C 的温度变化范围内可维持 >62 dB SNDR（受测试设备范围限制）。
- **Fig. 22 / Table I（PDF p.297，印刷 p.3583）：**图中扫采样率及按比例缩放 ring-amp/reference-buffer bias 的 SNDR、功耗；正文称 nominal bias 下最高可到 1.3 GS/s，SNDR 降幅在 1 dB 内。Table I 将本设计列为 28 nm、1 V、0.016 mm²、1 GS/s、12 bit、1 Vpp、SNDR 62.5 dB / SFDR 80.5 dB @ Nyquist；reference decap 44 pF。表格把 6.9 mW core 与 10.6 mW（含 reference buffer）分列。
- **功耗边界：**1 GS/s、1-V core supply 下 ADC core 6.9 mW：ring-amp 2.7、flash/SAR comparators 1.3、digital 1.9、clock generation + input clock buffer 1.0 mW。reference buffer 另耗 3.7 mW（1.2 V）；总功耗含该 buffer 为 10.6 mW。core 面积 0.016 mm²。FoM 171.1 dB / Walden 6.3 fJ/step 是不含 reference buffer；含 buffer 为 169.2 dB / 9.7 fJ/step。
- **校准状态：**backend offset mismatch 用数字域长期平均校准；interstage gain errors 用不同 gain 参数校准；MDAC capacitor weights 是一次 foreground calibration 并在测量中固定。不要把该数据说成“所有校准均后台”。

## 未确认与可复现性边界

- 摘要称 Nyquist SNDR 62.5 dB；Fig. 19 给出 499.6 MHz 下 SFDR 80.5 dB。两者测试点相近但不完全相同。
- 作者报告 10-ENoB，但当前核对的测量页没有独立 ENOB 计算设置（FFT 窗、截取点数/校正方式以外的细节）；不从 SNDR 反算 ENOB。
- switched de-cap 的实测 spur 抑制不能证明所有供电噪声频率/幅度均改善相同。
- 可复现还需完整测试时钟/输入幅度定义、温度供电 sweep 的具体稳定时间、interstage-gain calibration 参数与 Fig. 22 的 scaled-bias 明细。
