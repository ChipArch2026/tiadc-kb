---
type: paper
ti_id: TI030
status: 核心图文已读
created: 2026-11-09
updated: 2026-11-09
venue: JSSC
year: 2022
author: "Dong-Ryeol Oh; Min-Jae Seo; Seung-Tak Ryu"
architecture: "双通道 TI 两步 Flash；共享 C-DAC 采样保持；粗级 Flash + 细级 VTC/interpolation"
channels: 2
channel_scope: "完整两通道 time-interleaved ADC"
fs_gss: 3.0
resolution_bits: 7
process: "40 nm CMOS"
sndr_db: "39.94 dB @ 1.49 GHz; 38.77 dB @ 5.98 GHz"
sfdr_db: "55.78 dB @ 1.49 GHz; 51.56 dB @ 5.98 GHz"
power_mw: 6.8
power_scope: "0.9 V；包括 coarse/fine ADC、clock、C-DAC/reference、encoder/MUX 与 VTC 校准"

pdf_pages: "197–206"
evidence_level: 核心图文已读（非逐页全文精读）
tags: [paper, ti-adc, literature-review]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage_time"
primary_category: "采样与自举开关"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "CDAC与参考网络", "时间域VTC/TDC与时量化"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI030
---
# A 7-Bit Two-Step Flash ADC With Sample-and-Hold Sharing Technique

> [!success] 原 PDF 关键架构、校准/时序和测量图已渲染并目视核对；本文按物理 PDF 页码引用。这是核心图文级分析，不代表逐页全文或逐晶体管核验。

## 文献信息

- **TI 编号**：TI030
- **作者**：Dong-Ryeol Oh; Min-Jae Seo; Seung-Tak Ryu
- **刊物/年份**：JSSC / 2022
- **原 PDF**：（PDF 物理页 197–206）
- **架构**：双通道 TI 两步 Flash；共享 C-DAC 采样保持；粗级 Flash + 细级 VTC/interpolation
- **通道口径**：完整两通道 time-interleaved ADC
- **测量指标主记录**：SNDR 39.94 dB @ 1.49 GHz; 38.77 dB @ 5.98 GHz；SFDR 55.78 dB @ 1.49 GHz; 51.56 dB @ 5.98 GHz；功耗 6.8 mW
- **相关入口**：[[JSSC 2022 Oh 两步Flash与共享采样#TI030|逐篇总表]] · TI-ADC 论文总表：结构与指标 · [[00-从这里开始]]

## 结构与工作过程

Fig. 3（原 PDF p.199）展示共享采样：一个 C-DAC 先采样输入，供粗级转换；随后同一电容阵列切换到残差形成/细级转换。采样输入与参考共用同一电容路径，论文借此减少粗、细级之间的采样增益不匹配，并避免另一个细级 ADC 输入直接加载采样节点。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 4（p.200）显示两通道 time-interleaved 两步 Flash ADC：粗级为 2.5-bit Flash（6 个比较器），共享 C-DAC 为 19.2 fF（不含寄生）；细级为 5-bit reference-embedded Flash，包含 VTC 与 8× time-domain interpolation。Fig. 6（p.200）给出阶段时序。p.202 Fig. 10 另示出 VTC 与插值电路结构；器件级细节需以原图为准，不从系统方框图外推。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 校准和实测

论文采用顺序斜率匹配进行前台失调校准。VTC 自身零点由差分校准电流修正，插值零交叉偏差由尾电流调节；Fig. 13（p.203）显示由 C-DAC 产生的校准参考。校准后细级 DNL/INL 为 ±0.53/±0.47 LSB（Fig. 19，p.205）。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

| 测量条件 | 校准状态 | SNDR / SFDR | 证据 |
|---|---|---:|---|
| $f_s=3$ GS/s，$f_{in}=1.49$ GHz，81× decimation，8192-point FFT | offset 校准后 | 39.94 / 55.78 dB | Fig. 20，p.205 |
| $f_{in}=5.98$ GHz | skew 校正后 | 38.77 / 51.56 dB | Fig. 21，p.205 |

原始 ERBW 为 4.8 GHz，时偏调整后约 7 GHz。约 330 fs 的 skew 是在假设误差仅来自 skew 时由测量估计的值。作者明确说明 skew 检测在片外完成，由片上 DCDL 调节采样时刻；不能写成全片上自动检测。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 功耗、面积和可复现性

- 总功耗 6.8 mW @ 0.9 V；Fig. 22 / Table I（p.206）给出粗级 0.90 mW、细级 2.04 mW、时钟 1.47 mW、C-DAC+电阻串 0.95 mW、编码器+MUX 1.21 mW、VTC 校准 0.23 mW，分项总和包含在 6.8 mW 中。
- 总面积 0.03 mm² 包含偏置校准块；p.204 将主 ADC 核和 offset 校准块分别描述为约 0.015 mm²。
- Table I：7 bit、ENOB 6.34、FoM 28 fJ/conv-step、输入电容 28 fF。
- 复现时先按 Fig. 6 实现采样—粗量化—残差/细量化时序，再以共享电容模型检查寄生、参考切换和两级增益匹配；MATLAB 模型需分别模拟 offset calibration 与 skew DCDL，保持 skew 估计与片上执行器的边界。

## 证据与未决项

结构图为 Fig. 3–4 pp.199–200；VTC细节 Fig. 10 p.202；校准 Fig. 13 p.203；DNL/INL 与实测频谱 Fig. 19–22 pp.205–206、Table I p.206。所有页码为 PDF 物理页。本卡完成关键图文核对，不等于逐页全文精读。

## 关系与研究定位

本卡把原文明确的结构、可见图中信息和测量边界分别记录；没有证据表明该工作是库中其他设计的直接技术继承，因此不新增 `derived_from` 关系。可通过 TI-ADC 论文总表：结构与指标 与其他架构按指标条件对照。
