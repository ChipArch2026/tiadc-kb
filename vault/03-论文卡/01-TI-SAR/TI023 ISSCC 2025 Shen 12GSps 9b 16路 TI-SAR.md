---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "ISSCC"
year: 2025
author: "Junhua Shen; Wei-Hung Chen; Efram Burlingame; Stephen Weinreich; Michael Elliott; Stuart McCracken; Jack Kenney; Janet Brunsilius; Anil Korkmaz; Enrique Alvarez Fontecilla; Nevena Rakuljic; Ushma Mehta; Ben Sullivan; Jeremy Scuteri; Bac Binh Luu; Mitchell Nichols; Dara Martin; Richard Sullivan; Daniel DeBolt; Ron Kapusta"

pdf_page: 621
architecture: "16× time-interleaved SAR ADC"
fs_gss: 12.0
process: "16 nm FinFET"
power_scope: "含输入缓冲、参考缓冲、时钟稳压和数字校准/重建；见文内功耗说明。"
tags: [paper, ti-sar, core-reviewed]
channels: 16
sndr_db: 48.1
sfdr_db: 60.8
power_mw: 160
resolution_bits: 9
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织"]
mismatch_focus: ["timing_skew"]
paper_id: TI023
---
# 24.8 A 12GS/s 9b 16× Time-Interleaved SAR ADC in 16nm FinFET

> [!info] 阅读范围
> 已基于本地ISSCC原PDF直接目视核对PDF p.622（印刷p.443）的Fig.24.8.1–6，并为系统架构、参考/开关、反馈路径和测量表裁出局部原图。仍未逐式核验全文或复现器件级实现。

- **作者**：Junhua Shen; Wei-Hung Chen; Efram Burlingame; Stephen Weinreich; Michael Elliott; Stuart McCracken; Jack Kenney; Janet Brunsilius; Anil Korkmaz; Enrique Alvarez Fontecilla; Nevena Rakuljic; Ushma Mehta; Ben Sullivan; Jeremy Scuteri; Bac Binh Luu; Mitchell Nichols; Dara Martin; Richard Sullivan; Daniel DeBolt; Ron Kapusta
- **年份／来源**：2025 / ISSCC
- **结构／通道**：16× time-interleaved SAR ADC / 16
- **采样率／位数／工艺**：12 GS/s / 9 bit (title; abstract omits bit resolution) / 16 nm FinFET
- **SNDR／SFDR／功耗**：48.1 dB / 60.8 dB / 160 mW
- **输入条件／范围**：5.337 GHz，65536 点 FFT；SFDR 为 near-Nyquist 表值
- **功耗口径与备注**：含输入缓冲、参考缓冲、时钟稳压和数字校准/重建；见文内功耗说明。
- **原文**：PDF 第 621 页。

## 摘要定位证据

PDF p.621摘要：12GS/s、16× TI SAR，5.3GHz输入SNDR 48.1dB，功耗160mW，16nm FinFET。题名标9b，但摘要段未写分辨率，故9b标注为题名信息而非摘要测量值。

## 结构入库与后续

[[TI-SAR结构 023 2025 核心图文]] · [[TI023 ISSCC 2025 Shen 12GSps 9b 16路 TI-SAR#TI023|总表 TI023]]。已核查核心图文；其他图表和完整校准条件仍需继续复核。


## 原始 PDF 关键页面

**PDF 第 622 页（整页，含 Fig. 24.8.1–6 的部分或全部）**

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*


## Luna 图文阅读记录

# TI023 图文核验：16× 12 GS/s SAR ADC

## 文献信息

- **题名：** *A 12GS/s 9b 16× Time-Interleaved SAR ADC in 16nm FinFET*
- **来源：** ISSCC 2025 Digest, Paper 24.8
- **原始 PDF：** 
- **核验范围：** PDF 本地页 621–623；架构、SAR 位单元和测量图集中在本地页 622（文内印刷页 443）。摘要/正文在本地页 621（印刷页 442），die micrograph 在本地页 623。

## 结论概述

这是一个 16 路、12 GS/s、9-bit 的 time-interleaved SAR ADC；每路 sub-ADC 以 750 MS/s 工作。文中将速度、参考完整性和 SAR 决策反馈延迟作为主要实现问题。图中可见共用连续时间输入缓冲器驱动 16 个由不同相位控制的 SAR 通道，数字端做 calibration、reconstruction 和 correction。每个 DAC bit 使用本地 reservoir capacitor；ULVT bit switch 的关断泄漏由栅极节点耦合控制缓解。论文报告 5.337 GHz 输入、12 GS/s 时的 65,536-point FFT，并在 near-Nyquist 条件下给出 48.1 dB SNDR、60.8 dB SFDR。160 mW 是整块 ADC macro 报告功耗，包含输入缓冲、参考缓冲、时钟 regulator、数字校准与重建等，不是仅 SAR slice 的功耗。

## 图像检查记录

### Fig. 24.8.1 — ADC 顶层和简化 sub-ADC（PDF p.622，印刷 p.443）

**实际可见：** 左上方共用 CT input buffer 将 `Vin` 扇出到 SAR ADC 0、1…15；采样相位标为 φ0…φ15，时钟发生器/分配器在输入侧。参考缓冲器生成 `Vref` 并送入各 SAR 单元。每个子 ADC 的数字输出进入对应的 reconstruction and correction 方框，旁边标有 digital calibrations。下方简化单元图显示 `φin` 驱动采样开关、DAC 和 SAR logic；DAC 输出进入 comparator，comparator decision 经 SAR logic 返回 DAC 控制，且有 DAC timer 方框跟踪 DAC settling。示意 DAC 标有冗余权重位置（如 `b0r2`、`b0r1`、`b4r`）。

**机制解释：** 图直接支持“共享输入缓冲 + 16 相位交织 SAR + 数字校正”的层级结构。输入采样相位与转换循环相连；DAC timer 属于子 ADC 内的转换控制路径。图未提供缓冲器晶体管级电路，也没有完整展示数字重建/校准算法，不能从框图推断其具体滤波或权重更新规则。


### Fig. 24.8.2 — 每 bit 一只 reservoir capacitor（PDF p.622，印刷 p.443）

**实际可见：** 局部电路标有 `Cres,i`、`Cbi`、`qsa`、`qshort,i`、`bni`、`bpi` 及 `Vrefn/Vrefp`。`Cres,i` 位于本 bit 的两条参考支路之间；bit switches 把储能/参考节点接到 bit capacitor 与 comparator input 网络。旁边 stack-up 明确标出 switches 在 M1/active、reservoir cap 在 M2/M3、bit caps/routes 在 M4+。

**机制解释：** 论文正文说明 reservoir 在 tracking 阶段补充电荷，在 bit trial 阶段为本地 DAC bit 提供参考，降低远端参考网络和长互连对 settling 的影响。正文给出的最小 reservoir-to-bit capacitor ratio 为 3:1，DAC 达到要求 settling 精度约需 20 ps。该图展示的是局部 bit 单元与层叠关系，不代表整颗 ADC 的全局版图。


### Fig. 24.8.3 — ULVT bit switch 与 Vg 泄漏控制（PDF p.622，印刷 p.443）

**实际可见：** 该图标为半电路示意：`C_i` 接在 `DACout` 与 bit switching node 之间；`bni/bpi` 作为切换器件连接到 `Vrefn/Vrefp`；`Cres,i` 跨接参考端。左边的 inverter 输出 `Vg`，带 `Cc` 和 tri-state 控制；右边画出由 SVT/ULVT 器件构成的驱动器。下方时序同时画出 `dec_i`、`Vg` 和 `go_bi-1`。

**机制解释：** 正文明确称转换时 `bni` 与 `bpi` 一开一关，ULVT 用来加快切换但关断器件会漏电。比较器决定传到开关栅极后，低有效 `go_bi-1` 使驱动 inverter 三态；其下降沿经小耦合电容 `Cc` 向 `Vg` 耦合约 100 mV，使关断开关进入更深的关断状态。正文称 `Cc` 远小于 `Vg` 节点既有寄生，因此对信号延迟影响较小；异步运行下该 boosted `Vg` 约需保持 1 ns。这里的约 100 mV 与 1 ns 是正文给出的机制参数，不是从图上读数。


### Fig. 24.8.4 — 直接 decision feedback（PDF p.622，印刷 p.443）

**实际可见：** 图的左侧为 conventional 路径：decision 先逐级锁存，再反馈到 DAC；右侧为 proposed 路径：decision 通过开关直接送回 DAC，另有 latch 恢复和保持节点逻辑电平。下方时序对比了 decision、enable 和 DAC feedback 的相对延迟。

**机制解释：** 作者称，直接反馈把 decision 从 comparator 到 DAC 的关键路径缩短；节点隔离后 latch 再维持状态，避免 comparator reset 破坏已提交的 DAC bit。正文给出的 post-layout simulation 结果是每次 decision 约节省 10 ps。图为路径/时序示意，没有显示所有门级实现和 PVT 分布。

### Fig. 24.8.5 — FFT 与 SNDR/SNR/SFDR 对输入频率（PDF p.622，印刷 p.443）

**实际可见：** 上图横轴为 0–6 GHz、纵轴为 magnitude [dB]；caption 指明 5.337 GHz 输入、12 GS/s，图中另标 65,536-point FFT、HD2、HD3 及 interleaving spurs。下图横轴 `Fin [GHz]`，图例分别是 SFDR、SNR、SNDR。实际查看的放大图中 SFDR 曲线高于 SNDR/SNR 曲线；未据图像像素估读单个点值。

**测量条件/数值：** 摘要给出 5.3 GHz 输入 SNDR 48.1 dB。正文称 SNDR 随输入频率仅由低频 49.3 dB 降到高频 48.1 dB；二、三次谐波限制 SFDR，且受测试板输入网络影响并随输入频率变化。Figure 24.8.6 的比较表给出 near `Fs/2` 时 48.1/60.8 dB（SNDR/SFDR）。文中未在这些图注/段落交代窗口函数或是否 coherent sampling。


### Fig. 24.8.6 / 24.8.7 — 比较表与 die micrograph（PDF p.622–623）

**Table/Fig. 24.8.6 可见数值：** 本文列为 12 GHz sample rate、TI factor 16、sub-ADC 750 MHz、9 bit、1.8/0.8 V、160 mW、0.25 mm²、near `Fs/2` SNDR/SFDR 48.1/60.8 dB、FoM-S 153.8 dB、16 nm 工艺。不同文章测试条件并不统一，表中只用于作者的横向比较，不等同同一测试平台 A/B。

**Fig. 24.8.7：** p.623 渲染图能看到标注过的 die micrograph，横纵尺寸标尺各为 500 μm；图中划分了 input buffer、reference buffer、clock generation、sub-ADC 区域、decoupling capacitors、digital 区域。此图没有给出每个区块的实测功耗。

**功耗边界：** 正文给 ADC 报告值 160 mW，其中 input buffer 约 15 mW，digital（含 calibration）约 40 mW。功耗数还包含 on-chip clock supply regulator、1.8-V reference buffer 和 1.8-V input buffer。芯片使用 1.8 V / 0.8 V 两个标准供电域；没有给出其余模拟区块的独立拆分值。不得把 160 mW称作 SAR comparator/DAC 的单独功耗。


## 作者主张、图上证据与限制

- **作者主张：** 每 bit 本地 reservoir、ULVT leakage reduction、直接 decision feedback 和背景 bit-weight/交织误差校准组合起来支持 12 GS/s、接近 50 dB 的高频 SNDR。
- **图上可确认：** 16 路结构、数字校正链、每 bit 的本地电容/开关关系、ULVT 位开关驱动示意、比较器 decision 到 DAC 的两种反馈路径；FFT 及性能曲线上的频率、图例和谱线类别。
- **由文字而非图独立验证：** 20 ps DAC settling、3:1 最小电容比、约100mV gate coupling、约10ps decision-path saving、V/T 与供电变化范围及分项功耗。
- **未确认：** 测量信号源/窗口细节、逐路失配校正系数或收敛过程、所有供电域电流拆分、实际芯片中每一类 `qsa/qshort` 开关的时序细节。

