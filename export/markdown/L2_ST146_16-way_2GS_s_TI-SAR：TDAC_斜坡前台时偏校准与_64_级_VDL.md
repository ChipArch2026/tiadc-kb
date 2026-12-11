---
card_id: "ST146"
layer: "L2"
card_type: "structure_card"
title: "16-way 2GS/s TI-SAR：TDAC 斜坡前台时偏校准与 64 级 VDL"
paper_id: "TI046"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "交织时钟与时偏调节"
source: "tiadc-kb 0.9.0-preview.1"
---

# 16-way 2GS/s TI-SAR：TDAC 斜坡前台时偏校准与 64 级 VDL

> [!info] 证据来源
> TI046 JSSC 2017 Miki 2GSps 8b 16路 TI-SAR；原 PDF p.3 Fig.4–6、p.4 Fig.7–8、p.5 Fig.9、p.7 Fig.13–17、p.8 Fig.18/Table I。实际视觉核验选定原图，非全部器件级复现。

## 系统与时序

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- TDAC 从 CLKS 产生模拟 RC 斜坡测试信号，注入点在输入缓冲器前，目的是让时偏估计包含共同输入路径的实际延迟。
- 通过 tREF 将测试斜坡移动到最大斜率窗口，16 路 t1…t16 细调采样沿，使读数接近中位数。动态调整的是采样时钟，不是纯数字频域补偿。
- 64 级 VDL 的 nominal 400 fs/step、±12.5 ps 是作者电路与 mismatch 仿真值。子结构：TI046 TDAC斜坡与64级电容VDL时偏校准。

## 子 ADC 与测量

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- Fig.9 split CDAC、6 fF 单位电容，固定底板的 16C/32C MSB 是缩小 0.4 Vpp 输入 swing 下的设计；不声称整个 ADC 的任意电容都取 6 fF。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- Fig.13 近 Nyquist 校准前 SNDR28.47/SFDR39.11 dB，后 39.38/55.13 dB；Fig.14/15 另外给出了频率、PVT 扫描。Fig.8 VDL 变化是仿真。

## 功耗边界

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 54.2 mW 是 **整 ADC**：input buffer30.2 + analog14.7 + reference5.7 + digital3.6 mW；输入缓冲供电2.5 V，不能把标称1.1 V 套在整个系统。Table I 报 ADC 0.54mm²，校准区域0.0082mm²。
- 以 50ms 帧运行时 <0.1% 的 calibration average power overhead 是特定 radar duty cycle 下的作者结论。

## 对照与未验证

- 和 TI-SAR结构 037 2020 已核对核心图文 比较：本论文利用系统 idle period 做**前台 skew**，后者利用 bypass bit-cycle 做**比较器 offset** 的机会校准。不同误差对象和触发窗口，不能合并为同一 LMS 算法。
- 尚无晶体管尺寸、Clock-VDL 后仿寄生、RTL 实现，禁止将图级阅读误认成电路已复现。

总表 TI046 · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：TI046 JSSC 2017 Miki 2GSps 8b 16路 TI-SAR；**总表**：TI046
- **功能分类**：交织时钟与时偏调节、数字校准与失配修正、TI-ADC整机与交织组织
- **同篇论文其他结构卡**：TI046 TDAC斜坡与64级电容VDL时偏校准
- **相似方案（技术对照，非引用/演化）**：7与8路拆分交织及数字时偏修正、HPF辅助斜率检测与随机参考ADC时偏校准、TI-SAR结构 016 2026 核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
