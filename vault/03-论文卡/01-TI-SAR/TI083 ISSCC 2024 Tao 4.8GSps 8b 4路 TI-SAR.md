---
type: paper
paper_id: "TI083"
status: 核心图文已读
review_stage: selected_original_PDF_pages_visually_checked_not_transistor_reproduced
venue: "ISSCC 2024 22.4"
year: 2024
author: "Yunsong Tao; Mingyang Gu; Baoyong Chi; Yi Zhong; Lu Jie; Nan Sun"

pdf_page: "12–14 (printed 394–395 core pages); Fig.22.4.1–22.4.7"
architecture: "4-way 8-bit TI-SAR, PRBS dither injected in input-buffer and separate bit-distribution ping-pong comparator-offset calibration"
channels: 4
fs_gss: 4.8
resolution_bits: 8
process: "28 nm CMOS"
sndr_db: 44.3
power_mw: 10.4
power_scope: "10.4mW measured complete ADC incl dither-injected input buffer and on-chip calibration at4.8GS/s; output decimated257× for IO; 16.2fJ/step with buffer, 12.0fJ/step excluding buffer"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "比较器与异步SAR"
calib_mode: "background"
research_group: "清华_孙楠_揭路"
circuit_modules: ["比较器与异步SAR"]
mismatch_focus: ["timing_skew", "offset_mismatch"]
---
# A 4.8GS/s 7-ENoB Time-Interleaved SAR ADC with Dither-Based Background Timing-Skew Calibration and Bit-Distribution-Based Background Ping-Pong Comparator Offset Calibration

> [!info] 2026-11-04 本地PDF独立核验
> **TI083** 是全库漏检补录候选 CAND-003 经原始PDF页面视觉与正文交叉检查后确认的正式论文卡。核验范围：12–14 (printed 394–395 core pages); Fig.22.4.1–22.4.7。仅关键架构/时序/测量图已读，不等于全篇每只晶体管级精读，更不等于Cadence实现。

## 原始图版

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 架构、关键电路与测量条件

- **PDF p.12（印刷 p.394），Fig.22.4.1 图版 p.13。** 4路交织 SAR，输入 push-pull SF buffer 叠加 PRBS 极性切换的参考时钟慢边沿。dither 从与输入共用的 buffer 路径传递到4个子 ADC；用 raw output 与PRBS 相关恢复 Dd,k，再与 Dd,ref 比较调整各路 **VDL sampling clocks**。

- **Fig.22.4.1。** Dither 辅助 SF 的大小约主 SF 1/24，作者目的在隔离回灌/ISI；输入本身的时偏依赖无需输入固定统计/高频/大振幅条件。算法是在片上钟路纠正采样沿，非单纯数字输出重插值。

- **Fig.22.4.2–3。** 两个比较器 ping-pong 避开 comparator reset critical path；上一位与新位 D7/D8 的 1 比例差反映 comparator offset mismatch，用 bit distribution difference 驱动电荷泵调第二比较器输入差分对。单路判决分布基于 NFL 模型，不等同于对所有随机激励的实验数学证明。

- **Fig.22.4.4（p.13实测）。** Nyquist 输入，单通道 comparator offset校准前后 **SNDR28.4→44.4dB、SFDR39.9→57.5dB**；4路交织总 ADC timing-skew 校准前后 **SNDR33.4→44.3dB、SFDR37.4→58.2dB**。必须分清单路 offset 与整机 skew 两组before/after。

- **Fig.22.4.5–6，p.13。** 本文报告 skew spur低于 −62dBFS，据此与VDL step/jitter限制推断 residual skew **<53fs**；这并不是片上直接读取一个“53fs误差寄存器”。4颗测试样品的SNDR变化 <0.4dB 是作者的多芯片测量。

- **实测功耗/面积。** 28nm，0.02mm² core 包括buffer/校准，4.8GS/s **10.4mW**（含dither SF buffer和cal engine），输出257×抽取仅为I/O捕获；作者报告 Walden FoMW16.2fJ/step含buffer、12.0fJ/step不含buffer。

## 证据类型/限制

- **分类：**on-chip background timing skew plus two-comparator offset calibration。
- **功耗口径：**10.4mW measured complete ADC incl dither-injected input buffer and on-chip calibration at4.8GS/s; output decimated257× for IO; 16.2fJ/step with buffer, 12.0fJ/step excluding buffer。
- **仍待验证：**直接目视两页正文/图版，Fig22.4.7在p14后续的完整die photo需更精细检查；未Spectre还原PRBS注入或ping-pong校准时序。
- 未修改；新补录的正式论文编号 **TI083**，临时排查编号 CAND-003 仅保留作追溯。

[[TI-SAR结构 083 2024 已核对核心图文]] · [[TI083 ISSCC 2024 Tao 4.8GSps 8b 4路 TI-SAR#TI083|TI083]] · TI-ADC 全库漏检候选与补录计划
