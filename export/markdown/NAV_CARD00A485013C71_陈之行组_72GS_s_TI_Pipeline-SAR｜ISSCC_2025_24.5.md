---
card_id: "CARD00A485013C71"
layer: "NAV"
card_type: "navigation"
title: "陈之行组 72GS/s TI Pipeline-SAR｜ISSCC 2025 24.5"
paper_id: ""
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# 陈之行组 72GS/s TI Pipeline-SAR｜ISSCC 2025 24.5

> [!info] 同一设计，多个入口
> **正式总表编号：TI007。** 原论文是 ISSCC 2025 24.5 澳大组 72GSps TI-ADC；后续扩展讨论见 JSSC 2025 72GSps 论文扩展版与校准条件。ISSCC 短文与 JSSC 扩展论文**不能重复统计成两颗独立ADC**。

## 原论文

- **作者**：Yannan Zhang, Minglei Zhang, Zehang Wu, Yan Zhu, Rui P. Martins, Chi-Hang Chan（陈之行）。
- **名称**：A 72-GS/s 9b Time-Interleaved Pipeline-SAR ADC Achieving 55.3/49.3-dB SFDR at 20-GHz/Nyquist Inputs in 16-nm FinFET。
- **原始本地 PDF**：**PDF 第15–17页**，Fig.24.5.1–24.5.6；原始JSSC扩展版有与摘要不同的校准措辞，详细差异见其论文卡。

## 结构按功能直达

| 想研究的电路 | 点击结构卡 | 原始图与关键连接 |
|---|---|---|
| 高速采样开关、Bootstrapped Switch | 72GSps 双路径自举采样开关 | Fig.24.5.2，双路径电平转换与短track时间 |
| 输入 Buffer、宽带线性化 | 72GSps 交叉耦合线性化输入缓冲 | Fig.24.5.2，Source Follower 交叉 AC 耦合补偿 |
| 16×4 层级采样、时钟与通道网络 | 72GSps 层级交织采样前端 | Fig.24.5.1，16个首级采样支路→64个 Pipeline-SAR子ADC |
| 两级子 SAR、Residual Amplifier、校准 | Fig.24.5.3 两级4b/6b SAR | 1bit overlap→9b，约6×开环级间残差放大（论文卡原图） |

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 实测与仿真不能混

**16nm FinFET、9bit、72GS/s、64个子ADC（每路1.125GS/s）**。ISSCC版 Fig.24.5.4：20.4785GHz fin 实测 SNDR41.9dB、SFDR55.3dB；35.6704GHz fin 实测 SNDR37.0dB、SFDR49.3dB；整机功耗393.6mW。输入缓冲仿真改善、bootstrap Vbst上升/下降改善等不可当整机同条件硅后测量。交织时偏的片外估计与片上delay调整需要区别于片上独立后台LMS。

## 继续从其他论文找同类结构

- 其他Bootstrapped/T&H结构
- 其他输入缓冲结构
- 时偏调节方法
- Pipeline与Residue结构
- 论文到电路结构反向索引 · 模块筛选表

本入口用于定位原文和经过核验的电路图，**不是对 Cadence Virtuoso 网表可直接复现的承诺**。
