---
card_id: "ST152"
layer: "L2"
card_type: "structure_card"
title: "32×6bit / 64×8bit inline-demux 高速 TI-SAR（两颗芯片）"
paper_id: "TI052"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "伯克利_斯坦福_UCLA"
calib_mode: "foreground"
primary_category: "TI-ADC整机与交织组织"
source: "tiadc-kb 0.9.0-preview.1"
---

# 32×6bit / 64×8bit inline-demux 高速 TI-SAR（两颗芯片）

> [!info] 来源与范围
> TI052 JSSC 2016 Kull 90GSps TI-SAR；原JSSC PDF p.4–5 Fig.4–8带宽/hold理论，p.7 Fig.10–11系统与采样管，p.8 Fig.12–13异步SAR，p.9–11测量/Table III，关键图均已直接视觉查看。技术分层结构，不是可导入网表。

## 系统与采样

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 64通道8bit 使用4个采样 slice（4/2×4 inline-demux），32通道6bit 使用2个 slice（2/1×4）。采样开关 M1 串1:4的 M2，M2x 交叉feedthrough compensation，M3/M4 source follower，M5/M5x 再级sub-ADC连接。
- 子卡 TI052 inline-demux采样与feedthrough补偿 详列 hold/reset/相位，不把模型里的 Cs=32fF 误当全芯片电容。

## SAR后端

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 两个 alternating comparators + asynchronous decision detector；8b子 ADC 多一个 redundancy bit-cycle，6b无此 cycle；set-and-up/down CDAC 保持 comparator common-mode。详见 TI052 alternating comparator与set-up-down SAR。

## 工况与测试边界

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- **32way 6bit**: 36GS/s、fin18.1GHz、SNDR31.6dB、功耗110mW、0.048mm²、VDI/VDA=1.0/0.9V、输入0.6Vppdiff。
- **64way 8bit**: 90GS/s、fin19.9GHz、SNDR33.0dB、功耗667mW、0.45mm²、VDI/VDA=1.2/1.2V、输入0.8Vppdiff。二者不同芯片/不同精度与供电，切勿以单纯功耗值做线性扩展比较。
- **校准**：gain 片上、skew 片上可调但以19.9GHz输入做 startup、interchannel offset 片外扣除、子ADC comparator offset 片上后台；60fs clock jitter 含测试仪器的估算，30–50fs时钟路径数据是仿真。

## 方法对照

- 与 TI043 16路直接采样与feedthrough补偿 比较直接采样与inline-demux；这不是已经查证的学术引用/技术衍生。
- CDAC/源跟随器的 transistor sizes、PVT extracted simulation、96路全局时钟网络等并未由本卡完成仿真。

总表 TI052 · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：TI052 JSSC 2016 Kull 90GSps TI-SAR；**总表**：TI052
- **功能分类**：采样与自举开关、TI-ADC整机与交织组织、比较器与异步SAR
- **同篇论文其他结构卡**：TI052 alternating comparator与set-up-down SAR、TI052 inline-demux采样与feedthrough补偿
- **相似方案（技术对照，非引用/演化）**：12GSps 层级共享欠采样前端、38GSps 低占空比加速自举采样开关、56GSps 参数增益采样保持前端
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
