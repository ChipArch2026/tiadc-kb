---
review_stage: "verified_selected_original_pdf_architecture_calibration_and_measurement_pages"
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-09
venue: "JSSC"
year: 2011
author: "Kostas Doris; Erwin Janssen; Claudio Nani; Athon Zanikopoulos; Gerard van der Weide"

pdf_page: "原PDF物理 p.3 Fig.3；p.9 Fig.13–14；p.10 Fig.15–18及功耗说明；原图已直接查看"
architecture: "4x T/H feeding 4 QADC x 16 current-steering nonbinary SAR; 4 redundant units per QADC; startup DAC-weight and analog offset/gain calibration"
fs_gss: 2.6
resolution_bits: 10
channels: 64
sndr_db: 48.5
power_mw: 480
process: "65 nm CMOS"
power_scope: "480mW at 2.6GS/s includes 36mW calibration logic; T/H/clock 1.3V, interface buffer/DAC 1.6V, SAR/calibration 1.2V; excludes LVDS-like output buffers and external V/I references."
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 067 2011 核心图文文献卡", "TI-SAR 067 2011 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "CDAC与参考网络"
calib_mode: "foreground"
research_group: "其他高校与工业界"
circuit_modules: ["CDAC与参考网络"]
mismatch_focus: ["gain_mismatch", "offset_mismatch"]
paper_id: TI067
---
# A 480 mW 2.6 GS/s 10b Time-Interleaved ADC With 48.5 dB SNDR up to Nyquist in 65 nm CMOS

> [!info] 阅读范围
> 已直接查看原 PDF p.3 Fig.3、p.9 Fig.13–14、p.10 Fig.15–18及测量/功耗说明；属于关键图文分析，不等于全文逐晶体管精读。

## 架构：四个采样保持级联四组 SAR

四个 650 MHz T/H 分别驱动四个 Quarter ADC（QADC）；每个 QADC 含 16 个 10-bit current-steering nonbinary SAR 单元，共 64 个物理单元。每组 16 个中有 12 个满足 2.6 GS/s 交织所需，其余 4 个提供冗余，可预选或随机排序。每个 SAR 输出需 12 个 650 MHz 周期：1 个重采样、11 个量化周期（Fig.3，PDF p.3）。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

T/H 与 SAR 分成两个域，四个 T/H 减少输入与采样时钟互连；每个 T/H 通过 feedforward-feedback multiplexed open-loop buffer interface 驱动一个 QADC。数据合并器同步四路输出。原文称这种分段接口只让互连的一部分直接连接 T/H，降低前端负载并减弱对开环 buffer 线性的要求（Fig.3，PDF p.3）。

## DAC 与校准路径

主 DAC 用非二进制加权电流源（Fig.13，PDF p.9）。启动校准先通过 SAR 测量电流源权重，数字逻辑把 nonbinary decision 映射为 binary 输出，修正 DAC 非线性。通道 offset/gain 另由两路校准 DAC 在模拟域修正；这些校准 DAC 使用外部电压参考并在芯片内缓冲（Fig.14，PDF p.9）。因此不能把整套校准简化成“仅数字位权校准”或“后台校准”。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 测量、指标与功耗

- 论文 headline 报告 Nyquist SNDR 48.5 dB；Fig.17 的 92 MHz、1.4 Vpp-diff 输入，校准前后 SNDR 从 32.4 dB 升到 52.8 dB（PDF p.10）。测量输出为克服分析仪数据速率限制在芯片内部抽取 5 倍；完整采样频谱会折叠到 1/5 Nyquist，不能把图中频率轴当作未抽取的原始频谱。
- Fig.18 的 1.25 GHz 输入显示 offset spur −75.4 dBFS，最强 timing-skew spur 约 −54 dBFS（PDF p.10）。通道间 timing-skew spread 约 400 fs rms 是作者由测量数据估出的离散程度，不是校准器分辨率。
- 总功耗 480 mW @ 2.6 GS/s；包含 36 mW 校准逻辑。接口 buffer/DAC 使用 1.6 V，T/H 与时钟使用 1.3 V，SAR 与校准逻辑使用 1.2 V；排除 LVDS-like 输出 buffer 和外部电压/电流参考（PDF p.10）。这不是完整 DOCSIS 接收机的全部功耗。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 复现检查点

1. 分别建立 2.6 GHz 输入/采样链、四相 650 MHz T/H 及每组 16 路 SAR 的时序模型。
2. 在 behavioral model 中实现 nonbinary current DAC、每组 4 路可重排冗余单元和数字码映射；把 startup calibration 的权重测量与 offset/gain 的模拟校准 DAC 分开。
3. 对比 92 MHz 校准前后 SNDR，并按论文测量抽取方式重建观测频谱；同时单独检查 1.25 GHz 的 offset/skew spur。
4. 功耗按三个电压域和排除项分项核算；不可把 480 mW 与全接收机 SoC 功耗混为一项。

晶体管尺寸、校准DAC码宽外的完整控制算法以及提取后的时序余量未由本批关键页完整确认，需回到原文与工艺设计环境继续核验。

[[TI-SAR结构 067 2011 已核对核心图文]] · [[TI067 JSSC 2011 Doris 2.6GSps 10b 64路 TI-SAR#TI067|TI067]] · 原图来源索引

