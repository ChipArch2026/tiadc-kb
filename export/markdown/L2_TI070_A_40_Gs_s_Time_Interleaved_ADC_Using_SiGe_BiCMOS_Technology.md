---
card_id: "TI070"
layer: "L2"
card_type: "paper_card"
title: "A 40 Gs/s Time Interleaved ADC Using SiGe BiCMOS Technology"
paper_id: "TI070"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "calibration_free_or_uncalibrated"
primary_category: "采样与自举开关"
source: "tiadc-kb 0.9.0-preview.1"
---

# A 40 Gs/s Time Interleaved ADC Using SiGe BiCMOS Technology

> [!warning] 论文实现了40 GS/s目标架构，但作者明确说完整交织系统的硅上性能未能测量。表格中的系统规格不能替代整机实测结果。

## 文献信息

- **TI编号**：TI070
- **作者**：Michael Chu; Philip Jacob; Jin-Woo Kim; Mitchell R. LeRoy; Russell P. Kraft; John F. McDonald
- **刊物/年份**：JSSC / 2010
- **原PDF**：（PDF物理页2–3、9–10；印刷页381–382、388–389）
- **架构**：40 GS/s共享全速前端sample-and-hold，输出送至四个10 GS/s secondary channel；每路包含二级S/H和4b Flash量化
- **工艺**：IBM 8HP SiGe BiCMOS，晶体管fT=210 GHz
- **相关入口**：逐篇总表 · TI-ADC 论文总表：结构与指标 · 00-从这里开始

## 架构与S/H电路

Fig. 1（PDF p.2，印刷p.381）画出全速共享S/H后接四个交织secondary channel。作者解释，公共前级S/H先以全速捕获输入；二级通道只在保持窗口采样，所以小的后级时偏主要转成前级保持电压的droop误差，减轻4b系统对通道间skew的敏感度。这个原理是作者的设计动机，不等于本文已经测得完整四路系统SNDR。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 3（PDF p.3，印刷p.382）是简化的SiGe sample-and-hold amplifier电路：图中可见输入buffer、两侧sample-and-hold switch、保持电容$C_H$和交叉feed-forward电容$C_{FF}$。正文称输入晶体管对的发射极电阻提供退化反馈以改善线性；交叉耦合feed-forward电容用于抵消base-emitter电容并降低hold阶段输入馈通。40 GS/s保持电容为105 fF，10 GS/s保持电容为230 fF。图为功能简化电路，未给出所有版图寄生与完整偏置尺寸。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 实测与仿真边界

| 项目 | 原文数据 | 证据 |
|---|---:|---|
| 目标架构 | 40 GS/s、4 bit、IBM 8HP；core area 1.4 mm² | Table II，PDF p.10 |
| 前端S/H | 设计目标60 GS/s；受测试设备限制，硅上测到40 GS/s | 正文PDF p.3 |
| 单通道测量 | Fig. 16为单通道、1.1 GHz输入，ENOB约3.5 bit；使用40 GHz外部时钟 | PDF p.9 |
| 整机交织测量 | 未完成；60 GHz interleaved DAC在仿真可工作，但硅上未工作 | 正文PDF p.9 |
| 整机仿真 | 全系统15 GS/s/channel仿真ENOB 3.2 bit，作者明确未能实测验证 | Conclusion，PDF p.10 |
| Table II指标 | ENOB 3.5 bit、SFDR 22 dB、FoM 10 pJ/sample；没有报告总功耗 | Table II，PDF p.10 |

作者也测到片上Colpitts振荡器60.8 GHz，但认为片上电感Q值导致相噪过高，故ADC测试改用外部40 GHz时钟。Fig. 16的单通道测试通过片上DAC观察，作者说明这种路径会降低最终输出测量精度。Table II中的22 dB SFDR未给出足以证明它是完整四路交织硅上测量的条件，因此本库只标为表列指标。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 复现路线

1. 在MATLAB建立一个40 GS/s理想共享S/H，后接四路10 GS/s二级S/H；注入保持droop、时偏、增益和通道offset，观察时偏误差与前级保持时间的关系。
2. 用Fig. 3建立简化SiGe开环SEF行为模型，分别扫描$C_H$、$C_{FF}$、输入幅度和保持时间；对照105 fF/230 fF两组设计值，但不把公开简化图当作完整晶体管网表。
3. 把单通道实测约3.5 ENOB与完整系统仿真3.2 ENOB分开登记；由于论文没有完整交织硅上数据，复现报告不能声称验证了40 GS/s整机性能。

## 可追溯证据与关系

- 架构：Fig. 1–2，PDF p.2；简化S/H电路：Fig. 3，PDF p.3。
- 单通道频谱：Fig. 16，PDF p.9；系统指标表：Table II及结论，PDF p.10。
- 本文适合作为高速共享采样前端的跨架构对照；目前没有在关系网中添加技术继承边。
