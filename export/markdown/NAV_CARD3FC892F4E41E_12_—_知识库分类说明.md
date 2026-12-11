---
card_id: "CARD3FC892F4E41E"
layer: "NAV"
card_type: "navigation"
title: "12 — 知识库分类说明"
paper_id: ""
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# 12 — 知识库分类说明

← 返回总入口

每张论文卡和结构卡在 YAML 属性里带 7 个受控分类字段，取值固定，Obsidian 看板、命令行 `search --arch/--venue/--group`、HTTP `/search` 与 MCP `search_research` 用的是同一套字段。

## 1. 架构家族 `arch_family`（论文卡目录即按此划分）

| 取值 | 目录 | 含义 |
|---|---|---|
| `ti_sar` | `03-论文卡/01-TI-SAR` | 子 ADC 为 SAR 的交织 ADC |
| `ti_pipeline_sar` | `03-论文卡/02-TI-Pipeline-SAR` | 子 ADC 为流水线 SAR / 多级 SAR |
| `ti_pipeline` | `03-论文卡/03-TI-Pipeline` | 交织或高速流水线 ADC |
| `time_domain_adc` 或信号域为 `time` / `voltage_time` | `03-论文卡/04-时间域与电压时间混合` | VTC / TDC / 电压-时间混合 |
| `single_channel_building_block` | `03-论文卡/05-单通道关键模块` | 单通道核心或关键模块，可用于交织 |
| `calibration_theory_review` | 按信号域归入上面对应目录 | 校准理论、失配分析与综述 |

> 一篇论文只放一个目录：信号域为 `time` / `voltage_time` 的优先归入时间域目录，其余按架构家族。其他字段可以多选，跨类查找请用看板或检索过滤（例如论文看板的「按校准模式」视图）。

## 2. 其他 6 个字段

| 字段 | 取值 |
|---|---|
| `signal_domain` 信号域 | `voltage` · `time` · `voltage_time` · `digital_or_theory` |
| `primary_category` / `circuit_modules` 电路模块（10 类 + 理论） | TI-ADC整机与交织组织 · 采样与自举开关 · 输入缓冲与宽带接口 · 交织时钟与时偏调节 · 比较器与异步SAR · CDAC与参考网络 · 流水线、残差与噪声整形 · 时间域VTC/TDC与时量化 · 数字校准与失配修正 · FFE/DFE与接收均衡 · 基础理论与综述 |
| `mismatch_focus` 失配关注点 | `timing_skew` · `offset_mismatch` · `gain_mismatch` · `bandwidth_mismatch` · `dac_or_interstage_nonlinearity` · `clock_jitter_or_aperture` · `none_or_single_channel` |
| `calib_mode` 校准模式 | `background` · `foreground` · `hybrid_fg_bg` · `calibration_free_or_uncalibrated` · `theory_or_review` |
| `venue_group` 会议期刊 | `JSSC` · `ISSCC` · `A-SSCC` · `CICC` · `VLSI_ESSCIRC` · `TCAS_TMTT_OJSSCS` · `Other_Preprint` |
| `research_group` 代表课题组 | 澳大（张明磊 / 陈知行 / 诸嫣 / 冼世荣）· 清华（孙楠 / 揭路）· 西电（朱樟明 / 刘术彬 / 沈易）· 伯克利 / 斯坦福 / UCLA · 其他高校与工业界 |

## 3. 编号规则

| 编号 | 对象 |
|---|---|
| `TH01–TH06` | L1 综合卡 |
| `TI001…` / `S001…` | 论文卡（直接用论文编号读取，如 `card TI007`） |
| `TI007-EXT` 等 | 同一芯片的期刊扩展版补充卡 |
| `ST001…` | 电路结构卡 |
| `TB01–TB16` | 博士论文与专著导读卡 |
| `CARD…` | 导航页（自动生成的稳定编号） |

## 4. 全文赛道（L3，需挂载）

`ti_adc_core_and_calibration` · `time_domain_and_hybrid_zml` · `high_speed_sar_and_pipeline_blocks` · `gmid_analog_sizing_and_modeling` · `aic_ml_eda_automation` · `high_speed_wireline_optical_power`。检索全文时传 `track` 参数，避免不同方向的全文互相干扰。
