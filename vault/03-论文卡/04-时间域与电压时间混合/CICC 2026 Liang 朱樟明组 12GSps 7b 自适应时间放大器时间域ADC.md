---
type: paper
paper_id: S016
status: 核心图文已核
created: 2026-12-09
updated: 2026-12-09
venue_group: "CICC"
venue: "IEEE CICC 2026"
year: 2026
author: "Hongzhi Liang; Peihe Liu; Pai Lin; Xuan Liu; Zhe Li; Yue Cao; Yixiao Luo; Li Dang; Haolin Han; Yi Shen; Dengquan Li; Shubin Liu; Ruixue Ding; Zhangming Zhu"
doi: "10.1109/CICC..."
arch_family: "time_domain_adc"
signal_domain: "time"
primary_category: "时间域VTC/TDC与时量化"
circuit_modules: ["时间域VTC/TDC与时量化", "数字校准与失配修正", "采样与自举开关"]
mismatch_focus: ["timing_skew"]
calib_mode: "foreground"
research_group: "西电_朱樟明_刘术彬_沈易"
architecture: "A single-channel 12GS/s 7b time-domain ADC featuring a split asynchronous successive-approximation (ASA) time-domain architecture, a programmable PVT-robust time-difference amplifier (TA) separating coarse and fine stages, and a self-adaptive foreground TA calibration."
channels: 1
fs_gss: 12
resolution_bits: 7
process: "28nm CMOS"
sndr_db: 34.9
sfdr_db: 44.9
power_mw: 52.9
power_scope: "total_chip"

tags: [paper, ti-adc, cicc, time-domain-adc, timing-skew]
---
# CICC 2026 Liang 朱樟明组 12GSps 7b 自适应时间放大器时间域ADC

[[09-ASSCC与CICC高价值TI-ADC专题索引|← A-SSCC / CICC 专题索引]] · [[01-按研究问题找创新|按研究问题找创新]]

- **英文原题**：*A Single-Channel 12GS/s 7b Time-Domain ADC Incorporating Self-Adaptive Time Amplifier Achieving >16.1GHz ERBW in 28nm CMOS*
- **作者与团队**：Hongzhi Liang; Peihe Liu; Pai Lin; Xuan Liu; Zhe Li; Yue Cao; Yixiao Luo; Li Dang; Haolin Han; Yi Shen; Dengquan Li; Shubin Liu; Ruixue Ding; Zhangming Zhu（归属分组：`西电_朱樟明_刘术彬_沈易`）
- **出处与编号**：`IEEE CICC 2026` · 题录号 `S016`

## 核心指标与测试条件

整机实测指标核验锚点：1 通道/支路、7-bit、总采样率 12 GS/s，在近奈奎斯特频率输入条件下测得 SNDR 为 34.9 dB、SFDR 为 44.9 dB，整机/核心功耗为 52.9 mW（total_chip），采用 28nm CMOS 工艺。

补充原文字面记录：在 12 GS/s 采样率下，采用奈奎斯特输入时测得 SNDR 为 34.9 dB、SFDR 为 44.9 dB；在 16.16 GHz 输入时测得 SNDR 为 33.05 dB、SFDR 为 44.58 dB；总功耗为 52.9 mW（工艺为 28nm CMOS，有源面积 0.0035 mm²）。

## 电路结构与关键方法

提出了一种单通道 12 GS/s 7bit 时间域 ADC 架构（见 Fig. 2），采用分裂式异步逐次逼近时间-数字转换器（split ASA-TDC）并引入可编程 PVT 鲁棒时间差分放大器（TA，见 Fig. 5），实现粗细级时钟步进（TLSB）实现的解耦；结合自适应前台 TA 增益校准（见 Fig. 7）以对准 TDC1 与 TDC2 的 TLSB，有效消除 PVT 变化带来的增益误差并大幅改善 THD。

## 实现边界与校准口径

采用 28nm CMOS 工艺实现，芯片有源面积为 0.0035 mm²，片上消耗总功耗 52.9 mW（由 1V 电源供电）；VTC 增益采用片外前台校准。

## 已核证据范围

经实测验证：在 12 GS/s 下奈奎斯特输入时 SNDR 达 34.9 dB、SFDR 达 44.9 dB（见 Fig. 9），ERBW 超过 16.16 GHz，DNL 和 INL 分别在 -0.529/+0.746 LSB 和 -0.610/+0.606 LSB 范围内（见 Fig. 10）。

<!-- 2026-12-10-CORE-FIGS -->
## 原文核心架构与实测图示

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig.6. Simulation results of conventional TA and the proposed TA.*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
*Fig. 9. Measured 65536-point output spectra at 12GS/s with low-frequency, nearNyquist and over-Nyquist input frequencies (decimated by 255).*

