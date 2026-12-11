---
type: paper
paper_id: S032
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2025"
year: 2025
author: "Zhishuai Zhang; Siyu Huang; Mingyang Gu; Xiyu He; Yunsong Tao; Chaoyang Xing; Guanhua Long; Yi Zhong; Nan Sun; Lu Jie"
doi: ""
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
circuit_modules: ["TI-ADC整机与交织组织", "采样与自举开关", "交织时钟与时偏调节", "比较器与异步SAR", "CDAC与参考网络", "流水线、残差与噪声整形", "数字校准与失配修正"]
mismatch_focus: ["timing_skew", "offset_mismatch", "gain_mismatch", "dac_or_interstage_nonlinearity"]
calib_mode: "hybrid_fg_bg"
research_group: "清华_孙楠_揭路"
architecture: "该论文提出了一种异构可编程转换器阵列（H-PCA），包含 3 个大核（Big core）、4 个 lite 核（Lite core）以及 1 个 dither 核。大核采用 13 位 SAR ADC（CDAC=1.5pF，分段 6/6/4 位含 3 位冗余、子测距 SAR）、跨导器（GM）和跨阻放大器（TIA），支持高精度/噪声抑制或作为流水线 SAR（Pipe-SAR）的第一级；lite 核采用 11 位 SAR ADC（CDAC=0.25pF）和 TIA，支持低功耗模式或流水线 SAR 后级。通过大/小核时间交织和可配置时钟交叉条（Clock crossbars），支持多模态（如 GSM、CDMA、LTE、Wi-Fi、NR）配置及 4 路并发模式。文章采用基于 GM 增强型共栅输入与 Kelvin 连接的低阻抗 TIA（Zin 从 480Ω 降至 40Ω），大幅抑制了残差总线寄生电容影响，使跨物理距离（50至420um）的 Pipe-SAR 性能保持一致。校准方面，采用共享 dither 核通过 PRNG 和 DAC 注入实现基于背景的增益误差校准，静态误差采用一次性前端校准，采样时差采用后台微调。"
channels: 7
fs_gss: 2
resolution_bits: 13
process: "28nm CMOS"
sndr_db: 58.7
power_mw: 5.42
power_scope: "total_chip"

tags: [paper, ti-adc, a-sscc, ti-pipeline-sar, timing-skew, tsinghua-sun-nan]
---
# A-SSCC 2025 Zhang 孙楠组 2至500MHz带宽异构可编程交织与过采样ADC阵列

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A Heterogeneous Programmable A/D Converter Array Covering 2-500MHz BW and 81.4-58.7dB SNDR with over 170dB FoMs*
- **作者与团队**：Zhishuai Zhang; Siyu Huang; Mingyang Gu; Xiyu He; Yunsong Tao; Chaoyang Xing; Guanhua Long; Yi Zhong; Nan Sun; Lu Jie（归属分组：`清华_孙楠_揭路`）
- **出处与编号**：`IEEE A-SSCC 2025` · 题录号 `S032`

## 核心指标与测试条件

整机实测指标核验锚点：7 通道/支路、13-bit、总采样率 2 GS/s，在输入频率 0.5 GHz条件下测得 SNDR 为 58.7 dB，整机/核心功耗为 5.42 mW（total_chip），采用 28nm CMOS 工艺。

补充原文字面记录：在 28nm CMOS 工艺下，该原型 H-PCA 实现了宽泛的规范覆盖，其中 GSM/CDMA 模态下采样率 2 GS/s、输入带宽 2 MHz、实测 SNDR 为 81.4 dB、SFDR 未单独列出但 FoM 达 171.8 dB；NR FR1 模态下带宽 100 MHz、实测 SNDR 为 71.4 dB、功耗 5.42 mW、FoM 达 176.5 dB；NR FR2 / Wi-Fi 模态下带宽 200 MHz、实测 SNDR 为 66.1 dB、功耗 4.49 mW；NR FR2 / DPD 模态下带宽 500 MHz、实测 SNDR 为 58.7 dB、功耗 3.58 mW；全系统总有源面积为 0.08 mm²，所有模式均实现 >170 dB 的 Schreier FoM，峰值 FoM 达到 176.5 dB。

## 电路结构与关键方法

本文提出了一个由异构非均匀子 ADC、群连接输入总线和低阻抗残差传输组成的异构可编程转换器阵列（H-PCA）。架构包含 3 个大核、4 个 lite 核和 1 个 dither 核，通过全局测序器与可编程时钟交叉条进行灵活重构，支持单模态高性能及多模态/多通道并发运行（Fig. 2）。残差传输采用基于 GM 增强型共栅输入与 Kelvin 连接的低阻抗 TIA（Zin 降至 40Ω），有效抑制了寄生电容引起的带宽退化和距离敏感性（Fig. 3、Fig. 4）。校准方面，结合了用于模式独立静态误差的一次性前端校准、后台时钟时差修整，以及由共享 dither 核和 PRNG/DAC 注入实现的基于背景的增益误差校准（Fig. S3）。

## 实现边界与校准口径

该异构可编程转换器阵列（H-PCA）采用 28nm CMOS 工艺制造，总有源面积为 0.08 mm²（其中可配置逻辑与时钟占约 10%）。GM 和 TIA 采用 1.2V 电源，其余电路采用 0.9V 电源。各核心采用本地参考缓冲器以减轻串扰，片上集成存储器用于测试捕获。所报导的功耗口径包含所有可编程逻辑和全局测序器在内的整机系统功耗（如 NR FR1 100M-BW 模态下实测功耗为 5.42 mW，GSM/CDMA 2M-BW 模态下实测功耗为 1.83 mW等，参见 Fig. 6）。

## 已核证据范围

基于 28nm CMOS 原型芯片实测验证。测试设置包括使用 R&S SMBV100B 信号源、Keysight MXG N5182B 时钟源、巴伦以及片上存储器捕获输出数据并送入 MATLAB 处理（Fig. S4）。验证覆盖了 7 种不同标准（GSM、CDMA、LTE、Wi-Fi、NR）的单模态测试（包括 2MHz-BW 81.4dB SNDR 的 NS-SAR、10M-BW 70dB 的大核 SAR、133M-BW 60dB 的 lite 核 SAR、100M-BW 71.4dB 的 pipe-SAR、50M-BW 76.8dB 的增强型 pipe-SAR、200M-BW 66.1dB 的 3xTI-big-SAR、500M-BW 58.7dB 的 4xTI-lite-SAR），以及 Wi-Fi+NR 场景下的 4 路并发模式测试（Fig. 5），实测物理距离跨度从 50um 到 420um。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 2. Block diagram of the proposed H-PCA architecture*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 5. Measured ADC output spectra for different configurations.*

