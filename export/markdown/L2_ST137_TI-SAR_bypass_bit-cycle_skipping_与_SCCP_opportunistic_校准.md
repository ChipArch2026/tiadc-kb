---
card_id: "ST137"
layer: "L2"
card_type: "structure_card"
title: "TI-SAR bypass bit-cycle skipping 与 SCCP opportunistic 校准"
paper_id: "TI037"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "比较器与异步SAR"
source: "tiadc-kb 0.9.0-preview.1"
---

# TI-SAR bypass bit-cycle skipping 与 SCCP opportunistic 校准

> [!info] 原文位置
> TI037 JSSC 2020 Fan 2.4GSps 10b 8路 TI-SAR，JSSC accepted paper；合订 PDF 第 153 页 Fig.3、157 页 Fig.9/10、159 页 Fig.13、160 页 Fig.17–20；本轮已实际直接查看原图。

## 原图一：电容重组构造 bypass window

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- Fig.3 根据 redundant CDAC 的窗口选择跳过部分位决策；转换提前结束时产生校准空档，不是整个 SAR 刻意降采样。

## 原图二：8 路 ADC 的整体时钟和输出

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- Fig.9 8 路交织、local reservoir、两套比较器、retimer 与输出 MUX/decimation。图没有支持把输出 49× 抽取当作 ADC 实际采样率降低。

## 原图三：比较器校准电路

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- Fig.13 内 coarse/fine SCCP 用自适应步长更新比较器 offset，机会来自 bypass 的可变 conversion length，属于片上局部自适应校准。
- **不能混淆**：PDF p.160 明确 interchannel offset/gain/skew 校准是在片外求参，skew 由片内 DCDE 可调延迟执行最终修正。

## 测量与边界

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **原文 Fig.17 p.160**：832.29MHz、抽取49×；校准前 SNDR46.46/SFDR52.83 dB，校准后 SNDR51.61/SFDR65.99dB；作者用正弦拟合片外调整 interchannel mismatch。
- 整芯片 2.4GS/s、10bit、28nm FDSOI、0.9V、9.8mW；本地 reservoir 和时钟均在芯片功耗内；SCCP comparator 校准额外能耗不可当总功耗。
- **Nyquist** SNDR49.02dB 与 Fig.17 832.29MHz 的 SNDR51.61dB 为不同工作点。Fig.5/6 校准步长仿真不得写成多芯片实测。

## 未完成复现

尚未进行晶体管级 sizes、reference droop 与 DAC settling 联合 Spectre 验证；未运行 Virtuoso 自动网表。结构关系保持未证实，不按年份画继承箭头。

TI037 JSSC 2020 Fan 2.4GSps 10b 8路 TI-SAR · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：TI037 JSSC 2020 Fan 2.4GSps 10b 8路 TI-SAR；**总表**：TI037
- **功能分类**：比较器与异步SAR、数字校准与失配修正、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文、TI-SAR结构 043 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
