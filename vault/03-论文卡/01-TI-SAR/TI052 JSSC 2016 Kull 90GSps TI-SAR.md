---
type: paper
status: 核心图文已读
review_stage: two_distinct_prototypes_original_figures_checked
created: 2026-11-04
updated: 2026-11-04
venue: JSSC
year: 2016
author: 'Lukas Kull; Jan Pliva; Thomas Toifl; Martin Schmatz; Pier Andrea Francese; Christian Menolfi; Matthias Brändli; Marcel Kossel; Thomas Morf; Toke Meyer Andersen; Yusuf Leblebici'

pdf_page: '1; 4-11'
architecture: 'two silicon prototypes: 32-way 6b and 64-way 8b inline-demux asynchronous TI-SAR'
channels: '32 / 64'
sampling_modes_gss: [36,90]
fs_gss: 90
resolution_bits: '6 / 8'
process: '32 nm CMOS SOI'
sndr_db: 33.0
sndr_36_db: 31.6
power_mw: 667
power_36_mw: 110
power_scope: '90GS/s: 64way8b 667mW with VDI=VDA=1.2V, fin19.9GHz; 36GS/s: 32way6b 110mW with VDI1.0V VDA0.9V, fin18.1GHz. Two different chips'
tags: [paper, ti-sar, core-reviewed, inline-demux]
aliases: ["TI-SAR 052 2016 核心图文文献卡", "TI-SAR 052 补录文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "输入缓冲与宽带接口", "交织时钟与时偏调节", "比较器与异步SAR"]
mismatch_focus: ["timing_skew", "bandwidth_mismatch"]
paper_id: TI052
---
# Kull 2016｜Implementation of Low-Power 6–8 b 30–90 GS/s Time-Interleaved ADCs With Optimized Input Bandwidth

> [!info] 证据及论文版本
> JSSC 2016 原始 PDF（13页），本轮实际视觉查看 **PDF p.4–5、7–11**，包括 Fig.7/8 带宽模型、Fig.10–13 电路时序、Fig.15–20 实测与 Table III；全文其他章节部分核对原生文本，但不能等同逐图全文精读。原图系向本地文件渲染，没有修改原 PDF。

## 1. 两颗芯片必须分别记录

| 维度 | 32-way / 6-bit 原型 | 64-way / 8-bit 原型 |
|---|---:|---:|
| 工艺 | 32 nm CMOS SOI | 32 nm CMOS SOI |
| 采样率（此组实测） | 36 GS/s | 90 GS/s |
| 输入频率（Table III high） | 18.1 GHz | 19.9 GHz |
| SNDR @ high fin | **31.6 dB** | **33.0 dB** |
| SNDR @ low fin | 32.6 dB | 36.0 dB |
| interleaver VDI / SAR VDA | **1.0 / 0.9 V** | **1.2 / 1.2 V** |
| 差分输入 Vpp | **0.60 Vpp-diff** | **0.80 Vpp-diff** |
| 功耗 | **110 mW** | **667 mW** |
| 芯片面积 | **0.048 mm²** | **0.45 mm²** |
| 3dB 模拟输入带宽（Table III） | >20 GHz | >20 GHz |

表内 SNDR 与功耗以原始 **Table III（PDF p.11、印刷 p.646）**为准，分别对应两颗物理芯片的条件，不能把 90 GS/s 速度与 6-bit 110mW 组合成不存在的结果。其它模式 30/42GS/s 和 70/80/100GS/s 有独立 voltage 与 FoM，见原表；100GS/s 曲线数据未执行 skew 校准（Fig.15 图注）。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 2. 为什么是 inline-demux 而不是直接全通道采样

- **Fig.4–8，PDF p.4–5**：模型比较 direct sampling 与 inline demux 的 input resistance、switch Ron、parasitic gate cap、input BW 和 hold time。Fig.7–8 是**模型与仿真/设计扫描**，不能冒称测量出的 input BW 曲线；模型中取 Ri 25Ω、Cs 32fF、fT 300GHz 是分析假设，不等于两芯片均实测固定元件值。
- **Fig.10–11，PDF p.7**：64-way/8b 使用 4 sampling slices，对应 **4/2 × 4 inline-demux**，32-way/6b 用 2 sampling slices，对应 **2/1 × 4**。初段 NMOS **M1** 后接一组 **M2 1:4 demux**，交叉补偿 **M2x** 降低 hold feedthrough；采样电容 **Cs** 由 ressmp 复位，**M3/M4** source follower buffer，**M5** 再送子 ADC，**M5x** 抵消再级 feedthrough。
- **Fig.11 时序**：endemux 提前于 csmp 上沿导通，在 csmp 下降沿之后才关闭；采样前将 ressmp 拉起清除上次残留，enADC 触发异步 SAR 转换。时钟占空比与时序由 hold-time 预算决定，不能简单把全部 64 路放到无缓冲电容上。

**Fig.11：interleaver 及 M1/M2/M2x/M3-M5x 的连接、时序**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 3. 两个 alternating comparator 的异步 SAR

- **Fig.12，PDF p.8 / 印刷 p.643**：两比较器轮流判决；comparator 1 做第一 bit，comparator 2 做第二 bit 时前一个复位，使比较器 reset 不进入每轮 critical path。作者称速度约提升 **30%**，属于架构设计论证，不可直接解释成该芯片硅后两模式对照实测。
- SAR 内部由异步 decision detector 控制，避免固定 bit-cycle 中决策已结束仍浪费等待时长。
- **Fig.13（p.8）**：set-and-up/down CDAC 控制 common-mode，包含 fractional reference 减小 DAC 面积。**8-bit** 64-way 子ADC有 **一个额外 redundancy cycle** 加快 MSB 建立；**6-bit** 32-way 设计**没有 redundancy**。不同 bit 数、不同时钟路径、不同供电，不能把 6b/8b 原型参数做等结构 A/B。
- 此外作者用单独的 clocked reference buffer + R–3R ladder 为各 SAR 供参考。以上原始电路在 [[TI052 alternating comparator与set-up-down SAR]] 单独建卡。

**Fig.12/13 原始 PDF p.8**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 4. 测量、校准边界、时钟抖动

- **Fig.14–17、Table III，PDF p.9–11**：90GS/s 8b total power **667mW**，clock path 8%、interleaver 17%、sub-ADC 75%；36GS/s 6b total **110mW**，interleaver 30%、sub-ADC 70%。是各自芯片在指定供电/速率下的分类；没有依据将两者合成统一功耗曲线。
- **Fig.17（PDF p.10）**：两芯片有 harmonic、offset、gain/skew/bandwidth mismatch spurs，正文估计 SFDR 在约41–43dB范围，**未给一个与所有工况匹配的单一 SFDR 值**，总表 SFDR 留为待条件匹配。
- **校准见 PDF p.10 正文**：各设定在每个 supply/fs 条件下做**启动时校准**；gain 依 2.1GHz single-tone 片上调节，skew 以 19.9GHz 输入调整，**interchannel offset 则从 2.1GHz 数据片外扣除**。同一子 ADC 内的**比较器 offset 是片上 background calibration**。因此不能称所有交织失配均片上自动后台收敛。
- **Fig.18–20（p.10）** 的 channel bandwidth/offset mismatch 由输入频率变化及 sine fit 数据**估计**，不是直接的片上可读电容值。采样时钟 jitter 仿真 **30–50fs**（clock path）；基于两种数据统计方法的 **60fs 为含测试设备的估算**（Fig.21、p.11），不应互换为硅后独立片内 jitter。

**Fig.15/16 速度与输入频率扫描（p.9）**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**Fig.17 原始芯片频谱（p.10）**
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 5. 核心局部电路、设计复现和开放问题

- [[TI-SAR结构 052 2016 已核对核心图文]] 为两原型总结构；[[TI052 inline-demux采样与feedthrough补偿]] 为可复用的高速模拟采样 front end；[[TI052 alternating comparator与set-up-down SAR]] 为异步多比较器量化后端。
- 与 [[TI043 16路直接采样与feedthrough补偿]] 作 front-end 方法对照：两者都重视 kickback/feedthrough，但 **direct source-follower/sample 与 inline demux buffer 的 node motion 和时序不同**。这仅是技术对照，不是已证实演化。
- 仿真复现需分开 32/64 通道的 clock phases、Cs/settling/hold time、supply split、SAR redundancy、外部参数提取接口；本文图文核对还没有在 Virtuoso 中还原。
- [[TI052 JSSC 2016 Kull 90GSps TI-SAR#TI052|TI052]] · 原图来源索引
