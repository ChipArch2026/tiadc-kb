---
type: ic_structure
structure_id: "ST008"
category: "数字校准与失配修正"
year: 2019
venue: "JSSC"
process: "65 nm CMOS"
source_paper: "[[JSSC 2019 Zhou 1GSps HPF时偏与随机参考采样]]"
status: 已核对核心图文
aliases: ["HPF", "timing skew", "随机参考ADC", "时偏", "斜率检测"]
contains: []
part_of: []
compares_with: ["ST007"]
derived_from: []
relation_status: 技术对照不代表演化
tags: [电路结构, ti-adc, ti-sar, calibration]
module_types: ["CDAC与参考网络", "交织时钟与时偏调节", "数字校准与失配修正"]
paper_id: TI039
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
calib_mode: "background"
venue_group: "JSSC"
research_group: "其他高校与工业界"
mismatch_focus: ["timing_skew"]
topology_note: "时钟与校准"
---
# HPF辅助斜率检测与随机参考ADC时偏校准

> [!info] 来源
> [[JSSC 2019 Zhou 1GSps HPF时偏与随机参考采样]]，JSSC 2019，合订本 PDF 第 106–107 页，Fig. 1、3，Eq. 5–8。

利用 HPF 获取输入斜率符号；参考 ADC 与目标子 ADC 的输出差结合斜率信息，累积控制 DCDL 的更新方向。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

小失配近似下 $e_{skew}\approx(dV_{in}/dt)\Delta t$。输入频率低于 HPF 截止频率的近似范围内，HPF 输出近似 $RC\,dV_{in}/dt$；比较器输出斜率符号，数字误差、符号和累积量用于调节通道采样延迟（Fig. 3、Eq. 5–8）。

参考 ADC 采用随机跳频采样，旨在将其周期性负载产生的离散干扰打散；这不意味着没有噪声或信号相关误差。四个 DCDL 片上，校准计算及码字更新通过 PC 与扫描链接实现（Fig. 1、pp. 2208–2210）。

## 指标及边界

整 ADC：4 路、1 GS/s、12 bit、65 nm；摘要报告峰值 65.3 dB SNDR，0–500 MHz 校准后 SFDR >70 dB。31.5 mW 为芯片 core，含参考 ADC/HPF/九个片上参考缓冲，片外 PC 不计；这些不是 HPF 支路独立功耗。测量有 15 倍输出抽取。

## 设计权衡

参考 ADC 带来输入负载和校准硬件；随机化改变干扰谱形，参考路径自身线性度会限制后台校准。斜率接近零、比较器 offset 和噪声可能影响估计，适用范围需核验。

## 结构关系

可与 [[相邻自相关交织时偏校准]] 作为**不同误差检测方案对照**：前者需要参考 ADC 与模拟斜率路径，后者依赖相邻通道统计；不声称二者有直接演化或同一芯片。

## 复现状态

原文系统及校准图已核对；其余电路和测试条件待复核。尚无仿真结果。
## 结构导航与原论文（自动索引）

- **原论文**：[[JSSC 2019 Zhou 1GSps HPF时偏与随机参考采样]]；**总表**：[[JSSC 2019 Zhou 1GSps HPF时偏与随机参考采样#TI039|TI039]]
- **功能分类**：[[按电路功能查原始论文#CDAC与参考网络|CDAC与参考网络]]、[[按电路功能查原始论文#交织时钟与时偏调节|交织时钟与时偏调节]]、[[按电路功能查原始论文#数字校准与失配修正|数字校准与失配修正]]
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：[[TI-SAR结构 023 2025 核心图文]]、[[TI-SAR结构 025 2025 已核对核心图文]]、[[TI-SAR结构 044 2018 已核对核心图文]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
