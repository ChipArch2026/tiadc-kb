---
type: paper
paper_id: S024
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2026"
year: 2026
author: "Bingxiang Hu; Minglei Zhang; Yan Zhu; Rui P. Martins; Chi-Hang Chan"
doi: "979-8-3195-2927-5/26/$31.00 ©2026 IEEE"
arch_family: "time_domain_adc"
signal_domain: "voltage_time"
primary_category: "流水线、残差与噪声整形"
circuit_modules: ["TI-ADC整机与交织组织", "交织时钟与时偏调节", "比较器与异步SAR", "CDAC与参考网络", "流水线、残差与噪声整形", "数字校准与失配修正"]
mismatch_focus: ["timing_skew", "offset_mismatch"]
calib_mode: "background"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
architecture: "本论文提出了一种采用4通道（4×-TI）的两步数字斜率ADC（Two-Step Digital-Slope ADC），结合了符号演进基础（SignEvolution-Based）的轻量级全数字后台延迟校准和趋势基础（Trend-Based）的双向时间偏斜（Timing-Skew）后台校准。单通道采用基于一阶折叠（1b folding）、电荷共享（charge-shared）至第二级斜率量化的两步结构，具备内置冗余、旁路非线性区及抑制亚稳态等特性。"
channels: 4
fs_gss: 4
resolution_bits: 8
process: "28-nm CMOS"
sndr_db: 46.5
sfdr_db: 61.9
power_mw: 20.6
power_scope: "total_chip"

tags: [paper, ti-adc, a-sscc, time-domain-adc, timing-skew, macau-zhang-minglei]
---
# A-SSCC 2026 Hu 张明磊 4GSps 四路交织趋势时偏后台校准两步数字斜率ADC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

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

