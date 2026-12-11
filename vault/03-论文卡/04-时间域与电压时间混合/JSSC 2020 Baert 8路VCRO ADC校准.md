---
type: paper
ti_id: TI036
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2020
author: "Maarten Baert; Wim Dehaene"
architecture: "8 路交织 VCO/VCRO 时间域 ADC；片上数字非线性校正和时偏调整"
channels: 8
channel_scope: "8 路完整 TI ADC，每通道 625 MS/s"
fs_gss: 5.0
enob_bits: 7.2
process: "28 nm CMOS"
sndr_db: "46.7 dB peak; 45.2 dB @ Nyquist (2.5 GHz)"
sfdr_db: "60.3 dB peak; 57.1 dB @ Nyquist (2.5 GHz)"
power_mw: 22.7
power_scope: "包括模拟、数字校准、时钟管理和共模偏置；分项见正文"

pdf_pages: "147–156"
evidence_level: 核心图文已读（非逐页全文精读）
tags: [paper, ti-adc, literature-review]
venue_group: "JSSC"
arch_family: "time_domain_adc"
signal_domain: "time"
primary_category: "时间域VTC/TDC与时量化"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "交织时钟与时偏调节", "时间域VTC/TDC与时量化", "数字校准与失配修正"]
mismatch_focus: ["timing_skew"]
paper_id: TI036
---
# A 5-GS/s 7.2-ENOB Time-Interleaved VCO-Based ADC Achieving 30.5 fJ/cs

> [!success] 原 PDF 关键架构、校准/时序和测量图已渲染并目视核对；本文按物理 PDF 页码引用。这是核心图文级分析，不代表逐页全文或逐晶体管核验。

## 文献信息

- **TI 编号**：TI036
- **作者**：Maarten Baert; Wim Dehaene
- **刊物/年份**：JSSC / 2020
- **原 PDF**：（PDF 物理页 147–156）
- **架构**：8 路交织 VCO/VCRO 时间域 ADC；片上数字非线性校正和时偏调整
- **通道口径**：8 路完整 TI ADC，每通道 625 MS/s
- **测量指标主记录**：SNDR 46.7 dB peak; 45.2 dB @ Nyquist (2.5 GHz)；SFDR 60.3 dB peak; 57.1 dB @ Nyquist (2.5 GHz)；功耗 22.7 mW
- **相关入口**：[[JSSC 2020 Baert 8路VCRO ADC校准#TI036|逐篇总表]] · TI-ADC 论文总表：结构与指标 · [[00-从这里开始]]

## 架构与 VCRO 核心

Fig. 4（原 PDF p.149）给出单通道与 8 路交织：每通道 625 MS/s，合计 5 GS/s。通道包含 bootstrapped sampling、pseudo-differential VCRO、counter、sampling flip-flops、decoder 与数字校准逻辑。题名给出 7.2-ENOB；本次核验没有确认一个可与其等同的标称输出位数，因此只记 ENOB，不将其改写成“7-bit”或“8-bit”。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 5（p.150）为 VCRO feed-forward cross-coupling 结构；Fig. 6 显示共享 tail transistor。作者讨论共享尾电流对转换平衡及电源敏感性的作用。Fig. 11（p.151）显示异步 8-bit ripple counter：四个 divide-by-four 级联块，并用 asynchronous double sampling 可靠采样 VCO/counter 状态。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 数字校准流程

Fig. 21（p.154）为片上校正结构：32 段 piecewise-linear inverse-VCO LUT。初始曲线拟合使用满量程 5-MHz 正弦，采集未校正输出，再由数值优化逐通道生成多项式逆映射并装载 LUT；片上数字逻辑负责非线性、offset 与 gain 修正。温度/电压变化后需要重跑校准。该方案的系数优化/训练与片上实时校正要区分。

第二阶段以满量程 2.4-GHz tone 校正通道时偏：可调延迟线反复调整各通道，使 100-MHz 相位与理想值一致。原文描述是校准过程，不应仅凭“数字”一词改写成持续后台适应。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 测量与功耗

| 条件 | 校准前 | 校准后 | 证据 |
|---|---:|---:|---|
| 满量程 400 MHz 单音 | SNDR/SFDR 24.37/24.55 dB | 46.42/64.25 dB | Fig. 25，p.155 |
| 1.7/1.8 GHz 双音，各 −6 dBFS | SFDR 33.10 dB | 69.05 dB | Fig. 26，p.155 |
| $f_s=5$ GS/s，Nyquist $f_{in}=2.5$ GHz | — | 45.2/57.1 dB | Fig. 27、Table I，pp.156 |
| Peak | — | SNDR/SFDR 46.7/60.3 dB | Fig. 27，p.156 |

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

总功耗 22.7 mW，包括 analog 8.24 mW、digital 7.05 mW、clock 6.92 mW、common-mode bias 0.52 mW；片上数字校准约 2.7 mW，已包含在 digital 项内。面积 0.023 mm²；电源为 analog 1.0 V、digital/clock 0.85 V。Table I 的 Walden FoM 为 30.5 fJ/conv-step。

## 复现路线与证据范围

1. 先建立 VCRO 频率/相位对输入的非线性行为模型，并加入 8 路偏置与采样时刻差异。
2. 按 Fig. 21 实现 32 段分段线性逆 LUT；把训练数据采集/系数拟合放在 host MATLAB，再把定点 LUT 校正放在每路数字链路。
3. 分别复现 5-MHz 非线性校正和 2.4-GHz 时偏校正，比较 Fig. 25–27 的 before/after 指标。论文未提供可直接复用的版图、完整 LUT 系数和 PVT 训练数据，仍需自行建立。

架构 Fig. 4 p.149；VCRO Fig. 5–6 p.150；计数器 Fig. 11 p.151；校准 Fig. 21 p.154；谱图 Fig. 25–26 p.155；性能 Fig. 27 与 Table I p.156。页码为 PDF 物理页。本卡是核心图文级分析，非逐页全文精读。

## 关系与研究定位

本卡把原文明确的结构、可见图中信息和测量边界分别记录；没有证据表明该工作是库中其他设计的直接技术继承，因此不新增 `derived_from` 关系。可通过 TI-ADC 论文总表：结构与指标 与其他架构按指标条件对照。
