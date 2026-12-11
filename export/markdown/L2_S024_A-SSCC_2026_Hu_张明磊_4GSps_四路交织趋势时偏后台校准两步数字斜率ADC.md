---
card_id: "S024"
layer: "L2"
card_type: "paper_card"
title: "A-SSCC 2026 Hu 张明磊 4GSps 四路交织趋势时偏后台校准两步数字斜率ADC"
paper_id: "S024"
arch_family: "time_domain_adc"
signal_domain: "voltage_time"
venue_group: "A-SSCC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
calib_mode: "background"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# A-SSCC 2026 Hu 张明磊 4GSps 四路交织趋势时偏后台校准两步数字斜率ADC

← A-SSCC / CICC 专题索引 · 按研究问题找创新

- **英文原题**：*A 4GS/s 7.4-ENOB Two-Step Digital-Slope ADC with SignEvolution-Based Latency and Trend-Based Timing Skew Background Calibrations*
- **作者与团队**：Bingxiang Hu; Minglei Zhang; Yan Zhu; Rui P. Martins; Chi-Hang Chan（归属分组：`澳大_张明磊_陈知行_诸嫣_冼世荣`）
- **出处与编号**：`IEEE A-SSCC 2026` · 题录号 `S024`

## 核心指标与测试条件

整机实测指标核验锚点：4 通道/支路、8-bit、总采样率 4 GS/s，在输入频率 1.98 GHz条件下测得 SNDR 为 46.5 dB、SFDR 为 61.9 dB，整机/核心功耗为 20.6 mW（total_chip），采用 28-nm CMOS 工艺。

补充原文字面记录：该ADC在4 GS/s采样率、1.98 GHz输入频率下，实测Nyquist SNDR为46.5 dB（7.4-ENOB），SFDR为61.9 dB，总功耗为20.6 mW（0.9V），工艺节点为28-nm CMOS。

## 电路结构与关键方法

本论文提出了一种4×-TI两步数字斜率ADC，如Fig. 1和Fig. 2所示，采用1b折叠（Folding）技术将量化范围折半以节省功耗和面积，并通过电荷共享将第一级残差传递至第二级。针对连续时间比较器（CT-CMP）在PVT变化下产生的延迟误差，设计了如Fig. 3(a)所示的符号演进（Sign-Evolution-Based）后台延迟校准，通过补偿码（TLC）和电平位移（LS）消除校准死区并抑制延迟引起的误差。针对传统自相关校准无法跨奈奎斯特区收敛的问题，提出了如Fig. 3(b)所示的趋势基础（Trend-Based）双向时间偏斜后台校准，利用趋势检测器动态调整可控延迟线（VCDL）方向因子，实现高效的后台校准。

## 实现边界与校准口径

本设计采用28-nm CMOS工艺制造。4×-TI两步数字斜率ADC总功耗为20.6 mW（0.9V电源供电），其中校准电路占总面积的10%，单通道速度归一化高度仅为17.5 μm/GHz。所有功耗与性能指标均为片上实测结果。

## 已核证据范围

经 Fig. 4、Fig. 5 及 Fig. 6 实测验证，该4×-TI两步数字斜率ADC在-40°C至85°C温度范围及±5%电源电压波动下表现出优异的PVT鲁棒性，延迟校准可将退化的SNDR稳定恢复至>43.0 dB，并在单音频率跳频测量中成功收敛。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 1. Proposed two-step digital-slope ADC with conceptual background calibration (single-ended equivalent shown).*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 3. Proposed sign-evolution-based latency and trend-based timing-skew background calibrations.*
