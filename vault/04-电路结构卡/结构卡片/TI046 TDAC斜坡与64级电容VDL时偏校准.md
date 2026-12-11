---
type: ic_structure
structure_id: 'ST246'
category: "交织时钟与时偏调节"
year: 2017
venue: JSSC
process: '40 nm CMOS'
source_paper: '[[TI046 JSSC 2017 Miki 2GSps 8b 16路 TI-SAR]]'
status: 已核对核心图文
aliases: [TDAC, CMOS-cap-VDL, timing-ramp-sampling]
contains: []
part_of: ['ST146']
compares_with: ['ST244','ST247']
derived_from: []
relation_status: '仅比较延迟电路；技术衍生无证据'
tags: [电路结构, ti-sar, timing-skew, core-reviewed]
module_types: ["CDAC与参考网络", "交织时钟与时偏调节", "数字校准与失配修正"]
paper_id: TI046
arch_family: "ti_sar"
signal_domain: "voltage_time"
calib_mode: "foreground"
venue_group: "JSSC"
research_group: "其他高校与工业界"
mismatch_focus: ["timing_skew"]
topology_note: "前台时偏校准电路"
---
# TI046 TDAC斜坡与64级电容VDL时偏校准

> [!info] 本卡只是 Fig.4、6–8 的局部可复用结构，不是完整芯片网表。

## 图与相位

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 原 PDF p.3 Fig.4–6：2GHz CLKS 经 inverter+R/C/分压形成 TIN（RC step slope），经输入 buffer 被16路时钟采样。先用粗 tREF 搜索最大差值，锁定高 slew 区，再以16个细 VDL 调相并最小化相对中位数偏差。
- 硅后校准应安排在 **radar 帧的前台窗口**，非普通连续数据流后台运行；采样信息每点平均128次减少随机jitter。

## 细调 VDL

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- PDF p.4 Fig.8(a)：细调 VDL 为63个 CMOS gate-cap 单元，6bit CKDLY 转63bit thermometer；典型400fs/step、±12.5ps，可覆盖64个控制码。来自作者仿真及 mismatch 设计说明，不能把它当已经测得的单步分辨率。
- 作者预计每次 <10000 个125MHz lane cycles，约0.08ms；50ms 雷达间隔下平均开销 <0.1% 为特定启用时长的场景估计。

## 设计问题

- 必须核实对噪声/相位噪声影响、TIN 斜率与1GHz正弦最大slew的比较、buffer PVT、VDL 加载后实际 step monotonicity；目前无 Spectre 复现。
- 技术对照：[[TI043 5bit电容式时偏微调]] 和 [[TI047 7GHz R2R-RC时偏调节器]]，不写 derived_from。

[[TI-SAR结构 046 2017 已核对核心图文]] · [[TI046 JSSC 2017 Miki 2GSps 8b 16路 TI-SAR]]
## 结构导航与原论文（自动索引）

- **原论文**：[[TI046 JSSC 2017 Miki 2GSps 8b 16路 TI-SAR]]；**总表**：[[TI046 JSSC 2017 Miki 2GSps 8b 16路 TI-SAR#TI046|TI046]]
- **功能分类**：[[按电路功能查原始论文#CDAC与参考网络|CDAC与参考网络]]、[[按电路功能查原始论文#交织时钟与时偏调节|交织时钟与时偏调节]]、[[按电路功能查原始论文#数字校准与失配修正|数字校准与失配修正]]
- **同篇论文其他结构卡**：[[TI-SAR结构 046 2017 已核对核心图文]]
- **相似方案（技术对照，非引用/演化）**：[[HPF辅助斜率检测与随机参考ADC时偏校准]]、[[TI-SAR结构 023 2025 核心图文]]、[[TI-SAR结构 025 2025 已核对核心图文]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
