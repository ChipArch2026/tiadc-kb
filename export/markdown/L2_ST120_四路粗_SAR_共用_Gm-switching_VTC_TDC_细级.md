---
card_id: "ST120"
layer: "L2"
card_type: "structure_card"
title: "四路粗 SAR 共用 Gm-switching VTC/TDC 细级"
paper_id: "TI020"
arch_family: "ti_sar"
signal_domain: "voltage_time"
venue_group: "A-SSCC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "时间域VTC/TDC与时量化"
source: "tiadc-kb 0.9.0-preview.1"
---

# 四路粗 SAR 共用 Gm-switching VTC/TDC 细级

> [!info] 原图核验
> 原 PDF 合订本物理 pp. 222–223（印刷 pp. 195–196），正文与 Fig. 1–6 已直接渲染、逐图目视检查。以下把论文陈述、图中可见连接和工程推断分开。

## 架构与时序 — Fig. 2

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **论文陈述**：四路粗 SAR，每路 5-bit；单一共享细级由 VTC 与 Flash TDC 构成，完成后续 5-bit 细量化；0.7-bit redundancy 用于容纳 coarse-to-fine 权重误差。
- **图中可见**：四条粗 SAR 路径各有采样前端、DAC、比较器与 SAR logic；各路残差进入共享 VTC，之后经 Flash TDC、thermometer-code DFF、T2B encoder 和 alignment DFF 合成输出。
- **时序标注**：单通道周期约 3248 ps（308 MHz），共享细级时隙约 812 ps（1.23 GHz）。这是 Fig. 2 的架构标注；不把它当作某个独立测量结果。
- **编码口径**：块图为 10-bit 数字输出；Fig. 6 对 resolution 报 9.3 bit，两者分别记录。

## Gm-switching 细级电路 — Fig. 3

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**原文陈述**：通道选择直接作用于差分输入对；通过源/漏开关选择通道。未选通输入对在漏端和源端均接地，以隔离并阻止 coarse conversion 期间的 back-coupling。四组可编程 4-bit capacitor banks 用于输入对失配的前台校准。

**图中可见**：重复的通道输入支路带 `sw` / `rst` 控制，共接 `vip_drain` / `vin_drain`；共享节点挂接 C-bank，并输出 `Tp` / `Tn`。时序图依次画出 VTC reset、VTC+TDC 转换和 TM2B 编码；带 pipelined readout 时，编码/读出可与下一轮 VTC+TDC conversion 部分重叠。

**不要过度外推**：原图未提供器件尺寸、完整开关晶体管级连接参数、C-bank 取值、VTC slope、TDC 延迟/分辨率或版图寄生，不能由示意图推导这些数值。

## 校准、指标与边界

- 粗 SAR 的 offset/gain mismatch 求值在片外；VTC offset 为一次片上校准。没有证据将它们称为持续后台校准。
- 1.2312 GS/s、0.9 V、1.6 Vpp differential input；615.524 MHz 时 SNDR/SFDR=52.61/60.58 dB，输出谱抽取 513×；4.14 mW，面积 0.0176 mm²。
- Fig. 5 DNL +0.48/−0.47 LSB、INL +0.88/−0.68 LSB；Fig. 6 Walden FoM 9.6 fJ/conversion-step。
- 约 9% VTC 细级延迟缩短、约 10% 流水读出延迟缩短及组合约 19% 转换速度/吞吐提升均是作者仿真结果，不是硅上测得的速度提升。
- 完整频谱、供电/采样率扫描、功耗拆分和证据页见 TI020 A-SSCC 2026 Hou 1.23GSps 4路 TI-SAR。

## 复现检查点

1. 行为模型显式分开四路 coarse SAR mismatch 与共享 fine-stage error，并实现 0.7-bit redundancy；以 1.2312 GS/s、76.724/615.524 MHz、513×抽取建立可比测试。
2. 晶体管级验证 input-pair 选通和未选支路源/漏隔离、reset-to-conversion、VTC/TDC capture 与 TM2B readout；再比较流水读出开/关时序和功耗。
3. 校准分为片外 coarse SAR offset/gain 求值与一次片上 VTC offset correction；不要将作者后仿真的延迟百分比当成已复现指标。
4. 电容值、VTC/TDC 增益与延迟、版图寄生和详细校准步骤仍需自行设计/仿真；记录为实现假设，不补成论文事实。

## 结构导航与原论文

- **原论文**：TI020 A-SSCC 2026 Hou 1.23GSps 4路 TI-SAR；**总表**：TI020
- **功能分类**：时间域VTC/TDC与时量化、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：—
- **相似方案（仅检索对照，不表示引用/演化）**：TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 081 2026 已核对核心图文、两级线性化可配置 V2T 缓冲
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
