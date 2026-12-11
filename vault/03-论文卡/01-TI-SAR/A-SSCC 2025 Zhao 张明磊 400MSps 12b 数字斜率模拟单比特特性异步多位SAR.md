---
type: paper
paper_id: S030
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "A-SSCC"
venue: "IEEE A-SSCC 2025"
year: 2025
author: "Hongzhi Zhao; Bingxiang Hu; Minglei Zhang; R. P. Martins; Yan Zhu; Chi-Hang Chan"
doi: "10.1109/ASSCC59885.2025.10931215"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
circuit_modules: ["采样与自举开关", "交织时钟与时偏调节", "比较器与异步SAR", "CDAC与参考网络", "数字校准与失配修正"]
mismatch_focus: ["none_or_single_channel"]
calib_mode: "calibration_free_or_uncalibrated"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
architecture: "A 12-bit 400MS/s single-channel asynchronous MultiBit/Cycle SAR ADC featuring a 5.2-bit digital slope quantizer, inverter-ratio-based continuous-time comparator, offset de-embedding unit (ODEU), and startup-stabilized-trigger latch (SST-Latch) to emulate single-bit/cycle properties with high energy efficiency."
channels: 1
fs_gss: 0.4
resolution_bits: 12
process: "28nm CMOS"
sndr_db: 63.8
sfdr_db: 75.3
power_mw: 5.9
power_scope: "total_chip"

tags: [paper, ti-adc, a-sscc, ti-sar, macau-zhang-minglei]
---
# A-SSCC 2025 Zhao 张明磊 400MSps 12b 数字斜率模拟单比特特性异步多位SAR

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A Single-Channel 12b 400MS/s Asynchronous MultiBit/Cycle SAR ADC Emulating Single-Bit/Cycle-Like Properties with a 5.2b Digital Slope Quantizer*
- **作者与团队**：Hongzhi Zhao; Bingxiang Hu; Minglei Zhang; R. P. Martins; Yan Zhu; Chi-Hang Chan（归属分组：`澳大_张明磊_陈知行_诸嫣_冼世荣`）
- **出处与编号**：`IEEE A-SSCC 2025` · 题录号 `S030`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、12-bit、总采样率 0.4 GS/s，在近奈奎斯特频率输入条件下测得 SNDR 为 63.8 dB、SFDR 为 75.3 dB，整机/核心功耗为 5.9 mW（total_chip），采用 28nm CMOS 工艺。

补充原文字面记录：At 14.8MHz and Nyquist inputs, it achieves SNDR/SFDR of 65.3/78.0dB and 63.8/75.3dB, respectively (Fig. 4). 总功耗为 5.9mW（在 400MS/s 和 0.9V 下），采样率为 400 MS/s，工艺节点为 28nm CMOS。

## 电路结构与关键方法

本文提出了一种采用 5.2b/cycle 数字斜率量化器的单通道 12b 400MS/s 异步多位/周期 SAR ADC（Fig. 1 和 Fig. 2）。该架构仅依赖单关键比较器和无增益配置的 DAC，支持异步定时和三个 M-b 周期，在保持高精度的同时显著提升了吞吐率和能效。针对传统连续时间比较器带宽与延迟的折中，提出了一种基于反相器比例（inverter-ratio-based）拓扑的宽带低噪声 CT 比较器（Fig. 3），带宽约为 2.6GHz，并通过启动稳定触发锁存器（SST-Latch）防止微弱输入下的早期错误触发。此外，通过引入偏移去嵌入单元（ODEU）在 SAR 开关方案中实现实时 Toff 处理，消除了额外延迟并确保了强的 PVT 鲁棒性。

## 实现边界与校准口径

采用 28nm CMOS 工艺制造（Fig. 7），总功耗为 5.9 mW（由 0.9 V 电源供电），其中数字斜率量化器消耗 1.72 mW，CT 比较器消耗 2.34 mW，SAR 逻辑消耗 1.33 mW，信号 DAC 消耗 0.30 mW，时钟生成与采样保持消耗 0.21 mW。片上集成输入缓冲仅用于测试目的。片上校准保持在桥电容初始化和 CT 比较器失调补偿，开销与 1-b/C SAR ADC 相当。

## 已核证据范围

基于 IEEE A-SSCC 2025 论文原文（Paper 19.1）进行了实测性能核验。在 400MS/s 采样率、0.9V 电源电压下，针对 14.8MHz 低频输入和奈奎斯特高频输入进行了 FFT 测试（Fig. 4），并验证了采样率、输入频率、电源电压和温度变化下的 PVT 鲁棒性（Fig. 5），以及性能对比总结（Fig. 6）与芯片显微照片及功耗 breakdown（Fig. 7）。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 5. Measured performance vs. sampling rate, input frequency, supply voltage variation, and temperature at 400MS/s.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 4. Measured DNL/INL and FFT spectra at 400MS/s with 14.8MHz and 198.0MHz input frequencies (decimated by 25).*

