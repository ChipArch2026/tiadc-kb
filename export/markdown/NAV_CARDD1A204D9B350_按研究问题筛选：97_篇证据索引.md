---
card_id: "CARDD1A204D9B350"
layer: "NAV"
card_type: "navigation"
title: "按研究问题筛选：97 篇证据索引"
paper_id: ""
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# 按研究问题筛选：97 篇证据索引

← 回首页 · 按年份速查 · 入门总结

> [!important] 这是辅助检索：根据现有 TSV 的题名、架构、备注、条件做关键词匹配，一篇可同时出现多次；命中不等于论文提出该技术，也不等于全文精读。请点 TI 编号检查原论文和证据。

## 数据口径

- 正式 TSV 97 条；编号与逐篇总表 TI001–TI097 逐项比对。TI042 的 TSV 题名尾部混入作者，TI045 尾部混入期刊年份；本页显示与原PDF首页相符的逐篇总表题名，不修改原始 TSV。
- 分类沿用 `ti_sar_status`：68 条标记 TI-SAR 已确认，29 条标记非 TI-SAR 或独立前端；不新建编号。
- 原表 evidence 记录核心图文已读，不等于完整阅读每一页。会议版与期刊版、仿真与芯片测量和功耗边界需到原记录核对。
- 以下匹配包含噪声和漏检；关键词、数据源和生成脚本可审计。

## 采样前端与开关（关键词候选 46 条）

| 编号 | 来源 | 题名 | 原表架构 | 核验入口 |
|---|---|---|---|---|
| TI001 | 2026 JSSC | A 40-GS-s 8-bit Time-Interleaved ADC Featuring SFDR-Enhanced Sampling and Power-Efficient Time-Domain Quantization in 28-nm CMOS | TI-GRO | 论文卡 |
| TI002 | 2026 CICC | A Timing-Skew-Free 12-bit 4-GS-s Pipelined TI-SAR ADC with a T-H-Based TI MDAC and a Combined Bit-Weight and Offset Background Calibration | shared-TH-TI-MDAC-SAR | 论文卡 |
| TI003 | 2026 CICC | A RF Sub-Sampling ADC with Hierarchical Sharing Interleaver Achieving >34.5/41dB SNDR/SFDR for Up to 40GHz Ka-Band Inputs | HSI-TI-time-domain | 论文卡 |
| TI005 | 2025 JSSC | A 12.8-GS/s Time-Interleaved Sub-Sampling ADC Front End With 38-GHz Input Bandwidth and >39-dB SNDR for 1–32 GHz in 22-nm FDSOI | single-first-rank-TH-4way | 论文卡 |
| TI007 | 2025 ISSCC 2025; JSSC 2025 扩展版 | A 72-GS/s 9b Time-Interleaved Pipeline-SAR ADC Achieving 55.3/49.3-dB SFDR at 20-GHz/Nyquist Inputs in 16-nm FinFET | TI-pipeline-SAR | 论文卡 |
| TI012 | 2019 JSSC | A 56-GS/s 8-bit Time-Interleaved ADC With ENOB and BW Enhancement Techniques in 28-nm CMOS | hierarchical-TI-SAR | 论文卡 |
| TI013 | 2018 JSSC | A 10-bit 2.6-GS/s Time-Interleaved SAR ADC With a Digital-Mixing Timing-Skew Calibration Technique Chin-Yu Lin , Yen-Hsin Wei, and Tai-Cheng Lee , Senior Member, IEEE | TI-SAR | 论文卡 |
| TI018 | 2026 A-SSCC | A 14b 3GS/s time-interleaved pipelined SAR ADC with a PVT-robust high-gain ring amplifier and hardware-reused inter-stage offset calibration | 4-channel TI two-stage pipelined SAR: 5-bit SAR + 8x closed-loop ringamp + 2-way 10-bit SAR backend | 论文卡 |
| TI019 | 2026 A-SSCC | A 6.4GS/s 10b Pipeline ADC Featuring V2T-Integration-Sampling-Based Ahead Quantization and Frequency-Insensitive Time Skew Calibration | 2-way TI V2T-IS time-domain pipeline ADC | 论文卡 |
| TI022 | 2025 ISSCC | 24.6 A Power- and Area-Efficient 4nm Self-Calibrated 12b/16GS/s Hierarchical Time-Interleaving ADC | 4 THA × 4 sub-ADC；16-way pipeline-SAR，每路5×1.5b MDAC + 7b SAR，MDAC 2×共享 | 论文卡 |
| TI024 | 2025 JSSC | A 5-nm 60-GS-s 7b 64-Way Time Interleaved Partial Loop Unrolled SAR ADC Achieving 35.2dB SNDR up to 32 GHz | 64-way TI partial loop-unrolled SAR sub-ADC | 论文卡 |
| TI029 | 2023 JSSC | A 38-GS/s 7-bit Pipelined-SAR ADC With Speed-Enhanced Bootstrapped Switch and Output Level Shifting Technique in 22-nm FinFET | 32-way TI pipeline-SAR | 论文卡 |
| TI030 | 2022 JSSC | A 7-Bit Two-Step Flash ADC With Sample-and-Hold Sharing Technique | 双通道TI两步Flash；共享C-DAC采样；coarse Flash + fine VTC/interpolation | 论文卡 |
| TI034 | 2021 JSSC | A Fully Dynamic Low-Power Wideband Time-Interleaved Noise-Shaping SAR ADC | Time-interleaved noise-shaping SAR ADC (fully dynamic, CIFF) | 论文卡 |
| TI036 | 2020 JSSC | A 5-GS/s 7.2-ENOB Time-Interleaved VCO-Based ADC Achieving 30.5 fJ/cs | 8-way TI VCRO/VCO时间域ADC；片上分段逆映射校正与时偏延迟调整 | 论文卡 |
| TI038 | 2023 IEEE ASID | A 10GS/s 7b Time-Interleaved Time-Domain ADC with Speed-Enhanced Bootstrapped Switch | 4-way 2.5GS/s VTC+7-bit SAR-TDC time-domain ADC (simulation only) | 论文卡 |
| TI039 | 2019 JSSC | A 12-b 1-GS/s 31.5-mW Time-Interleaved SAR ADC With Analog HPF-Assisted Skew Calibration and Randomly Sampling Reference ADC | 4× TI pipeline-SAR | 论文卡 |
| TI041 | 2019 JSSC | Design of a 55-nm SiGe BiCMOS 5-bit Time-Interleaved Flash ADC for 64-Gbd 16-QAM Fiberoptics Applications | Two-way 5-bit Flash ADC; antiphase 64-GS/s channels; up to 128 GS/s combined | 论文卡 |
| TI043 | 2018 JSSC | A 24–72-GS/s 8-b Time-Interleaved SAR ADC With 2.0–3.3-pJ/Conversion and >30 dB SNDR at Nyquist in 14-nm CMOS FinFET | 16 direct samplers x 4 asynchronous 8b SAR = 64; each SAR uses 8 comparators, 5-bit Cskew sampler-clock tuning | 论文卡 |
| TI045 | 2018 JSSC | A Two-Way Interleaved 7-b 2.4-GS/s 1-Then-2 b/Cycle SAR ADC With Background Offset Calibration | 2-way 7-bit 1-then-2 b/cycle SAR with PRS and background offset calibration | 论文卡 |
| TI047 | 2017 JSSC | A 56-Gb/s PAM4 Wireline Transceiver Using a 32-Way Time-Interleaved SAR ADC in 16-nm FinFET | 56Gb/s PAM4 transceiver RX with 4x7GHz first-stage S/H x8x875MHz sub-ADC =32-way 8b asynchronous TI-SAR; top plate 7b CDAC | 论文卡 |
| TI054 | 2014 JSSC | A 12 Bit 1.6 GS/s BiCMOS 2×2 Hierarchical Time-Interleaved Pipeline ADC | 2×2层级Pipeline；四路交织；Master/Slave T&H；共享DAC/残差放大器 | 论文卡 |
| TI055 | 2014 JSSC | A 12.8 GS/s Time-Interleaved ADC With 25 GHz Effective Resolution Bandwidth and 4.6 ENOB | 32-way 3-rank hierarchical cascode sampled pseudo-differential SAR | 论文卡 |
| TI056 | 2014 JSSC | A 6 bit 10 GS/s TI-SAR ADC With Low-Overhead Embedded FFE/DFE Equalization for Wireline Receiver Applications | 64-way 6b TI-SAR with CDAC-embedded 2-tap FFE and 1-tap DFE | 论文卡 |
| TI058 | 2014 JSSC | An 8 Bit 4 GS/s 120 mW CMOS ADC | Four-way time-interleaved Pipeline ADC; 4-bit first stage, seven 1.5-bit stages, 2-bit final stage | 论文卡 |
| TI060 | 2013 JSSC | A 2.3 mW 10-bit 170 MS/s Two-Step Binary-Search Assisted Time-Interleaved SAR ADC | shared two-step binary search coarse frontend + two interleaved 6b fine SAR | 论文卡 |
| TI062 | 2012 JSSC | A 0.47–1.6 mW 5-bit 0.5–1 GS/s Time-Interleaved SAR ADC for Low-Power UWB Radios | 16way 5bit asynchronous SAR with self-reset comparator and 400aF unit CDAC | 论文卡 |
| TI066 | 2011 JSSC | A 12-GS/s 81-mW 5-bit Time-Interleaved Flash ADC With Background Timing Skew Calibration | 8路5b Flash TI-ADC；统计背景skew估计；片上延时修正、片外数字backend | 论文卡 |
| TI067 | 2011 JSSC | A 480 mW 2.6 GS/s 10b Time-Interleaved ADC With 48.5 dB SNDR up to Nyquist in 65 nm CMOS | 4x 650MHz T/H -> 4 QADC x 16 current-steering nonbinary SAR (64 physical); 12 per QADC used for 2.6GS/s, 4 redundant/reorder; startup calibration | 论文卡 |
| TI068 | 2011 JSSC | A CMOS 6-Bit 16-GS/s Time-Interleaved ADC Using Digital Background Calibration Techniques | 8路6-bit Flash TI-ADC；每路2 GS/s；比较器失调与采样时偏后台校准 | 论文卡 |
| TI071 | 2010 JSSC | A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors | 4-channel 11-bit double-sampled pipeline TI-ADC; timing and interchannel memory calibration (digital processing off-chip) | 论文卡 |
| TI072 | 2009 JSSC | A 32 mW 1.25 GS/s 6b 2b/Step SAR ADC in 0.13 µm CMOS | 2-way TI-SAR with shared T/H; each core 3 C-nets/3 comparators, 2-bit per step x3; digital-background offset estimation with analog correction; 2.5GHz SAR clock | 论文卡 |
| TI073 | 2008 JSSC | A 1.35 GS/s, 10 b, 175 mW Time-Interleaved AD Converter in 0.13 µm CMOS | 16-way T/H, each lane two 6b SAR pipeline stages with 16× residue amplification | 论文卡 |
| TI074 | 2008 JSSC | A Noise-Coupled Time-Interleaved Delta-Sigma ADC With 4.2 MHz Bandwidth, −98 dB THD, and 79 dB SNDR | 2-channel noise-coupled TI delta-sigma (non-SAR) | 论文卡 |
| TI075 | 2008 JSSC | Highly Interleaved 5-bit, 250-MSample/s, 1.2-mW ADC With Redundant Channels in 65-nm CMOS | 42 physical SAR channels (3×14) with 36 active/6 redundant; shared top-plate sampling | 论文卡 |
| TI076 | 2007 JSSC | A CMOS 15-bit 125-MS/s Time-Interleaved ADC With Digital Background Calibration | 2-channel TI pipeline; shared buffered precharged SHA; 17 radix-2 1.5-bit stages + 2-bit Flash per channel | 论文卡 |
| TI078 | 2006 JSSC | A 1-GS/s 11-bit ADC With 55-dB SNDR, 250-mW Power Realized by a High Bandwidth Scalable Time-Interleaved Architecture | Nyquist-rate main sampler + double-sampled TI pipeline; 4 physical Sub-ADCs / 8 effective phases | 论文卡 |
| TI080 | 2006 JSSC | A 6-GSamples/s Multi-Level Decision Feedback Equalizer Embedded in a 4-Bit Time-Interleaved Pipeline A/D Converter | 10-way TI closed-loop 1.5-bit/stage pipeline; embedded adjustable single-tap multi-level DFE subtracts partial ISI at stage outputs; code overlap plus digital error correction | 论文卡 |
| TI081 | 2026 A-SSCC 2026 | An area-efficient 16×-interleaved 128-GS/s time-domain pipelined-SAR ADC with >60-GHz input bandwidth in 16-nm FinFET | 16-way hierarchical current-integrating sampler + VTC + 3-stage pipelined TDC with last 2-bit SAR | 论文卡 |
| TI084 | 2023 ISSCC 2023 17.4 | A 750mW 24GS/s 12b Time-Interleaved ADC for Direct RF Sampling in Modern Wireless Systems | 8-way front-end S/H × 10 subADC/column = 80 asynchronous SAR subADCs; coarse/fine hybrid CDAC | 论文卡 |
| TI086 | 2019 ISSCC 2019 3.3 | A 5GS/s 158.6mW 12b Passive-Sampling 8×-Interleaved Hybrid ADC | 8-way passive sampling with three-stage 4b/4b/6b dynamic pipelined-SAR slices and two residue amplifiers | 论文卡 |
| TI088 | 2017 ISSCC 2017 16.5 | An 8GS/s Time-Interleaved SAR ADC with Unresolved Decision Detection Achieving −58dBFS Noise and 4GHz Bandwidth in 28nm CMOS | 16×500MS/s 1-bit/cycle synchronous SAR with StrongARM unresolved-decision detection (URD) and split capacitive DAC | 论文卡 |
| TI089 | 2015 JSSC 2015 12 | A 5 GS/s 150 mW 10 b SHA-Less Pipelined/SAR Hybrid ADC for Direct-Sampling Systems in 28 nm CMOS | Two interleaved 2.5b 2.5GS/s MDACs followed by eight 8b 625MS/s SARs; SHA-less pipeline/SAR hybrid | 论文卡 |
| TI092 | 2014 ISSCC 2014 22.3 | A 20GHz-BW 6b 10GS/s 32mW Time-Interleaved SAR ADC with Master T&H in 28nm UTBB FDSOI Technology | 8-way 6b synchronous TI-SAR with single 10GS/s master T&H and charge redistribution to sub-SARs | 论文卡 |
| TI095 | 2013 ISSCC 2013 26.2 | An 11b 3.6GS/s Time-Interleaved SAR ADC in 65nm CMOS | Four bootstrapped front-end T/Hs × sixteen 11b reduced-radix SAR subADCs per quarter (64 total) with central background and per-quarter startup calibration | 论文卡 |
| TI096 | 2013 ISSCC 2013 26.5 | An 8.6ENOB 900MS/s Time-Interleaved 2b/cycle SAR ADC with 1b/cycle Reconfiguration for Error Correction | 2-way 9-bit nonbinary 2b/cycle SAR with switchable 1b/cycle error-correction tail and shared shift register | 论文卡 |

## 输入缓冲、带宽与频率响应（关键词候选 55 条）

| 编号 | 来源 | 题名 | 原表架构 | 核验入口 |
|---|---|---|---|---|
| TI001 | 2026 JSSC | A 40-GS-s 8-bit Time-Interleaved ADC Featuring SFDR-Enhanced Sampling and Power-Efficient Time-Domain Quantization in 28-nm CMOS | TI-GRO | 论文卡 |
| TI002 | 2026 CICC | A Timing-Skew-Free 12-bit 4-GS-s Pipelined TI-SAR ADC with a T-H-Based TI MDAC and a Combined Bit-Weight and Offset Background Calibration | shared-TH-TI-MDAC-SAR | 论文卡 |
| TI003 | 2026 CICC | A RF Sub-Sampling ADC with Hierarchical Sharing Interleaver Achieving >34.5/41dB SNDR/SFDR for Up to 40GHz Ka-Band Inputs | HSI-TI-time-domain | 论文卡 |
| TI005 | 2025 JSSC | A 12.8-GS/s Time-Interleaved Sub-Sampling ADC Front End With 38-GHz Input Bandwidth and >39-dB SNDR for 1–32 GHz in 22-nm FDSOI | single-first-rank-TH-4way | 论文卡 |
| TI006 | 2025 JSSC | A 2-GS-s Time-Interleaved ADC With Embedded Background Calibrations and a Novel Reference Buffer for Reduced Inter-Channel Crosstalk | TI-SAR | 论文卡 |
| TI007 | 2025 ISSCC 2025; JSSC 2025 扩展版 | A 72-GS/s 9b Time-Interleaved Pipeline-SAR ADC Achieving 55.3/49.3-dB SFDR at 20-GHz/Nyquist Inputs in 16-nm FinFET | TI-pipeline-SAR | 论文卡 |
| TI008 | 2025 ISSCC | An 8b 10GS/s 2-Channel Time-Interleaved Pipelined ADC with Concurrent Residue Transfer and Quantization, and Automatic Buffer Power Gating | TI-pipelined | 论文卡 |
| TI009 | 2024 JSSC | A_12-GS_s_12-b_4_Time-Interleaved_ADC_Using_Input-Independent_Timing_Skew_Calibration_With_Global_Dither_Injection_and_Linearized_Input_Buffer | 4路流水ADC，4-bit SAR末级 | 论文卡 |
| TI010 | 2023 JSSC | A 52.5-dB 2× Time-Interleaved 2.8-GS/s SAR ADC With 5-bit/Cycle Time-Domain Quantization and a Compact Signal DAC | 2x-TI-multibit-SAR | 论文卡 |
| TI011 | 2020 JSSC | An 8-Bit 10-GS/s 16× Interpolation-Based Time-Domain ADC With <1.5-ps Uncalibrated Quantization Steps | TI-time-domain | 论文卡 |
| TI017 | 2026 ISSCC | 11.7 A 12b 12GS/s Two-Way Interleaved Pipeline ADC with Integrated Broadband RF VGA in 5nm | 2-way TI pipeline ADC + integrated RF VGA | 论文卡 |
| TI018 | 2026 A-SSCC | A 14b 3GS/s time-interleaved pipelined SAR ADC with a PVT-robust high-gain ring amplifier and hardware-reused inter-stage offset calibration | 4-channel TI two-stage pipelined SAR: 5-bit SAR + 8x closed-loop ringamp + 2-way 10-bit SAR backend | 论文卡 |
| TI019 | 2026 A-SSCC | A 6.4GS/s 10b Pipeline ADC Featuring V2T-Integration-Sampling-Based Ahead Quantization and Frequency-Insensitive Time Skew Calibration | 2-way TI V2T-IS time-domain pipeline ADC | 论文卡 |
| TI022 | 2025 ISSCC | 24.6 A Power- and Area-Efficient 4nm Self-Calibrated 12b/16GS/s Hierarchical Time-Interleaving ADC | 4 THA × 4 sub-ADC；16-way pipeline-SAR，每路5×1.5b MDAC + 7b SAR，MDAC 2×共享 | 论文卡 |
| TI023 | 2025 ISSCC | 24.8 A 12GS/s 9b 16× Time-Interleaved SAR ADC in 16nm FinFET | 16× time-interleaved SAR ADC | 论文卡 |
| TI025 | 2025 A-SSCC | An 800MS/s 13b 2× TI Pipelined SAR ADC Using Rapid Digital Amplification with Residue-Aware Reference | 2-way TI 7b+7b pipelined-SAR, 1-bit overlap, 32× interstage gain; RDA with residue-aware reference | 论文卡 |
| TI027 | 2024 JSSC | Analysis and Design of Wideband Filtering ADCs Using Continuous-Time Pipelining | continuous-time pipelined filtering ADC, 4-way 7-bit TI-SAR backend | 论文卡 |
| TI028 | 2023 JSSC | A 10-mW 10-ENoB 1-GS/s Ring-Amp-Based Pipelined TI-SAR ADC With Split MDAC and Switched Reference Decoupling Capacitor | Pipelined and time-interleaved SAR hybrid ADC | 论文卡 |
| TI029 | 2023 JSSC | A 38-GS/s 7-bit Pipelined-SAR ADC With Speed-Enhanced Bootstrapped Switch and Output Level Shifting Technique in 22-nm FinFET | 32-way TI pipeline-SAR | 论文卡 |
| TI032 | 2021 JSSC | A 4-GS/s 10-ENOB 75-mW Ringamp ADC in 16-nm CMOS With Background Monitoring of Distortion | 4-way TI pipeline；每通道ringamp MDAC；背景SDR失真监测 | 论文卡 |
| TI033 | 2021 JSSC | A 40-MHz Bandwidth 75-dB SNDR Partial-Interleaving SAR-Assisted Noise-Shaping Pipeline ADC | partial interleaved SAR-assisted 1st-order EF-FF noise-shaping pipeline | 论文卡 |
| TI034 | 2021 JSSC | A Fully Dynamic Low-Power Wideband Time-Interleaved Noise-Shaping SAR ADC | Time-interleaved noise-shaping SAR ADC (fully dynamic, CIFF) | 论文卡 |
| TI039 | 2019 JSSC | A 12-b 1-GS/s 31.5-mW Time-Interleaved SAR ADC With Analog HPF-Assisted Skew Calibration and Randomly Sampling Reference ADC | 4× TI pipeline-SAR | 论文卡 |
| TI041 | 2019 JSSC | Design of a 55-nm SiGe BiCMOS 5-bit Time-Interleaved Flash ADC for 64-Gbd 16-QAM Fiberoptics Applications | Two-way 5-bit Flash ADC; antiphase 64-GS/s channels; up to 128 GS/s combined | 论文卡 |
| TI044 | 2018 JSSC | A 69-dB SNDR 300-MS/s Two-Time Interleaved Pipelined SAR ADC in 16-nm CMOS FinFET With Capacitive Reference Stabilization Ewout Martens , Member, IEEE | 2-way pipelined SAR: 6b coarse B1 -> high-accuracy DAC with Caux/Creset -> dynamic residue amplifier -> 8b B2 +2 low-noise decisions; 13.5-bit total quantization level with redundancy | 论文卡 |
| TI046 | 2017 JSSC | A 2-GS/s 8-bit Time-Interleaved SAR ADC for Millimeter-Wave Pulsed Radar Baseband SoC | 16-way TI-SAR + TDAC slope reference foreground timing-skew calibration (coarse tREF + per-lane 64-step fine VDL) | 论文卡 |
| TI048 | 2016 JSSC | A 0.076 mm² 12 b 26.5 mW 600 MS/s 4-Way Interleaved Subranging SAR-ΔΣ ADC With On-Chip Buffer in 28 nm CMOS | TI subranging hybrid: coarse SAR + incremental ΔΣ fine | 论文卡 |
| TI051 | 2016 JSSC | An 11b 450 MS/s Three-Way Time-Interleaved Subranging Pipelined-SAR ADC in 65 nm CMOS | 3-way subranging pipelined SAR with shared 2b Flash/EDC and onchip offset correction | 论文卡 |
| TI052 | 2016 JSSC | Implementation of Low-Power 6–8 b 30–90 GS/s Time-Interleaved ADCs With Optimized Input Bandwidth in 32 nm CMOS | Two distinct chips: 32-way 6-bit inline-demux asynchronous SAR and 64-way 8-bit inline-demux asynchronous SAR | 论文卡 |
| TI054 | 2014 JSSC | A 12 Bit 1.6 GS/s BiCMOS 2×2 Hierarchical Time-Interleaved Pipeline ADC | 2×2层级Pipeline；四路交织；Master/Slave T&H；共享DAC/残差放大器 | 论文卡 |
| TI055 | 2014 JSSC | A 12.8 GS/s Time-Interleaved ADC With 25 GHz Effective Resolution Bandwidth and 4.6 ENOB | 32-way 3-rank hierarchical cascode sampled pseudo-differential SAR | 论文卡 |
| TI056 | 2014 JSSC | A 6 bit 10 GS/s TI-SAR ADC With Low-Overhead Embedded FFE/DFE Equalization for Wireline Receiver Applications | 64-way 6b TI-SAR with CDAC-embedded 2-tap FFE and 1-tap DFE | 论文卡 |
| TI057 | 2014 JSSC | A 69.5 mW 20 GS/s 6b Time-Interleaved ADC With Embedded Time-to-Digital Calibration in 32 nm CMOS SOI | 8路6b Flash + embedded TDC；校准比较器、全局DAC、DLL、片上校准处理器 | 论文卡 |
| TI059 | 2013 JSSC | A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 3 dB Effective Resolution Bandwidth of 1.5 GHz in 65 nm CMOS | 24-way TI-SAR + SAR0/SARt reference channels; per-channel 11-bit radix-1.85 CDAC, 50aF LSB; digital bit-weight/offset LMS and timing LMS | 论文卡 |
| TI063 | 2012 JSSC | A 12-Bit 3 GS/s Pipeline ADC With 0.4 mm² and 500 mW in 40 nm Digital CMOS | Two-way time-interleaved Pipeline ADC; per slice SHA, three 2.5-bit MDAC stages, 6-bit Flash/encoder backend | 论文卡 |
| TI066 | 2011 JSSC | A 12-GS/s 81-mW 5-bit Time-Interleaved Flash ADC With Background Timing Skew Calibration | 8路5b Flash TI-ADC；统计背景skew估计；片上延时修正、片外数字backend | 论文卡 |
| TI068 | 2011 JSSC | A CMOS 6-Bit 16-GS/s Time-Interleaved ADC Using Digital Background Calibration Techniques | 8路6-bit Flash TI-ADC；每路2 GS/s；比较器失调与采样时偏后台校准 | 论文卡 |
| TI070 | 2010 JSSC | A 40 Gs/s Time Interleaved ADC Using SiGe BiCMOS Technology | 全速共享40 GS/s S/H → 4路10 GS/s secondary S/H + 4b Flash | 论文卡 |
| TI072 | 2009 JSSC | A 32 mW 1.25 GS/s 6b 2b/Step SAR ADC in 0.13 µm CMOS | 2-way TI-SAR with shared T/H; each core 3 C-nets/3 comparators, 2-bit per step x3; digital-background offset estimation with analog correction; 2.5GHz SAR clock | 论文卡 |
| TI073 | 2008 JSSC | A 1.35 GS/s, 10 b, 175 mW Time-Interleaved AD Converter in 0.13 µm CMOS | 16-way T/H, each lane two 6b SAR pipeline stages with 16× residue amplification | 论文卡 |
| TI074 | 2008 JSSC | A Noise-Coupled Time-Interleaved Delta-Sigma ADC With 4.2 MHz Bandwidth, −98 dB THD, and 79 dB SNDR | 2-channel noise-coupled TI delta-sigma (non-SAR) | 论文卡 |
| TI076 | 2007 JSSC | A CMOS 15-bit 125-MS/s Time-Interleaved ADC With Digital Background Calibration | 2-channel TI pipeline; shared buffered precharged SHA; 17 radix-2 1.5-bit stages + 2-bit Flash per channel | 论文卡 |
| TI077 | 2007 JSSC | Dual Time-Interleaved Successive Approximation Register ADCs for an Ultra-Wideband Receiver | dual independent I/Q ADCs, each 6-way asynchronous 5-bit TI-SAR | 论文卡 |
| TI078 | 2006 JSSC | A 1-GS/s 11-bit ADC With 55-dB SNDR, 250-mW Power Realized by a High Bandwidth Scalable Time-Interleaved Architecture | Nyquist-rate main sampler + double-sampled TI pipeline; 4 physical Sub-ADCs / 8 effective phases | 论文卡 |
| TI079 | 2006 JSSC | A 10-bit 44-MS/s 20-mW Configurable Time-Interleaved Pipeline ADC for a Dual-Mode 802.11b/Bluetooth Receiver | Configurable dual-mode 2-way TI pipeline; flash and 2x flash-interpolation stages; shared-OpAmp front-end S&H; reference-branch online MDAC calibration | 论文卡 |
| TI081 | 2026 A-SSCC 2026 | An area-efficient 16×-interleaved 128-GS/s time-domain pipelined-SAR ADC with >60-GHz input bandwidth in 16-nm FinFET | 16-way hierarchical current-integrating sampler + VTC + 3-stage pipelined TDC with last 2-bit SAR | 论文卡 |
| TI082 | 2024 ISSCC 2024 9.3 | A 71dB SNDR 200MHz BW Interleaved Pipe-SAR ADC with a Shared Residue Integrating Amplifier Achieving 173dB FoMs | 4× interleaved 6b first-stage SAR + shared continuous ring-amp residue integrator + 4× interleaved 8b second-stage SAR, 2b redundancy and first-order NS | 论文卡 |
| TI083 | 2024 ISSCC 2024 22.4 | A 4.8GS/s 7-ENoB Time-Interleaved SAR ADC with Dither-Based Background Timing-Skew Calibration and Bit-Distribution-Based Background Ping-Pong Comparator Offset Calibration | 4-way 8-bit TI-SAR, PRBS dither injected in input-buffer and separate bit-distribution ping-pong comparator-offset calibration | 论文卡 |
| TI084 | 2023 ISSCC 2023 17.4 | A 750mW 24GS/s 12b Time-Interleaved ADC for Direct RF Sampling in Modern Wireless Systems | 8-way front-end S/H × 10 subADC/column = 80 asynchronous SAR subADCs; coarse/fine hybrid CDAC | 论文卡 |
| TI087 | 2017 ISSCC 2017 16.1 | A 13b 4GS/s Digitally Assisted Dynamic 3-Stage Asynchronous Pipelined-SAR ADC | Two 2GS/s ADC units, each four 500MS/s 3-stage asynchronous pipelined-SAR slices with open-loop integrating residue amplifiers | 论文卡 |
| TI088 | 2017 ISSCC 2017 16.5 | An 8GS/s Time-Interleaved SAR ADC with Unresolved Decision Detection Achieving −58dBFS Noise and 4GHz Bandwidth in 28nm CMOS | 16×500MS/s 1-bit/cycle synchronous SAR with StrongARM unresolved-decision detection (URD) and split capacitive DAC | 论文卡 |
| TI090 | 2015 ISSCC 2015 26.4 | A 21fJ/conv-step 9 ENOB 1.6GS/s 2× Time-Interleaved FATI SAR ADC with Background Offset and Timing-Skew Calibration in 45nm CMOS | Two folding-flash front-end paths (4b each) + six SAR sub-channels each = 12 SAR channels; flash-assisted TI-SAR with TREF skew calibration | 论文卡 |
| TI092 | 2014 ISSCC 2014 22.3 | A 20GHz-BW 6b 10GS/s 32mW Time-Interleaved SAR ADC with Master T&H in 28nm UTBB FDSOI Technology | 8-way 6b synchronous TI-SAR with single 10GS/s master T&H and charge redistribution to sub-SARs | 论文卡 |
| TI093 | 2014 ISSCC 2014 22.5 | A 1.62GS/s Time-Interleaved SAR ADC with Digital Background Mismatch Calibration Achieving Interleaving Spurs Below −70dBFS | 12-way 135MS/s 9b TI-SAR with digital derivative-FIR timing skew, gain and offset background equalization | 论文卡 |
| TI095 | 2013 ISSCC 2013 26.2 | An 11b 3.6GS/s Time-Interleaved SAR ADC in 65nm CMOS | Four bootstrapped front-end T/Hs × sixteen 11b reduced-radix SAR subADCs per quarter (64 total) with central background and per-quarter startup calibration | 论文卡 |

## 时钟、时偏与抖动（关键词候选 53 条）

| 编号 | 来源 | 题名 | 原表架构 | 核验入口 |
|---|---|---|---|---|
| TI001 | 2026 JSSC | A 40-GS-s 8-bit Time-Interleaved ADC Featuring SFDR-Enhanced Sampling and Power-Efficient Time-Domain Quantization in 28-nm CMOS | TI-GRO | 论文卡 |
| TI002 | 2026 CICC | A Timing-Skew-Free 12-bit 4-GS-s Pipelined TI-SAR ADC with a T-H-Based TI MDAC and a Combined Bit-Weight and Offset Background Calibration | shared-TH-TI-MDAC-SAR | 论文卡 |
| TI004 | 2025 JSSC | A 1-GS-s 11-b Time-Interleaved SAR ADC With Robust- Fast- and Accurate Autocorrelation-Based Background Timing-Skew Calibration | TI-SAR | 论文卡 |
| TI005 | 2025 JSSC | A 12.8-GS/s Time-Interleaved Sub-Sampling ADC Front End With 38-GHz Input Bandwidth and >39-dB SNDR for 1–32 GHz in 22-nm FDSOI | single-first-rank-TH-4way | 论文卡 |
| TI008 | 2025 ISSCC | An 8b 10GS/s 2-Channel Time-Interleaved Pipelined ADC with Concurrent Residue Transfer and Quantization, and Automatic Buffer Power Gating | TI-pipelined | 论文卡 |
| TI009 | 2024 JSSC | A_12-GS_s_12-b_4_Time-Interleaved_ADC_Using_Input-Independent_Timing_Skew_Calibration_With_Global_Dither_Injection_and_Linearized_Input_Buffer | 4路流水ADC，4-bit SAR末级 | 论文卡 |
| TI011 | 2020 JSSC | An 8-Bit 10-GS/s 16× Interpolation-Based Time-Domain ADC With <1.5-ps Uncalibrated Quantization Steps | TI-time-domain | 论文卡 |
| TI013 | 2018 JSSC | A 10-bit 2.6-GS/s Time-Interleaved SAR ADC With a Digital-Mixing Timing-Skew Calibration Technique Chin-Yu Lin , Yen-Hsin Wei, and Tai-Cheng Lee , Senior Member, IEEE | TI-SAR | 论文卡 |
| TI014 | 2018 JSSC | A Time-Interleaved 12-b 270-MS/s SAR ADC With Virtual-Timing-Reference Timing-Skew Calibration Scheme Hyun-Wook Kang, Hyeok-Ki Hong, Wan Kim, and Seung-Tak Ryu , Senior Member, IEEE | TI-SAR | 论文卡 |
| TI015 | 2017 JSSC | A 10-b 800-MS/s Time-Interleaved SAR ADC With Fast Variance-Based Timing-Skew Calibration | TI-SAR | 论文卡 |
| TI018 | 2026 A-SSCC | A 14b 3GS/s time-interleaved pipelined SAR ADC with a PVT-robust high-gain ring amplifier and hardware-reused inter-stage offset calibration | 4-channel TI two-stage pipelined SAR: 5-bit SAR + 8x closed-loop ringamp + 2-way 10-bit SAR backend | 论文卡 |
| TI019 | 2026 A-SSCC | A 6.4GS/s 10b Pipeline ADC Featuring V2T-Integration-Sampling-Based Ahead Quantization and Frequency-Insensitive Time Skew Calibration | 2-way TI V2T-IS time-domain pipeline ADC | 论文卡 |
| TI020 | 2026 A-SSCC | A 9.3-bit 1.23-GS/s Time-Interleaved Hybrid ADC with Shared Fine Stage Using Gm-Switching VTC | 4路5-bit粗SAR + 共享5-bit VTC/Flash-TDC细级（0.7-bit redundancy） | 论文卡 |
| TI022 | 2025 ISSCC | 24.6 A Power- and Area-Efficient 4nm Self-Calibrated 12b/16GS/s Hierarchical Time-Interleaving ADC | 4 THA × 4 sub-ADC；16-way pipeline-SAR，每路5×1.5b MDAC + 7b SAR，MDAC 2×共享 | 论文卡 |
| TI023 | 2025 ISSCC | 24.8 A 12GS/s 9b 16× Time-Interleaved SAR ADC in 16nm FinFET | 16× time-interleaved SAR ADC | 论文卡 |
| TI024 | 2025 JSSC | A 5-nm 60-GS-s 7b 64-Way Time Interleaved Partial Loop Unrolled SAR ADC Achieving 35.2dB SNDR up to 32 GHz | 64-way TI partial loop-unrolled SAR sub-ADC | 论文卡 |
| TI025 | 2025 A-SSCC | An 800MS/s 13b 2× TI Pipelined SAR ADC Using Rapid Digital Amplification with Residue-Aware Reference | 2-way TI 7b+7b pipelined-SAR, 1-bit overlap, 32× interstage gain; RDA with residue-aware reference | 论文卡 |
| TI029 | 2023 JSSC | A 38-GS/s 7-bit Pipelined-SAR ADC With Speed-Enhanced Bootstrapped Switch and Output Level Shifting Technique in 22-nm FinFET | 32-way TI pipeline-SAR | 论文卡 |
| TI030 | 2022 JSSC | A 7-Bit Two-Step Flash ADC With Sample-and-Hold Sharing Technique | 双通道TI两步Flash；共享C-DAC采样；coarse Flash + fine VTC/interpolation | 论文卡 |
| TI031 | 2021 JSSC | A 28-nm 10-b 2.2-GS/s 18.2-mW Relative-Prime Time-Interleaved Sub-Ranging SAR ADC With On-Chip Background Skew Calibration | Relative-prime time-interleaved sub-ranging SAR ADC | 论文卡 |
| TI035 | 2020 JSSC | A 1.6-GS/s 12.2-mW Seven-/Eight-Way Split Time-Interleaved SAR ADC Achieving 54.2-dB SNDR With Digital Background Timing Mismatch Calibration | 7/8 split TI-SAR | 论文卡 |
| TI036 | 2020 JSSC | A 5-GS/s 7.2-ENOB Time-Interleaved VCO-Based ADC Achieving 30.5 fJ/cs | 8-way TI VCRO/VCO时间域ADC；片上分段逆映射校正与时偏延迟调整 | 论文卡 |
| TI037 | 2020 JSSC | A Time-Interleaved SAR ADC With Bypass-Based Opportunistic Adaptive Calibration | 8-way bypass-window SAR; variable bit-cycle + opportunistic on-chip comparator offset SCCP calibration | 论文卡 |
| TI039 | 2019 JSSC | A 12-b 1-GS/s 31.5-mW Time-Interleaved SAR ADC With Analog HPF-Assisted Skew Calibration and Randomly Sampling Reference ADC | 4× TI pipeline-SAR | 论文卡 |
| TI042 | 2018 JSSC | A 12-Bit 1.6, 3.2, and 6.4 GS/s 4-b/Cycle Time-Interleaved SAR ADC With Dual Reference Shifting and Interpolation | 32-way 4-b/cycle TI-SAR (DRSI; dual reference shifting and interpolation) | 论文卡 |
| TI043 | 2018 JSSC | A 24–72-GS/s 8-b Time-Interleaved SAR ADC With 2.0–3.3-pJ/Conversion and >30 dB SNDR at Nyquist in 14-nm CMOS FinFET | 16 direct samplers x 4 asynchronous 8b SAR = 64; each SAR uses 8 comparators, 5-bit Cskew sampler-clock tuning | 论文卡 |
| TI046 | 2017 JSSC | A 2-GS/s 8-bit Time-Interleaved SAR ADC for Millimeter-Wave Pulsed Radar Baseband SoC | 16-way TI-SAR + TDAC slope reference foreground timing-skew calibration (coarse tREF + per-lane 64-step fine VDL) | 论文卡 |
| TI047 | 2017 JSSC | A 56-Gb/s PAM4 Wireline Transceiver Using a 32-Way Time-Interleaved SAR ADC in 16-nm FinFET | 56Gb/s PAM4 transceiver RX with 4x7GHz first-stage S/H x8x875MHz sub-ADC =32-way 8b asynchronous TI-SAR; top plate 7b CDAC | 论文卡 |
| TI048 | 2016 JSSC | A 0.076 mm² 12 b 26.5 mW 600 MS/s 4-Way Interleaved Subranging SAR-ΔΣ ADC With On-Chip Buffer in 28 nm CMOS | TI subranging hybrid: coarse SAR + incremental ΔΣ fine | 论文卡 |
| TI049 | 2016 JSSC | A 0.6 V 12 b 10 MS/s Low-Noise Asynchronous SAR-Assisted Time-Interleaved SAR (SATI-SAR) ADC | two Main-ADC time-interleaved asynchronous SATI-SAR assisted by auxiliary SAR | 论文卡 |
| TI052 | 2016 JSSC | Implementation of Low-Power 6–8 b 30–90 GS/s Time-Interleaved ADCs With Optimized Input Bandwidth in 32 nm CMOS | Two distinct chips: 32-way 6-bit inline-demux asynchronous SAR and 64-way 8-bit inline-demux asynchronous SAR | 论文卡 |
| TI053 | 2014 JSSC | A 1 GS/s 10b 18.9 mW Time-Interleaved SAR ADC With Background Timing Skew Calibration | 8-way TI-SAR + 1GS/s full-rate 4-bit Flash timing reference | 论文卡 |
| TI057 | 2014 JSSC | A 69.5 mW 20 GS/s 6b Time-Interleaved ADC With Embedded Time-to-Digital Calibration in 32 nm CMOS SOI | 8路6b Flash + embedded TDC；校准比较器、全局DAC、DLL、片上校准处理器 | 论文卡 |
| TI059 | 2013 JSSC | A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 3 dB Effective Resolution Bandwidth of 1.5 GHz in 65 nm CMOS | 24-way TI-SAR + SAR0/SARt reference channels; per-channel 11-bit radix-1.85 CDAC, 50aF LSB; digital bit-weight/offset LMS and timing LMS | 论文卡 |
| TI063 | 2012 JSSC | A 12-Bit 3 GS/s Pipeline ADC With 0.4 mm² and 500 mW in 40 nm Digital CMOS | Two-way time-interleaved Pipeline ADC; per slice SHA, three 2.5-bit MDAC stages, 6-bit Flash/encoder backend | 论文卡 |
| TI066 | 2011 JSSC | A 12-GS/s 81-mW 5-bit Time-Interleaved Flash ADC With Background Timing Skew Calibration | 8路5b Flash TI-ADC；统计背景skew估计；片上延时修正、片外数字backend | 论文卡 |
| TI067 | 2011 JSSC | A 480 mW 2.6 GS/s 10b Time-Interleaved ADC With 48.5 dB SNDR up to Nyquist in 65 nm CMOS | 4x 650MHz T/H -> 4 QADC x 16 current-steering nonbinary SAR (64 physical); 12 per QADC used for 2.6GS/s, 4 redundant/reorder; startup calibration | 论文卡 |
| TI068 | 2011 JSSC | A CMOS 6-Bit 16-GS/s Time-Interleaved ADC Using Digital Background Calibration Techniques | 8路6-bit Flash TI-ADC；每路2 GS/s；比较器失调与采样时偏后台校准 | 论文卡 |
| TI069 | 2010 JSSC | A 1 GS/s 6 Bit 6.7 mW Successive Approximation ADC Using Asynchronous Processing | 2-way 6b asynchronous SAR with semi-closed loop and metastability correction | 论文卡 |
| TI070 | 2010 JSSC | A 40 Gs/s Time Interleaved ADC Using SiGe BiCMOS Technology | 全速共享40 GS/s S/H → 4路10 GS/s secondary S/H + 4b Flash | 论文卡 |
| TI071 | 2010 JSSC | A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors | 4-channel 11-bit double-sampled pipeline TI-ADC; timing and interchannel memory calibration (digital processing off-chip) | 论文卡 |
| TI073 | 2008 JSSC | A 1.35 GS/s, 10 b, 175 mW Time-Interleaved AD Converter in 0.13 µm CMOS | 16-way T/H, each lane two 6b SAR pipeline stages with 16× residue amplification | 论文卡 |
| TI075 | 2008 JSSC | Highly Interleaved 5-bit, 250-MSample/s, 1.2-mW ADC With Redundant Channels in 65-nm CMOS | 42 physical SAR channels (3×14) with 36 active/6 redundant; shared top-plate sampling | 论文卡 |
| TI077 | 2007 JSSC | Dual Time-Interleaved Successive Approximation Register ADCs for an Ultra-Wideband Receiver | dual independent I/Q ADCs, each 6-way asynchronous 5-bit TI-SAR | 论文卡 |
| TI078 | 2006 JSSC | A 1-GS/s 11-bit ADC With 55-dB SNDR, 250-mW Power Realized by a High Bandwidth Scalable Time-Interleaved Architecture | Nyquist-rate main sampler + double-sampled TI pipeline; 4 physical Sub-ADCs / 8 effective phases | 论文卡 |
| TI080 | 2006 JSSC | A 6-GSamples/s Multi-Level Decision Feedback Equalizer Embedded in a 4-Bit Time-Interleaved Pipeline A/D Converter | 10-way TI closed-loop 1.5-bit/stage pipeline; embedded adjustable single-tap multi-level DFE subtracts partial ISI at stage outputs; code overlap plus digital error correction | 论文卡 |
| TI083 | 2024 ISSCC 2024 22.4 | A 4.8GS/s 7-ENoB Time-Interleaved SAR ADC with Dither-Based Background Timing-Skew Calibration and Bit-Distribution-Based Background Ping-Pong Comparator Offset Calibration | 4-way 8-bit TI-SAR, PRBS dither injected in input-buffer and separate bit-distribution ping-pong comparator-offset calibration | 论文卡 |
| TI084 | 2023 ISSCC 2023 17.4 | A 750mW 24GS/s 12b Time-Interleaved ADC for Direct RF Sampling in Modern Wireless Systems | 8-way front-end S/H × 10 subADC/column = 80 asynchronous SAR subADCs; coarse/fine hybrid CDAC | 论文卡 |
| TI086 | 2019 ISSCC 2019 3.3 | A 5GS/s 158.6mW 12b Passive-Sampling 8×-Interleaved Hybrid ADC | 8-way passive sampling with three-stage 4b/4b/6b dynamic pipelined-SAR slices and two residue amplifiers | 论文卡 |
| TI090 | 2015 ISSCC 2015 26.4 | A 21fJ/conv-step 9 ENOB 1.6GS/s 2× Time-Interleaved FATI SAR ADC with Background Offset and Timing-Skew Calibration in 45nm CMOS | Two folding-flash front-end paths (4b each) + six SAR sub-channels each = 12 SAR channels; flash-assisted TI-SAR with TREF skew calibration | 论文卡 |
| TI091 | 2015 ISSCC 2015 26.7 | A 2.6b/cycle-Architecture-Based 10b 1.7GS/s 15.4mW 4×-Time-Interleaved SAR ADC with a Multistep Hardware-Retirement Technique | 4-way 10b 2.6bit/cycle SAR with SIG-DAC, dual REF-DAC and 5 comparator multistep hardware retirement | 论文卡 |
| TI093 | 2014 ISSCC 2014 22.5 | A 1.62GS/s Time-Interleaved SAR ADC with Digital Background Mismatch Calibration Achieving Interleaving Spurs Below −70dBFS | 12-way 135MS/s 9b TI-SAR with digital derivative-FIR timing skew, gain and offset background equalization | 论文卡 |
| TI095 | 2013 ISSCC 2013 26.2 | An 11b 3.6GS/s Time-Interleaved SAR ADC in 65nm CMOS | Four bootstrapped front-end T/Hs × sixteen 11b reduced-radix SAR subADCs per quarter (64 total) with central background and per-quarter startup calibration | 论文卡 |

## 增益、失调和数字校准（关键词候选 81 条）

| 编号 | 来源 | 题名 | 原表架构 | 核验入口 |
|---|---|---|---|---|
| TI001 | 2026 JSSC | A 40-GS-s 8-bit Time-Interleaved ADC Featuring SFDR-Enhanced Sampling and Power-Efficient Time-Domain Quantization in 28-nm CMOS | TI-GRO | 论文卡 |
| TI002 | 2026 CICC | A Timing-Skew-Free 12-bit 4-GS-s Pipelined TI-SAR ADC with a T-H-Based TI MDAC and a Combined Bit-Weight and Offset Background Calibration | shared-TH-TI-MDAC-SAR | 论文卡 |
| TI003 | 2026 CICC | A RF Sub-Sampling ADC with Hierarchical Sharing Interleaver Achieving >34.5/41dB SNDR/SFDR for Up to 40GHz Ka-Band Inputs | HSI-TI-time-domain | 论文卡 |
| TI004 | 2025 JSSC | A 1-GS-s 11-b Time-Interleaved SAR ADC With Robust- Fast- and Accurate Autocorrelation-Based Background Timing-Skew Calibration | TI-SAR | 论文卡 |
| TI005 | 2025 JSSC | A 12.8-GS/s Time-Interleaved Sub-Sampling ADC Front End With 38-GHz Input Bandwidth and >39-dB SNDR for 1–32 GHz in 22-nm FDSOI | single-first-rank-TH-4way | 论文卡 |
| TI006 | 2025 JSSC | A 2-GS-s Time-Interleaved ADC With Embedded Background Calibrations and a Novel Reference Buffer for Reduced Inter-Channel Crosstalk | TI-SAR | 论文卡 |
| TI007 | 2025 ISSCC 2025; JSSC 2025 扩展版 | A 72-GS/s 9b Time-Interleaved Pipeline-SAR ADC Achieving 55.3/49.3-dB SFDR at 20-GHz/Nyquist Inputs in 16-nm FinFET | TI-pipeline-SAR | 论文卡 |
| TI008 | 2025 ISSCC | An 8b 10GS/s 2-Channel Time-Interleaved Pipelined ADC with Concurrent Residue Transfer and Quantization, and Automatic Buffer Power Gating | TI-pipelined | 论文卡 |
| TI009 | 2024 JSSC | A_12-GS_s_12-b_4_Time-Interleaved_ADC_Using_Input-Independent_Timing_Skew_Calibration_With_Global_Dither_Injection_and_Linearized_Input_Buffer | 4路流水ADC，4-bit SAR末级 | 论文卡 |
| TI010 | 2023 JSSC | A 52.5-dB 2× Time-Interleaved 2.8-GS/s SAR ADC With 5-bit/Cycle Time-Domain Quantization and a Compact Signal DAC | 2x-TI-multibit-SAR | 论文卡 |
| TI011 | 2020 JSSC | An 8-Bit 10-GS/s 16× Interpolation-Based Time-Domain ADC With <1.5-ps Uncalibrated Quantization Steps | TI-time-domain | 论文卡 |
| TI012 | 2019 JSSC | A 56-GS/s 8-bit Time-Interleaved ADC With ENOB and BW Enhancement Techniques in 28-nm CMOS | hierarchical-TI-SAR | 论文卡 |
| TI013 | 2018 JSSC | A 10-bit 2.6-GS/s Time-Interleaved SAR ADC With a Digital-Mixing Timing-Skew Calibration Technique Chin-Yu Lin , Yen-Hsin Wei, and Tai-Cheng Lee , Senior Member, IEEE | TI-SAR | 论文卡 |
| TI014 | 2018 JSSC | A Time-Interleaved 12-b 270-MS/s SAR ADC With Virtual-Timing-Reference Timing-Skew Calibration Scheme Hyun-Wook Kang, Hyeok-Ki Hong, Wan Kim, and Seung-Tak Ryu , Senior Member, IEEE | TI-SAR | 论文卡 |
| TI015 | 2017 JSSC | A 10-b 800-MS/s Time-Interleaved SAR ADC With Fast Variance-Based Timing-Skew Calibration | TI-SAR | 论文卡 |
| TI016 | 2026 集成电路与嵌入式系统（网络首发） | 1-GS/s 八通道 TI-SAR ADC 的设计与宽温特性表征 | 8-channel time-interleaved SAR ADC | 论文卡 |
| TI017 | 2026 ISSCC | 11.7 A 12b 12GS/s Two-Way Interleaved Pipeline ADC with Integrated Broadband RF VGA in 5nm | 2-way TI pipeline ADC + integrated RF VGA | 论文卡 |
| TI018 | 2026 A-SSCC | A 14b 3GS/s time-interleaved pipelined SAR ADC with a PVT-robust high-gain ring amplifier and hardware-reused inter-stage offset calibration | 4-channel TI two-stage pipelined SAR: 5-bit SAR + 8x closed-loop ringamp + 2-way 10-bit SAR backend | 论文卡 |
| TI019 | 2026 A-SSCC | A 6.4GS/s 10b Pipeline ADC Featuring V2T-Integration-Sampling-Based Ahead Quantization and Frequency-Insensitive Time Skew Calibration | 2-way TI V2T-IS time-domain pipeline ADC | 论文卡 |
| TI020 | 2026 A-SSCC | A 9.3-bit 1.23-GS/s Time-Interleaved Hybrid ADC with Shared Fine Stage Using Gm-Switching VTC | 4路5-bit粗SAR + 共享5-bit VTC/Flash-TDC细级（0.7-bit redundancy） | 论文卡 |
| TI021 | 2025 ISSCC | 24.3 A PVT-Robust 2× Interleaved 2.2GS/s ADC with Gated-CCRO-Based Quantizer Shared Across Channels and Steps Achieving >4.5GHz ERBW | 2-way TI gated-CCRO two-step time-domain ADC | 论文卡 |
| TI022 | 2025 ISSCC | 24.6 A Power- and Area-Efficient 4nm Self-Calibrated 12b/16GS/s Hierarchical Time-Interleaving ADC | 4 THA × 4 sub-ADC；16-way pipeline-SAR，每路5×1.5b MDAC + 7b SAR，MDAC 2×共享 | 论文卡 |
| TI023 | 2025 ISSCC | 24.8 A 12GS/s 9b 16× Time-Interleaved SAR ADC in 16nm FinFET | 16× time-interleaved SAR ADC | 论文卡 |
| TI024 | 2025 JSSC | A 5-nm 60-GS-s 7b 64-Way Time Interleaved Partial Loop Unrolled SAR ADC Achieving 35.2dB SNDR up to 32 GHz | 64-way TI partial loop-unrolled SAR sub-ADC | 论文卡 |
| TI025 | 2025 A-SSCC | An 800MS/s 13b 2× TI Pipelined SAR ADC Using Rapid Digital Amplification with Residue-Aware Reference | 2-way TI 7b+7b pipelined-SAR, 1-bit overlap, 32× interstage gain; RDA with residue-aware reference | 论文卡 |
| TI026 | 2024 JSSC | A 6.4-GS/s 1-GHz BW Continuous-Time Pipelined ADC With Time-Interleaved Sub-ADC-DAC Achieving 61.7-dB SNDR in 16-nm FinFET | 连续时间两级流水 ADC；首级双路交织 sub-ADC-DAC；第二级 VCO ADC | 论文卡 |
| TI029 | 2023 JSSC | A 38-GS/s 7-bit Pipelined-SAR ADC With Speed-Enhanced Bootstrapped Switch and Output Level Shifting Technique in 22-nm FinFET | 32-way TI pipeline-SAR | 论文卡 |
| TI030 | 2022 JSSC | A 7-Bit Two-Step Flash ADC With Sample-and-Hold Sharing Technique | 双通道TI两步Flash；共享C-DAC采样；coarse Flash + fine VTC/interpolation | 论文卡 |
| TI031 | 2021 JSSC | A 28-nm 10-b 2.2-GS/s 18.2-mW Relative-Prime Time-Interleaved Sub-Ranging SAR ADC With On-Chip Background Skew Calibration | Relative-prime time-interleaved sub-ranging SAR ADC | 论文卡 |
| TI032 | 2021 JSSC | A 4-GS/s 10-ENOB 75-mW Ringamp ADC in 16-nm CMOS With Background Monitoring of Distortion | 4-way TI pipeline；每通道ringamp MDAC；背景SDR失真监测 | 论文卡 |
| TI033 | 2021 JSSC | A 40-MHz Bandwidth 75-dB SNDR Partial-Interleaving SAR-Assisted Noise-Shaping Pipeline ADC | partial interleaved SAR-assisted 1st-order EF-FF noise-shaping pipeline | 论文卡 |
| TI034 | 2021 JSSC | A Fully Dynamic Low-Power Wideband Time-Interleaved Noise-Shaping SAR ADC | Time-interleaved noise-shaping SAR ADC (fully dynamic, CIFF) | 论文卡 |
| TI035 | 2020 JSSC | A 1.6-GS/s 12.2-mW Seven-/Eight-Way Split Time-Interleaved SAR ADC Achieving 54.2-dB SNDR With Digital Background Timing Mismatch Calibration | 7/8 split TI-SAR | 论文卡 |
| TI036 | 2020 JSSC | A 5-GS/s 7.2-ENOB Time-Interleaved VCO-Based ADC Achieving 30.5 fJ/cs | 8-way TI VCRO/VCO时间域ADC；片上分段逆映射校正与时偏延迟调整 | 论文卡 |
| TI037 | 2020 JSSC | A Time-Interleaved SAR ADC With Bypass-Based Opportunistic Adaptive Calibration | 8-way bypass-window SAR; variable bit-cycle + opportunistic on-chip comparator offset SCCP calibration | 论文卡 |
| TI039 | 2019 JSSC | A 12-b 1-GS/s 31.5-mW Time-Interleaved SAR ADC With Analog HPF-Assisted Skew Calibration and Randomly Sampling Reference ADC | 4× TI pipeline-SAR | 论文卡 |
| TI040 | 2019 JSSC | A Calibration-Free Time-Interleaved Fourth-Order Noise-Shaping SAR ADC | Time-interleaved fourth-order noise-shaping SAR ADC (TINS-SAR) | 论文卡 |
| TI041 | 2019 JSSC | Design of a 55-nm SiGe BiCMOS 5-bit Time-Interleaved Flash ADC for 64-Gbd 16-QAM Fiberoptics Applications | Two-way 5-bit Flash ADC; antiphase 64-GS/s channels; up to 128 GS/s combined | 论文卡 |
| TI042 | 2018 JSSC | A 12-Bit 1.6, 3.2, and 6.4 GS/s 4-b/Cycle Time-Interleaved SAR ADC With Dual Reference Shifting and Interpolation | 32-way 4-b/cycle TI-SAR (DRSI; dual reference shifting and interpolation) | 论文卡 |
| TI043 | 2018 JSSC | A 24–72-GS/s 8-b Time-Interleaved SAR ADC With 2.0–3.3-pJ/Conversion and >30 dB SNDR at Nyquist in 14-nm CMOS FinFET | 16 direct samplers x 4 asynchronous 8b SAR = 64; each SAR uses 8 comparators, 5-bit Cskew sampler-clock tuning | 论文卡 |
| TI044 | 2018 JSSC | A 69-dB SNDR 300-MS/s Two-Time Interleaved Pipelined SAR ADC in 16-nm CMOS FinFET With Capacitive Reference Stabilization Ewout Martens , Member, IEEE | 2-way pipelined SAR: 6b coarse B1 -> high-accuracy DAC with Caux/Creset -> dynamic residue amplifier -> 8b B2 +2 low-noise decisions; 13.5-bit total quantization level with redundancy | 论文卡 |
| TI045 | 2018 JSSC | A Two-Way Interleaved 7-b 2.4-GS/s 1-Then-2 b/Cycle SAR ADC With Background Offset Calibration | 2-way 7-bit 1-then-2 b/cycle SAR with PRS and background offset calibration | 论文卡 |
| TI046 | 2017 JSSC | A 2-GS/s 8-bit Time-Interleaved SAR ADC for Millimeter-Wave Pulsed Radar Baseband SoC | 16-way TI-SAR + TDAC slope reference foreground timing-skew calibration (coarse tREF + per-lane 64-step fine VDL) | 论文卡 |
| TI047 | 2017 JSSC | A 56-Gb/s PAM4 Wireline Transceiver Using a 32-Way Time-Interleaved SAR ADC in 16-nm FinFET | 56Gb/s PAM4 transceiver RX with 4x7GHz first-stage S/H x8x875MHz sub-ADC =32-way 8b asynchronous TI-SAR; top plate 7b CDAC | 论文卡 |
| TI050 | 2016 JSSC | A 6 b 5 GS/s 4 Interleaved 3 b/Cycle SAR ADC | 4× TI 3 b/cycle SAR | 论文卡 |
| TI051 | 2016 JSSC | An 11b 450 MS/s Three-Way Time-Interleaved Subranging Pipelined-SAR ADC in 65 nm CMOS | 3-way subranging pipelined SAR with shared 2b Flash/EDC and onchip offset correction | 论文卡 |
| TI052 | 2016 JSSC | Implementation of Low-Power 6–8 b 30–90 GS/s Time-Interleaved ADCs With Optimized Input Bandwidth in 32 nm CMOS | Two distinct chips: 32-way 6-bit inline-demux asynchronous SAR and 64-way 8-bit inline-demux asynchronous SAR | 论文卡 |
| TI053 | 2014 JSSC | A 1 GS/s 10b 18.9 mW Time-Interleaved SAR ADC With Background Timing Skew Calibration | 8-way TI-SAR + 1GS/s full-rate 4-bit Flash timing reference | 论文卡 |
| TI054 | 2014 JSSC | A 12 Bit 1.6 GS/s BiCMOS 2×2 Hierarchical Time-Interleaved Pipeline ADC | 2×2层级Pipeline；四路交织；Master/Slave T&H；共享DAC/残差放大器 | 论文卡 |
| TI055 | 2014 JSSC | A 12.8 GS/s Time-Interleaved ADC With 25 GHz Effective Resolution Bandwidth and 4.6 ENOB | 32-way 3-rank hierarchical cascode sampled pseudo-differential SAR | 论文卡 |
| TI057 | 2014 JSSC | A 69.5 mW 20 GS/s 6b Time-Interleaved ADC With Embedded Time-to-Digital Calibration in 32 nm CMOS SOI | 8路6b Flash + embedded TDC；校准比较器、全局DAC、DLL、片上校准处理器 | 论文卡 |
| TI058 | 2014 JSSC | An 8 Bit 4 GS/s 120 mW CMOS ADC | Four-way time-interleaved Pipeline ADC; 4-bit first stage, seven 1.5-bit stages, 2-bit final stage | 论文卡 |
| TI059 | 2013 JSSC | A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 3 dB Effective Resolution Bandwidth of 1.5 GHz in 65 nm CMOS | 24-way TI-SAR + SAR0/SARt reference channels; per-channel 11-bit radix-1.85 CDAC, 50aF LSB; digital bit-weight/offset LMS and timing LMS | 论文卡 |
| TI061 | 2013 JSSC | A Reconfigurable 1 GSps to 250 MSps, 7-bit to 9-bit Highly Time-Interleaved Counter ADC with Low Power Comparator Design | 128-channel time-interleaved counter/ramp ADC; shared rotating figure-of-eight resistor-ring ramp; bottom-plate ramping | 论文卡 |
| TI062 | 2012 JSSC | A 0.47–1.6 mW 5-bit 0.5–1 GS/s Time-Interleaved SAR ADC for Low-Power UWB Radios | 16way 5bit asynchronous SAR with self-reset comparator and 400aF unit CDAC | 论文卡 |
| TI063 | 2012 JSSC | A 12-Bit 3 GS/s Pipeline ADC With 0.4 mm² and 500 mW in 40 nm Digital CMOS | Two-way time-interleaved Pipeline ADC; per slice SHA, three 2.5-bit MDAC stages, 6-bit Flash/encoder backend | 论文卡 |
| TI064 | 2012 JSSC | A 40-mW 7-bit 2.2-GS/s Time-Interleaved Subranging CMOS ADC for Low-Power Gigabit Wireless Communications | 4-way TI subranging; full-rate main THA + 4×550-MS/s sub-ADCs; 4-bit CADC + 4-bit FADC with 1-bit overlap | 论文卡 |
| TI065 | 2011 JSSC | A 0.8-mW 5-bit 250-MS/s Time-Interleaved Asynchronous Digital Slope ADC | 2-way TI asynchronous digital-slope ADC; two 5-bit 125-MS/s channels at 0°/180°; 44-cell delay-line ramp + switched-capacitor DAC + continuous-time comparator | 论文卡 |
| TI066 | 2011 JSSC | A 12-GS/s 81-mW 5-bit Time-Interleaved Flash ADC With Background Timing Skew Calibration | 8路5b Flash TI-ADC；统计背景skew估计；片上延时修正、片外数字backend | 论文卡 |
| TI067 | 2011 JSSC | A 480 mW 2.6 GS/s 10b Time-Interleaved ADC With 48.5 dB SNDR up to Nyquist in 65 nm CMOS | 4x 650MHz T/H -> 4 QADC x 16 current-steering nonbinary SAR (64 physical); 12 per QADC used for 2.6GS/s, 4 redundant/reorder; startup calibration | 论文卡 |
| TI068 | 2011 JSSC | A CMOS 6-Bit 16-GS/s Time-Interleaved ADC Using Digital Background Calibration Techniques | 8路6-bit Flash TI-ADC；每路2 GS/s；比较器失调与采样时偏后台校准 | 论文卡 |
| TI069 | 2010 JSSC | A 1 GS/s 6 Bit 6.7 mW Successive Approximation ADC Using Asynchronous Processing | 2-way 6b asynchronous SAR with semi-closed loop and metastability correction | 论文卡 |
| TI071 | 2010 JSSC | A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors | 4-channel 11-bit double-sampled pipeline TI-ADC; timing and interchannel memory calibration (digital processing off-chip) | 论文卡 |
| TI072 | 2009 JSSC | A 32 mW 1.25 GS/s 6b 2b/Step SAR ADC in 0.13 µm CMOS | 2-way TI-SAR with shared T/H; each core 3 C-nets/3 comparators, 2-bit per step x3; digital-background offset estimation with analog correction; 2.5GHz SAR clock | 论文卡 |
| TI073 | 2008 JSSC | A 1.35 GS/s, 10 b, 175 mW Time-Interleaved AD Converter in 0.13 µm CMOS | 16-way T/H, each lane two 6b SAR pipeline stages with 16× residue amplification | 论文卡 |
| TI074 | 2008 JSSC | A Noise-Coupled Time-Interleaved Delta-Sigma ADC With 4.2 MHz Bandwidth, −98 dB THD, and 79 dB SNDR | 2-channel noise-coupled TI delta-sigma (non-SAR) | 论文卡 |
| TI076 | 2007 JSSC | A CMOS 15-bit 125-MS/s Time-Interleaved ADC With Digital Background Calibration | 2-channel TI pipeline; shared buffered precharged SHA; 17 radix-2 1.5-bit stages + 2-bit Flash per channel | 论文卡 |
| TI078 | 2006 JSSC | A 1-GS/s 11-bit ADC With 55-dB SNDR, 250-mW Power Realized by a High Bandwidth Scalable Time-Interleaved Architecture | Nyquist-rate main sampler + double-sampled TI pipeline; 4 physical Sub-ADCs / 8 effective phases | 论文卡 |
| TI079 | 2006 JSSC | A 10-bit 44-MS/s 20-mW Configurable Time-Interleaved Pipeline ADC for a Dual-Mode 802.11b/Bluetooth Receiver | Configurable dual-mode 2-way TI pipeline; flash and 2x flash-interpolation stages; shared-OpAmp front-end S&H; reference-branch online MDAC calibration | 论文卡 |
| TI080 | 2006 JSSC | A 6-GSamples/s Multi-Level Decision Feedback Equalizer Embedded in a 4-Bit Time-Interleaved Pipeline A/D Converter | 10-way TI closed-loop 1.5-bit/stage pipeline; embedded adjustable single-tap multi-level DFE subtracts partial ISI at stage outputs; code overlap plus digital error correction | 论文卡 |
| TI083 | 2024 ISSCC 2024 22.4 | A 4.8GS/s 7-ENoB Time-Interleaved SAR ADC with Dither-Based Background Timing-Skew Calibration and Bit-Distribution-Based Background Ping-Pong Comparator Offset Calibration | 4-way 8-bit TI-SAR, PRBS dither injected in input-buffer and separate bit-distribution ping-pong comparator-offset calibration | 论文卡 |
| TI084 | 2023 ISSCC 2023 17.4 | A 750mW 24GS/s 12b Time-Interleaved ADC for Direct RF Sampling in Modern Wireless Systems | 8-way front-end S/H × 10 subADC/column = 80 asynchronous SAR subADCs; coarse/fine hybrid CDAC | 论文卡 |
| TI087 | 2017 ISSCC 2017 16.1 | A 13b 4GS/s Digitally Assisted Dynamic 3-Stage Asynchronous Pipelined-SAR ADC | Two 2GS/s ADC units, each four 500MS/s 3-stage asynchronous pipelined-SAR slices with open-loop integrating residue amplifiers | 论文卡 |
| TI090 | 2015 ISSCC 2015 26.4 | A 21fJ/conv-step 9 ENOB 1.6GS/s 2× Time-Interleaved FATI SAR ADC with Background Offset and Timing-Skew Calibration in 45nm CMOS | Two folding-flash front-end paths (4b each) + six SAR sub-channels each = 12 SAR channels; flash-assisted TI-SAR with TREF skew calibration | 论文卡 |
| TI091 | 2015 ISSCC 2015 26.7 | A 2.6b/cycle-Architecture-Based 10b 1.7GS/s 15.4mW 4×-Time-Interleaved SAR ADC with a Multistep Hardware-Retirement Technique | 4-way 10b 2.6bit/cycle SAR with SIG-DAC, dual REF-DAC and 5 comparator multistep hardware retirement | 论文卡 |
| TI092 | 2014 ISSCC 2014 22.3 | A 20GHz-BW 6b 10GS/s 32mW Time-Interleaved SAR ADC with Master T&H in 28nm UTBB FDSOI Technology | 8-way 6b synchronous TI-SAR with single 10GS/s master T&H and charge redistribution to sub-SARs | 论文卡 |
| TI093 | 2014 ISSCC 2014 22.5 | A 1.62GS/s Time-Interleaved SAR ADC with Digital Background Mismatch Calibration Achieving Interleaving Spurs Below −70dBFS | 12-way 135MS/s 9b TI-SAR with digital derivative-FIR timing skew, gain and offset background equalization | 论文卡 |
| TI094 | 2014 JSSC 2014 12 | A 1.5mW 68dB SNDR 80MS/s 2× Interleaved Pipelined SAR ADC in 28nm CMOS | Two interleaved 2-stage pipelined SAR converters with integrator-based residue amplifier and background calibration | 论文卡 |
| TI095 | 2013 ISSCC 2013 26.2 | An 11b 3.6GS/s Time-Interleaved SAR ADC in 65nm CMOS | Four bootstrapped front-end T/Hs × sixteen 11b reduced-radix SAR subADCs per quarter (64 total) with central background and per-quarter startup calibration | 论文卡 |
| TI096 | 2013 ISSCC 2013 26.5 | An 8.6ENOB 900MS/s Time-Interleaved 2b/cycle SAR ADC with 1b/cycle Reconfiguration for Error Correction | 2-way 9-bit nonbinary 2b/cycle SAR with switchable 1b/cycle error-correction tail and shared shift register | 论文卡 |
| TI097 | 2012 ISSCC 2012 27.5 | A 1.7mW 11b 250MS/s 2× Interleaved Fully Dynamic Pipelined SAR ADC in 40nm Digital CMOS | Two interleaved 6b coarse + dynamic residue integrator + 7b fine SAR with factor-2 interstage/bit redundancy | 论文卡 |

## 参考网络与串扰（关键词候选 26 条）

| 编号 | 来源 | 题名 | 原表架构 | 核验入口 |
|---|---|---|---|---|
| TI006 | 2025 JSSC | A 2-GS-s Time-Interleaved ADC With Embedded Background Calibrations and a Novel Reference Buffer for Reduced Inter-Channel Crosstalk | TI-SAR | 论文卡 |
| TI013 | 2018 JSSC | A 10-bit 2.6-GS/s Time-Interleaved SAR ADC With a Digital-Mixing Timing-Skew Calibration Technique Chin-Yu Lin , Yen-Hsin Wei, and Tai-Cheng Lee , Senior Member, IEEE | TI-SAR | 论文卡 |
| TI014 | 2018 JSSC | A Time-Interleaved 12-b 270-MS/s SAR ADC With Virtual-Timing-Reference Timing-Skew Calibration Scheme Hyun-Wook Kang, Hyeok-Ki Hong, Wan Kim, and Seung-Tak Ryu , Senior Member, IEEE | TI-SAR | 论文卡 |
| TI017 | 2026 ISSCC | 11.7 A 12b 12GS/s Two-Way Interleaved Pipeline ADC with Integrated Broadband RF VGA in 5nm | 2-way TI pipeline ADC + integrated RF VGA | 论文卡 |
| TI018 | 2026 A-SSCC | A 14b 3GS/s time-interleaved pipelined SAR ADC with a PVT-robust high-gain ring amplifier and hardware-reused inter-stage offset calibration | 4-channel TI two-stage pipelined SAR: 5-bit SAR + 8x closed-loop ringamp + 2-way 10-bit SAR backend | 论文卡 |
| TI022 | 2025 ISSCC | 24.6 A Power- and Area-Efficient 4nm Self-Calibrated 12b/16GS/s Hierarchical Time-Interleaving ADC | 4 THA × 4 sub-ADC；16-way pipeline-SAR，每路5×1.5b MDAC + 7b SAR，MDAC 2×共享 | 论文卡 |
| TI023 | 2025 ISSCC | 24.8 A 12GS/s 9b 16× Time-Interleaved SAR ADC in 16nm FinFET | 16× time-interleaved SAR ADC | 论文卡 |
| TI025 | 2025 A-SSCC | An 800MS/s 13b 2× TI Pipelined SAR ADC Using Rapid Digital Amplification with Residue-Aware Reference | 2-way TI 7b+7b pipelined-SAR, 1-bit overlap, 32× interstage gain; RDA with residue-aware reference | 论文卡 |
| TI028 | 2023 JSSC | A 10-mW 10-ENoB 1-GS/s Ring-Amp-Based Pipelined TI-SAR ADC With Split MDAC and Switched Reference Decoupling Capacitor | Pipelined and time-interleaved SAR hybrid ADC | 论文卡 |
| TI039 | 2019 JSSC | A 12-b 1-GS/s 31.5-mW Time-Interleaved SAR ADC With Analog HPF-Assisted Skew Calibration and Randomly Sampling Reference ADC | 4× TI pipeline-SAR | 论文卡 |
| TI040 | 2019 JSSC | A Calibration-Free Time-Interleaved Fourth-Order Noise-Shaping SAR ADC | Time-interleaved fourth-order noise-shaping SAR ADC (TINS-SAR) | 论文卡 |
| TI042 | 2018 JSSC | A 12-Bit 1.6, 3.2, and 6.4 GS/s 4-b/Cycle Time-Interleaved SAR ADC With Dual Reference Shifting and Interpolation | 32-way 4-b/cycle TI-SAR (DRSI; dual reference shifting and interpolation) | 论文卡 |
| TI044 | 2018 JSSC | A 69-dB SNDR 300-MS/s Two-Time Interleaved Pipelined SAR ADC in 16-nm CMOS FinFET With Capacitive Reference Stabilization Ewout Martens , Member, IEEE | 2-way pipelined SAR: 6b coarse B1 -> high-accuracy DAC with Caux/Creset -> dynamic residue amplifier -> 8b B2 +2 low-noise decisions; 13.5-bit total quantization level with redundancy | 论文卡 |
| TI046 | 2017 JSSC | A 2-GS/s 8-bit Time-Interleaved SAR ADC for Millimeter-Wave Pulsed Radar Baseband SoC | 16-way TI-SAR + TDAC slope reference foreground timing-skew calibration (coarse tREF + per-lane 64-step fine VDL) | 论文卡 |
| TI051 | 2016 JSSC | An 11b 450 MS/s Three-Way Time-Interleaved Subranging Pipelined-SAR ADC in 65 nm CMOS | 3-way subranging pipelined SAR with shared 2b Flash/EDC and onchip offset correction | 论文卡 |
| TI053 | 2014 JSSC | A 1 GS/s 10b 18.9 mW Time-Interleaved SAR ADC With Background Timing Skew Calibration | 8-way TI-SAR + 1GS/s full-rate 4-bit Flash timing reference | 论文卡 |
| TI059 | 2013 JSSC | A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 3 dB Effective Resolution Bandwidth of 1.5 GHz in 65 nm CMOS | 24-way TI-SAR + SAR0/SARt reference channels; per-channel 11-bit radix-1.85 CDAC, 50aF LSB; digital bit-weight/offset LMS and timing LMS | 论文卡 |
| TI060 | 2013 JSSC | A 2.3 mW 10-bit 170 MS/s Two-Step Binary-Search Assisted Time-Interleaved SAR ADC | shared two-step binary search coarse frontend + two interleaved 6b fine SAR | 论文卡 |
| TI063 | 2012 JSSC | A 12-Bit 3 GS/s Pipeline ADC With 0.4 mm² and 500 mW in 40 nm Digital CMOS | Two-way time-interleaved Pipeline ADC; per slice SHA, three 2.5-bit MDAC stages, 6-bit Flash/encoder backend | 论文卡 |
| TI072 | 2009 JSSC | A 32 mW 1.25 GS/s 6b 2b/Step SAR ADC in 0.13 µm CMOS | 2-way TI-SAR with shared T/H; each core 3 C-nets/3 comparators, 2-bit per step x3; digital-background offset estimation with analog correction; 2.5GHz SAR clock | 论文卡 |
| TI076 | 2007 JSSC | A CMOS 15-bit 125-MS/s Time-Interleaved ADC With Digital Background Calibration | 2-channel TI pipeline; shared buffered precharged SHA; 17 radix-2 1.5-bit stages + 2-bit Flash per channel | 论文卡 |
| TI078 | 2006 JSSC | A 1-GS/s 11-bit ADC With 55-dB SNDR, 250-mW Power Realized by a High Bandwidth Scalable Time-Interleaved Architecture | Nyquist-rate main sampler + double-sampled TI pipeline; 4 physical Sub-ADCs / 8 effective phases | 论文卡 |
| TI079 | 2006 JSSC | A 10-bit 44-MS/s 20-mW Configurable Time-Interleaved Pipeline ADC for a Dual-Mode 802.11b/Bluetooth Receiver | Configurable dual-mode 2-way TI pipeline; flash and 2x flash-interpolation stages; shared-OpAmp front-end S&H; reference-branch online MDAC calibration | 论文卡 |
| TI080 | 2006 JSSC | A 6-GSamples/s Multi-Level Decision Feedback Equalizer Embedded in a 4-Bit Time-Interleaved Pipeline A/D Converter | 10-way TI closed-loop 1.5-bit/stage pipeline; embedded adjustable single-tap multi-level DFE subtracts partial ISI at stage outputs; code overlap plus digital error correction | 论文卡 |
| TI089 | 2015 JSSC 2015 12 | A 5 GS/s 150 mW 10 b SHA-Less Pipelined/SAR Hybrid ADC for Direct-Sampling Systems in 28 nm CMOS | Two interleaved 2.5b 2.5GS/s MDACs followed by eight 8b 625MS/s SARs; SHA-less pipeline/SAR hybrid | 论文卡 |
| TI094 | 2014 JSSC 2014 12 | A 1.5mW 68dB SNDR 80MS/s 2× Interleaved Pipelined SAR ADC in 28nm CMOS | Two interleaved 2-stage pipelined SAR converters with integrator-based residue amplifier and background calibration | 论文卡 |

## 比较器与逐次量化（关键词候选 80 条）

| 编号 | 来源 | 题名 | 原表架构 | 核验入口 |
|---|---|---|---|---|
| TI002 | 2026 CICC | A Timing-Skew-Free 12-bit 4-GS-s Pipelined TI-SAR ADC with a T-H-Based TI MDAC and a Combined Bit-Weight and Offset Background Calibration | shared-TH-TI-MDAC-SAR | 论文卡 |
| TI004 | 2025 JSSC | A 1-GS-s 11-b Time-Interleaved SAR ADC With Robust- Fast- and Accurate Autocorrelation-Based Background Timing-Skew Calibration | TI-SAR | 论文卡 |
| TI006 | 2025 JSSC | A 2-GS-s Time-Interleaved ADC With Embedded Background Calibrations and a Novel Reference Buffer for Reduced Inter-Channel Crosstalk | TI-SAR | 论文卡 |
| TI007 | 2025 ISSCC 2025; JSSC 2025 扩展版 | A 72-GS/s 9b Time-Interleaved Pipeline-SAR ADC Achieving 55.3/49.3-dB SFDR at 20-GHz/Nyquist Inputs in 16-nm FinFET | TI-pipeline-SAR | 论文卡 |
| TI008 | 2025 ISSCC | An 8b 10GS/s 2-Channel Time-Interleaved Pipelined ADC with Concurrent Residue Transfer and Quantization, and Automatic Buffer Power Gating | TI-pipelined | 论文卡 |
| TI009 | 2024 JSSC | A_12-GS_s_12-b_4_Time-Interleaved_ADC_Using_Input-Independent_Timing_Skew_Calibration_With_Global_Dither_Injection_and_Linearized_Input_Buffer | 4路流水ADC，4-bit SAR末级 | 论文卡 |
| TI010 | 2023 JSSC | A 52.5-dB 2× Time-Interleaved 2.8-GS/s SAR ADC With 5-bit/Cycle Time-Domain Quantization and a Compact Signal DAC | 2x-TI-multibit-SAR | 论文卡 |
| TI012 | 2019 JSSC | A 56-GS/s 8-bit Time-Interleaved ADC With ENOB and BW Enhancement Techniques in 28-nm CMOS | hierarchical-TI-SAR | 论文卡 |
| TI013 | 2018 JSSC | A 10-bit 2.6-GS/s Time-Interleaved SAR ADC With a Digital-Mixing Timing-Skew Calibration Technique Chin-Yu Lin , Yen-Hsin Wei, and Tai-Cheng Lee , Senior Member, IEEE | TI-SAR | 论文卡 |
| TI014 | 2018 JSSC | A Time-Interleaved 12-b 270-MS/s SAR ADC With Virtual-Timing-Reference Timing-Skew Calibration Scheme Hyun-Wook Kang, Hyeok-Ki Hong, Wan Kim, and Seung-Tak Ryu , Senior Member, IEEE | TI-SAR | 论文卡 |
| TI015 | 2017 JSSC | A 10-b 800-MS/s Time-Interleaved SAR ADC With Fast Variance-Based Timing-Skew Calibration | TI-SAR | 论文卡 |
| TI016 | 2026 集成电路与嵌入式系统（网络首发） | 1-GS/s 八通道 TI-SAR ADC 的设计与宽温特性表征 | 8-channel time-interleaved SAR ADC | 论文卡 |
| TI018 | 2026 A-SSCC | A 14b 3GS/s time-interleaved pipelined SAR ADC with a PVT-robust high-gain ring amplifier and hardware-reused inter-stage offset calibration | 4-channel TI two-stage pipelined SAR: 5-bit SAR + 8x closed-loop ringamp + 2-way 10-bit SAR backend | 论文卡 |
| TI020 | 2026 A-SSCC | A 9.3-bit 1.23-GS/s Time-Interleaved Hybrid ADC with Shared Fine Stage Using Gm-Switching VTC | 4路5-bit粗SAR + 共享5-bit VTC/Flash-TDC细级（0.7-bit redundancy） | 论文卡 |
| TI022 | 2025 ISSCC | 24.6 A Power- and Area-Efficient 4nm Self-Calibrated 12b/16GS/s Hierarchical Time-Interleaving ADC | 4 THA × 4 sub-ADC；16-way pipeline-SAR，每路5×1.5b MDAC + 7b SAR，MDAC 2×共享 | 论文卡 |
| TI023 | 2025 ISSCC | 24.8 A 12GS/s 9b 16× Time-Interleaved SAR ADC in 16nm FinFET | 16× time-interleaved SAR ADC | 论文卡 |
| TI024 | 2025 JSSC | A 5-nm 60-GS-s 7b 64-Way Time Interleaved Partial Loop Unrolled SAR ADC Achieving 35.2dB SNDR up to 32 GHz | 64-way TI partial loop-unrolled SAR sub-ADC | 论文卡 |
| TI025 | 2025 A-SSCC | An 800MS/s 13b 2× TI Pipelined SAR ADC Using Rapid Digital Amplification with Residue-Aware Reference | 2-way TI 7b+7b pipelined-SAR, 1-bit overlap, 32× interstage gain; RDA with residue-aware reference | 论文卡 |
| TI027 | 2024 JSSC | Analysis and Design of Wideband Filtering ADCs Using Continuous-Time Pipelining | continuous-time pipelined filtering ADC, 4-way 7-bit TI-SAR backend | 论文卡 |
| TI028 | 2023 JSSC | A 10-mW 10-ENoB 1-GS/s Ring-Amp-Based Pipelined TI-SAR ADC With Split MDAC and Switched Reference Decoupling Capacitor | Pipelined and time-interleaved SAR hybrid ADC | 论文卡 |
| TI029 | 2023 JSSC | A 38-GS/s 7-bit Pipelined-SAR ADC With Speed-Enhanced Bootstrapped Switch and Output Level Shifting Technique in 22-nm FinFET | 32-way TI pipeline-SAR | 论文卡 |
| TI031 | 2021 JSSC | A 28-nm 10-b 2.2-GS/s 18.2-mW Relative-Prime Time-Interleaved Sub-Ranging SAR ADC With On-Chip Background Skew Calibration | Relative-prime time-interleaved sub-ranging SAR ADC | 论文卡 |
| TI033 | 2021 JSSC | A 40-MHz Bandwidth 75-dB SNDR Partial-Interleaving SAR-Assisted Noise-Shaping Pipeline ADC | partial interleaved SAR-assisted 1st-order EF-FF noise-shaping pipeline | 论文卡 |
| TI034 | 2021 JSSC | A Fully Dynamic Low-Power Wideband Time-Interleaved Noise-Shaping SAR ADC | Time-interleaved noise-shaping SAR ADC (fully dynamic, CIFF) | 论文卡 |
| TI035 | 2020 JSSC | A 1.6-GS/s 12.2-mW Seven-/Eight-Way Split Time-Interleaved SAR ADC Achieving 54.2-dB SNDR With Digital Background Timing Mismatch Calibration | 7/8 split TI-SAR | 论文卡 |
| TI036 | 2020 JSSC | A 5-GS/s 7.2-ENOB Time-Interleaved VCO-Based ADC Achieving 30.5 fJ/cs | 8-way TI VCRO/VCO时间域ADC；片上分段逆映射校正与时偏延迟调整 | 论文卡 |
| TI037 | 2020 JSSC | A Time-Interleaved SAR ADC With Bypass-Based Opportunistic Adaptive Calibration | 8-way bypass-window SAR; variable bit-cycle + opportunistic on-chip comparator offset SCCP calibration | 论文卡 |
| TI038 | 2023 IEEE ASID | A 10GS/s 7b Time-Interleaved Time-Domain ADC with Speed-Enhanced Bootstrapped Switch | 4-way 2.5GS/s VTC+7-bit SAR-TDC time-domain ADC (simulation only) | 论文卡 |
| TI039 | 2019 JSSC | A 12-b 1-GS/s 31.5-mW Time-Interleaved SAR ADC With Analog HPF-Assisted Skew Calibration and Randomly Sampling Reference ADC | 4× TI pipeline-SAR | 论文卡 |
| TI040 | 2019 JSSC | A Calibration-Free Time-Interleaved Fourth-Order Noise-Shaping SAR ADC | Time-interleaved fourth-order noise-shaping SAR ADC (TINS-SAR) | 论文卡 |
| TI041 | 2019 JSSC | Design of a 55-nm SiGe BiCMOS 5-bit Time-Interleaved Flash ADC for 64-Gbd 16-QAM Fiberoptics Applications | Two-way 5-bit Flash ADC; antiphase 64-GS/s channels; up to 128 GS/s combined | 论文卡 |
| TI042 | 2018 JSSC | A 12-Bit 1.6, 3.2, and 6.4 GS/s 4-b/Cycle Time-Interleaved SAR ADC With Dual Reference Shifting and Interpolation | 32-way 4-b/cycle TI-SAR (DRSI; dual reference shifting and interpolation) | 论文卡 |
| TI043 | 2018 JSSC | A 24–72-GS/s 8-b Time-Interleaved SAR ADC With 2.0–3.3-pJ/Conversion and >30 dB SNDR at Nyquist in 14-nm CMOS FinFET | 16 direct samplers x 4 asynchronous 8b SAR = 64; each SAR uses 8 comparators, 5-bit Cskew sampler-clock tuning | 论文卡 |
| TI044 | 2018 JSSC | A 69-dB SNDR 300-MS/s Two-Time Interleaved Pipelined SAR ADC in 16-nm CMOS FinFET With Capacitive Reference Stabilization Ewout Martens , Member, IEEE | 2-way pipelined SAR: 6b coarse B1 -> high-accuracy DAC with Caux/Creset -> dynamic residue amplifier -> 8b B2 +2 low-noise decisions; 13.5-bit total quantization level with redundancy | 论文卡 |
| TI045 | 2018 JSSC | A Two-Way Interleaved 7-b 2.4-GS/s 1-Then-2 b/Cycle SAR ADC With Background Offset Calibration | 2-way 7-bit 1-then-2 b/cycle SAR with PRS and background offset calibration | 论文卡 |
| TI046 | 2017 JSSC | A 2-GS/s 8-bit Time-Interleaved SAR ADC for Millimeter-Wave Pulsed Radar Baseband SoC | 16-way TI-SAR + TDAC slope reference foreground timing-skew calibration (coarse tREF + per-lane 64-step fine VDL) | 论文卡 |
| TI047 | 2017 JSSC | A 56-Gb/s PAM4 Wireline Transceiver Using a 32-Way Time-Interleaved SAR ADC in 16-nm FinFET | 56Gb/s PAM4 transceiver RX with 4x7GHz first-stage S/H x8x875MHz sub-ADC =32-way 8b asynchronous TI-SAR; top plate 7b CDAC | 论文卡 |
| TI048 | 2016 JSSC | A 0.076 mm² 12 b 26.5 mW 600 MS/s 4-Way Interleaved Subranging SAR-ΔΣ ADC With On-Chip Buffer in 28 nm CMOS | TI subranging hybrid: coarse SAR + incremental ΔΣ fine | 论文卡 |
| TI049 | 2016 JSSC | A 0.6 V 12 b 10 MS/s Low-Noise Asynchronous SAR-Assisted Time-Interleaved SAR (SATI-SAR) ADC | two Main-ADC time-interleaved asynchronous SATI-SAR assisted by auxiliary SAR | 论文卡 |
| TI050 | 2016 JSSC | A 6 b 5 GS/s 4 Interleaved 3 b/Cycle SAR ADC | 4× TI 3 b/cycle SAR | 论文卡 |
| TI051 | 2016 JSSC | An 11b 450 MS/s Three-Way Time-Interleaved Subranging Pipelined-SAR ADC in 65 nm CMOS | 3-way subranging pipelined SAR with shared 2b Flash/EDC and onchip offset correction | 论文卡 |
| TI052 | 2016 JSSC | Implementation of Low-Power 6–8 b 30–90 GS/s Time-Interleaved ADCs With Optimized Input Bandwidth in 32 nm CMOS | Two distinct chips: 32-way 6-bit inline-demux asynchronous SAR and 64-way 8-bit inline-demux asynchronous SAR | 论文卡 |
| TI053 | 2014 JSSC | A 1 GS/s 10b 18.9 mW Time-Interleaved SAR ADC With Background Timing Skew Calibration | 8-way TI-SAR + 1GS/s full-rate 4-bit Flash timing reference | 论文卡 |
| TI055 | 2014 JSSC | A 12.8 GS/s Time-Interleaved ADC With 25 GHz Effective Resolution Bandwidth and 4.6 ENOB | 32-way 3-rank hierarchical cascode sampled pseudo-differential SAR | 论文卡 |
| TI056 | 2014 JSSC | A 6 bit 10 GS/s TI-SAR ADC With Low-Overhead Embedded FFE/DFE Equalization for Wireline Receiver Applications | 64-way 6b TI-SAR with CDAC-embedded 2-tap FFE and 1-tap DFE | 论文卡 |
| TI057 | 2014 JSSC | A 69.5 mW 20 GS/s 6b Time-Interleaved ADC With Embedded Time-to-Digital Calibration in 32 nm CMOS SOI | 8路6b Flash + embedded TDC；校准比较器、全局DAC、DLL、片上校准处理器 | 论文卡 |
| TI058 | 2014 JSSC | An 8 Bit 4 GS/s 120 mW CMOS ADC | Four-way time-interleaved Pipeline ADC; 4-bit first stage, seven 1.5-bit stages, 2-bit final stage | 论文卡 |
| TI059 | 2013 JSSC | A 2.8 GS/s 44.6 mW Time-Interleaved ADC Achieving 50.9 dB SNDR and 3 dB Effective Resolution Bandwidth of 1.5 GHz in 65 nm CMOS | 24-way TI-SAR + SAR0/SARt reference channels; per-channel 11-bit radix-1.85 CDAC, 50aF LSB; digital bit-weight/offset LMS and timing LMS | 论文卡 |
| TI060 | 2013 JSSC | A 2.3 mW 10-bit 170 MS/s Two-Step Binary-Search Assisted Time-Interleaved SAR ADC | shared two-step binary search coarse frontend + two interleaved 6b fine SAR | 论文卡 |
| TI061 | 2013 JSSC | A Reconfigurable 1 GSps to 250 MSps, 7-bit to 9-bit Highly Time-Interleaved Counter ADC with Low Power Comparator Design | 128-channel time-interleaved counter/ramp ADC; shared rotating figure-of-eight resistor-ring ramp; bottom-plate ramping | 论文卡 |
| TI062 | 2012 JSSC | A 0.47–1.6 mW 5-bit 0.5–1 GS/s Time-Interleaved SAR ADC for Low-Power UWB Radios | 16way 5bit asynchronous SAR with self-reset comparator and 400aF unit CDAC | 论文卡 |
| TI063 | 2012 JSSC | A 12-Bit 3 GS/s Pipeline ADC With 0.4 mm² and 500 mW in 40 nm Digital CMOS | Two-way time-interleaved Pipeline ADC; per slice SHA, three 2.5-bit MDAC stages, 6-bit Flash/encoder backend | 论文卡 |
| TI064 | 2012 JSSC | A 40-mW 7-bit 2.2-GS/s Time-Interleaved Subranging CMOS ADC for Low-Power Gigabit Wireless Communications | 4-way TI subranging; full-rate main THA + 4×550-MS/s sub-ADCs; 4-bit CADC + 4-bit FADC with 1-bit overlap | 论文卡 |
| TI065 | 2011 JSSC | A 0.8-mW 5-bit 250-MS/s Time-Interleaved Asynchronous Digital Slope ADC | 2-way TI asynchronous digital-slope ADC; two 5-bit 125-MS/s channels at 0°/180°; 44-cell delay-line ramp + switched-capacitor DAC + continuous-time comparator | 论文卡 |
| TI067 | 2011 JSSC | A 480 mW 2.6 GS/s 10b Time-Interleaved ADC With 48.5 dB SNDR up to Nyquist in 65 nm CMOS | 4x 650MHz T/H -> 4 QADC x 16 current-steering nonbinary SAR (64 physical); 12 per QADC used for 2.6GS/s, 4 redundant/reorder; startup calibration | 论文卡 |
| TI068 | 2011 JSSC | A CMOS 6-Bit 16-GS/s Time-Interleaved ADC Using Digital Background Calibration Techniques | 8路6-bit Flash TI-ADC；每路2 GS/s；比较器失调与采样时偏后台校准 | 论文卡 |
| TI069 | 2010 JSSC | A 1 GS/s 6 Bit 6.7 mW Successive Approximation ADC Using Asynchronous Processing | 2-way 6b asynchronous SAR with semi-closed loop and metastability correction | 论文卡 |
| TI072 | 2009 JSSC | A 32 mW 1.25 GS/s 6b 2b/Step SAR ADC in 0.13 µm CMOS | 2-way TI-SAR with shared T/H; each core 3 C-nets/3 comparators, 2-bit per step x3; digital-background offset estimation with analog correction; 2.5GHz SAR clock | 论文卡 |
| TI073 | 2008 JSSC | A 1.35 GS/s, 10 b, 175 mW Time-Interleaved AD Converter in 0.13 µm CMOS | 16-way T/H, each lane two 6b SAR pipeline stages with 16× residue amplification | 论文卡 |
| TI074 | 2008 JSSC | A Noise-Coupled Time-Interleaved Delta-Sigma ADC With 4.2 MHz Bandwidth, −98 dB THD, and 79 dB SNDR | 2-channel noise-coupled TI delta-sigma (non-SAR) | 论文卡 |
| TI075 | 2008 JSSC | Highly Interleaved 5-bit, 250-MSample/s, 1.2-mW ADC With Redundant Channels in 65-nm CMOS | 42 physical SAR channels (3×14) with 36 active/6 redundant; shared top-plate sampling | 论文卡 |
| TI077 | 2007 JSSC | Dual Time-Interleaved Successive Approximation Register ADCs for an Ultra-Wideband Receiver | dual independent I/Q ADCs, each 6-way asynchronous 5-bit TI-SAR | 论文卡 |
| TI079 | 2006 JSSC | A 10-bit 44-MS/s 20-mW Configurable Time-Interleaved Pipeline ADC for a Dual-Mode 802.11b/Bluetooth Receiver | Configurable dual-mode 2-way TI pipeline; flash and 2x flash-interpolation stages; shared-OpAmp front-end S&H; reference-branch online MDAC calibration | 论文卡 |
| TI081 | 2026 A-SSCC 2026 | An area-efficient 16×-interleaved 128-GS/s time-domain pipelined-SAR ADC with >60-GHz input bandwidth in 16-nm FinFET | 16-way hierarchical current-integrating sampler + VTC + 3-stage pipelined TDC with last 2-bit SAR | 论文卡 |
| TI082 | 2024 ISSCC 2024 9.3 | A 71dB SNDR 200MHz BW Interleaved Pipe-SAR ADC with a Shared Residue Integrating Amplifier Achieving 173dB FoMs | 4× interleaved 6b first-stage SAR + shared continuous ring-amp residue integrator + 4× interleaved 8b second-stage SAR, 2b redundancy and first-order NS | 论文卡 |
| TI083 | 2024 ISSCC 2024 22.4 | A 4.8GS/s 7-ENoB Time-Interleaved SAR ADC with Dither-Based Background Timing-Skew Calibration and Bit-Distribution-Based Background Ping-Pong Comparator Offset Calibration | 4-way 8-bit TI-SAR, PRBS dither injected in input-buffer and separate bit-distribution ping-pong comparator-offset calibration | 论文卡 |
| TI084 | 2023 ISSCC 2023 17.4 | A 750mW 24GS/s 12b Time-Interleaved ADC for Direct RF Sampling in Modern Wireless Systems | 8-way front-end S/H × 10 subADC/column = 80 asynchronous SAR subADCs; coarse/fine hybrid CDAC | 论文卡 |
| TI085 | 2021 ISSCC 2021 27.5 | An 80MHz-BW 640MS/s Time-Interleaved Passive Noise-Shaping SAR ADC in 22nm FDSOI Process | Two-channel coarse/fine TI-NS-SAR with shared fine stage and passive cross-channel residue transfer | 论文卡 |
| TI086 | 2019 ISSCC 2019 3.3 | A 5GS/s 158.6mW 12b Passive-Sampling 8×-Interleaved Hybrid ADC | 8-way passive sampling with three-stage 4b/4b/6b dynamic pipelined-SAR slices and two residue amplifiers | 论文卡 |
| TI087 | 2017 ISSCC 2017 16.1 | A 13b 4GS/s Digitally Assisted Dynamic 3-Stage Asynchronous Pipelined-SAR ADC | Two 2GS/s ADC units, each four 500MS/s 3-stage asynchronous pipelined-SAR slices with open-loop integrating residue amplifiers | 论文卡 |
| TI088 | 2017 ISSCC 2017 16.5 | An 8GS/s Time-Interleaved SAR ADC with Unresolved Decision Detection Achieving −58dBFS Noise and 4GHz Bandwidth in 28nm CMOS | 16×500MS/s 1-bit/cycle synchronous SAR with StrongARM unresolved-decision detection (URD) and split capacitive DAC | 论文卡 |
| TI089 | 2015 JSSC 2015 12 | A 5 GS/s 150 mW 10 b SHA-Less Pipelined/SAR Hybrid ADC for Direct-Sampling Systems in 28 nm CMOS | Two interleaved 2.5b 2.5GS/s MDACs followed by eight 8b 625MS/s SARs; SHA-less pipeline/SAR hybrid | 论文卡 |
| TI090 | 2015 ISSCC 2015 26.4 | A 21fJ/conv-step 9 ENOB 1.6GS/s 2× Time-Interleaved FATI SAR ADC with Background Offset and Timing-Skew Calibration in 45nm CMOS | Two folding-flash front-end paths (4b each) + six SAR sub-channels each = 12 SAR channels; flash-assisted TI-SAR with TREF skew calibration | 论文卡 |
| TI091 | 2015 ISSCC 2015 26.7 | A 2.6b/cycle-Architecture-Based 10b 1.7GS/s 15.4mW 4×-Time-Interleaved SAR ADC with a Multistep Hardware-Retirement Technique | 4-way 10b 2.6bit/cycle SAR with SIG-DAC, dual REF-DAC and 5 comparator multistep hardware retirement | 论文卡 |
| TI092 | 2014 ISSCC 2014 22.3 | A 20GHz-BW 6b 10GS/s 32mW Time-Interleaved SAR ADC with Master T&H in 28nm UTBB FDSOI Technology | 8-way 6b synchronous TI-SAR with single 10GS/s master T&H and charge redistribution to sub-SARs | 论文卡 |
| TI093 | 2014 ISSCC 2014 22.5 | A 1.62GS/s Time-Interleaved SAR ADC with Digital Background Mismatch Calibration Achieving Interleaving Spurs Below −70dBFS | 12-way 135MS/s 9b TI-SAR with digital derivative-FIR timing skew, gain and offset background equalization | 论文卡 |
| TI094 | 2014 JSSC 2014 12 | A 1.5mW 68dB SNDR 80MS/s 2× Interleaved Pipelined SAR ADC in 28nm CMOS | Two interleaved 2-stage pipelined SAR converters with integrator-based residue amplifier and background calibration | 论文卡 |
| TI095 | 2013 ISSCC 2013 26.2 | An 11b 3.6GS/s Time-Interleaved SAR ADC in 65nm CMOS | Four bootstrapped front-end T/Hs × sixteen 11b reduced-radix SAR subADCs per quarter (64 total) with central background and per-quarter startup calibration | 论文卡 |
| TI096 | 2013 ISSCC 2013 26.5 | An 8.6ENOB 900MS/s Time-Interleaved 2b/cycle SAR ADC with 1b/cycle Reconfiguration for Error Correction | 2-way 9-bit nonbinary 2b/cycle SAR with switchable 1b/cycle error-correction tail and shared shift register | 论文卡 |
| TI097 | 2012 ISSCC 2012 27.5 | A 1.7mW 11b 250MS/s 2× Interleaved Fully Dynamic Pipelined SAR ADC in 40nm Digital CMOS | Two interleaved 6b coarse + dynamic residue integrator + 7b fine SAR with factor-2 interstage/bit redundancy | 论文卡 |

## 流水级、残差与噪声整形（关键词候选 40 条）

| 编号 | 来源 | 题名 | 原表架构 | 核验入口 |
|---|---|---|---|---|
| TI002 | 2026 CICC | A Timing-Skew-Free 12-bit 4-GS-s Pipelined TI-SAR ADC with a T-H-Based TI MDAC and a Combined Bit-Weight and Offset Background Calibration | shared-TH-TI-MDAC-SAR | 论文卡 |
| TI007 | 2025 ISSCC 2025; JSSC 2025 扩展版 | A 72-GS/s 9b Time-Interleaved Pipeline-SAR ADC Achieving 55.3/49.3-dB SFDR at 20-GHz/Nyquist Inputs in 16-nm FinFET | TI-pipeline-SAR | 论文卡 |
| TI008 | 2025 ISSCC | An 8b 10GS/s 2-Channel Time-Interleaved Pipelined ADC with Concurrent Residue Transfer and Quantization, and Automatic Buffer Power Gating | TI-pipelined | 论文卡 |
| TI009 | 2024 JSSC | A_12-GS_s_12-b_4_Time-Interleaved_ADC_Using_Input-Independent_Timing_Skew_Calibration_With_Global_Dither_Injection_and_Linearized_Input_Buffer | 4路流水ADC，4-bit SAR末级 | 论文卡 |
| TI011 | 2020 JSSC | An 8-Bit 10-GS/s 16× Interpolation-Based Time-Domain ADC With <1.5-ps Uncalibrated Quantization Steps | TI-time-domain | 论文卡 |
| TI017 | 2026 ISSCC | 11.7 A 12b 12GS/s Two-Way Interleaved Pipeline ADC with Integrated Broadband RF VGA in 5nm | 2-way TI pipeline ADC + integrated RF VGA | 论文卡 |
| TI018 | 2026 A-SSCC | A 14b 3GS/s time-interleaved pipelined SAR ADC with a PVT-robust high-gain ring amplifier and hardware-reused inter-stage offset calibration | 4-channel TI two-stage pipelined SAR: 5-bit SAR + 8x closed-loop ringamp + 2-way 10-bit SAR backend | 论文卡 |
| TI019 | 2026 A-SSCC | A 6.4GS/s 10b Pipeline ADC Featuring V2T-Integration-Sampling-Based Ahead Quantization and Frequency-Insensitive Time Skew Calibration | 2-way TI V2T-IS time-domain pipeline ADC | 论文卡 |
| TI020 | 2026 A-SSCC | A 9.3-bit 1.23-GS/s Time-Interleaved Hybrid ADC with Shared Fine Stage Using Gm-Switching VTC | 4路5-bit粗SAR + 共享5-bit VTC/Flash-TDC细级（0.7-bit redundancy） | 论文卡 |
| TI022 | 2025 ISSCC | 24.6 A Power- and Area-Efficient 4nm Self-Calibrated 12b/16GS/s Hierarchical Time-Interleaving ADC | 4 THA × 4 sub-ADC；16-way pipeline-SAR，每路5×1.5b MDAC + 7b SAR，MDAC 2×共享 | 论文卡 |
| TI025 | 2025 A-SSCC | An 800MS/s 13b 2× TI Pipelined SAR ADC Using Rapid Digital Amplification with Residue-Aware Reference | 2-way TI 7b+7b pipelined-SAR, 1-bit overlap, 32× interstage gain; RDA with residue-aware reference | 论文卡 |
| TI026 | 2024 JSSC | A 6.4-GS/s 1-GHz BW Continuous-Time Pipelined ADC With Time-Interleaved Sub-ADC-DAC Achieving 61.7-dB SNDR in 16-nm FinFET | 连续时间两级流水 ADC；首级双路交织 sub-ADC-DAC；第二级 VCO ADC | 论文卡 |
| TI027 | 2024 JSSC | Analysis and Design of Wideband Filtering ADCs Using Continuous-Time Pipelining | continuous-time pipelined filtering ADC, 4-way 7-bit TI-SAR backend | 论文卡 |
| TI028 | 2023 JSSC | A 10-mW 10-ENoB 1-GS/s Ring-Amp-Based Pipelined TI-SAR ADC With Split MDAC and Switched Reference Decoupling Capacitor | Pipelined and time-interleaved SAR hybrid ADC | 论文卡 |
| TI029 | 2023 JSSC | A 38-GS/s 7-bit Pipelined-SAR ADC With Speed-Enhanced Bootstrapped Switch and Output Level Shifting Technique in 22-nm FinFET | 32-way TI pipeline-SAR | 论文卡 |
| TI030 | 2022 JSSC | A 7-Bit Two-Step Flash ADC With Sample-and-Hold Sharing Technique | 双通道TI两步Flash；共享C-DAC采样；coarse Flash + fine VTC/interpolation | 论文卡 |
| TI032 | 2021 JSSC | A 4-GS/s 10-ENOB 75-mW Ringamp ADC in 16-nm CMOS With Background Monitoring of Distortion | 4-way TI pipeline；每通道ringamp MDAC；背景SDR失真监测 | 论文卡 |
| TI033 | 2021 JSSC | A 40-MHz Bandwidth 75-dB SNDR Partial-Interleaving SAR-Assisted Noise-Shaping Pipeline ADC | partial interleaved SAR-assisted 1st-order EF-FF noise-shaping pipeline | 论文卡 |
| TI034 | 2021 JSSC | A Fully Dynamic Low-Power Wideband Time-Interleaved Noise-Shaping SAR ADC | Time-interleaved noise-shaping SAR ADC (fully dynamic, CIFF) | 论文卡 |
| TI039 | 2019 JSSC | A 12-b 1-GS/s 31.5-mW Time-Interleaved SAR ADC With Analog HPF-Assisted Skew Calibration and Randomly Sampling Reference ADC | 4× TI pipeline-SAR | 论文卡 |
| TI040 | 2019 JSSC | A Calibration-Free Time-Interleaved Fourth-Order Noise-Shaping SAR ADC | Time-interleaved fourth-order noise-shaping SAR ADC (TINS-SAR) | 论文卡 |
| TI044 | 2018 JSSC | A 69-dB SNDR 300-MS/s Two-Time Interleaved Pipelined SAR ADC in 16-nm CMOS FinFET With Capacitive Reference Stabilization Ewout Martens , Member, IEEE | 2-way pipelined SAR: 6b coarse B1 -> high-accuracy DAC with Caux/Creset -> dynamic residue amplifier -> 8b B2 +2 low-noise decisions; 13.5-bit total quantization level with redundancy | 论文卡 |
| TI051 | 2016 JSSC | An 11b 450 MS/s Three-Way Time-Interleaved Subranging Pipelined-SAR ADC in 65 nm CMOS | 3-way subranging pipelined SAR with shared 2b Flash/EDC and onchip offset correction | 论文卡 |
| TI054 | 2014 JSSC | A 12 Bit 1.6 GS/s BiCMOS 2×2 Hierarchical Time-Interleaved Pipeline ADC | 2×2层级Pipeline；四路交织；Master/Slave T&H；共享DAC/残差放大器 | 论文卡 |
| TI058 | 2014 JSSC | An 8 Bit 4 GS/s 120 mW CMOS ADC | Four-way time-interleaved Pipeline ADC; 4-bit first stage, seven 1.5-bit stages, 2-bit final stage | 论文卡 |
| TI063 | 2012 JSSC | A 12-Bit 3 GS/s Pipeline ADC With 0.4 mm² and 500 mW in 40 nm Digital CMOS | Two-way time-interleaved Pipeline ADC; per slice SHA, three 2.5-bit MDAC stages, 6-bit Flash/encoder backend | 论文卡 |
| TI071 | 2010 JSSC | A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors | 4-channel 11-bit double-sampled pipeline TI-ADC; timing and interchannel memory calibration (digital processing off-chip) | 论文卡 |
| TI073 | 2008 JSSC | A 1.35 GS/s, 10 b, 175 mW Time-Interleaved AD Converter in 0.13 µm CMOS | 16-way T/H, each lane two 6b SAR pipeline stages with 16× residue amplification | 论文卡 |
| TI076 | 2007 JSSC | A CMOS 15-bit 125-MS/s Time-Interleaved ADC With Digital Background Calibration | 2-channel TI pipeline; shared buffered precharged SHA; 17 radix-2 1.5-bit stages + 2-bit Flash per channel | 论文卡 |
| TI078 | 2006 JSSC | A 1-GS/s 11-bit ADC With 55-dB SNDR, 250-mW Power Realized by a High Bandwidth Scalable Time-Interleaved Architecture | Nyquist-rate main sampler + double-sampled TI pipeline; 4 physical Sub-ADCs / 8 effective phases | 论文卡 |
| TI079 | 2006 JSSC | A 10-bit 44-MS/s 20-mW Configurable Time-Interleaved Pipeline ADC for a Dual-Mode 802.11b/Bluetooth Receiver | Configurable dual-mode 2-way TI pipeline; flash and 2x flash-interpolation stages; shared-OpAmp front-end S&H; reference-branch online MDAC calibration | 论文卡 |
| TI080 | 2006 JSSC | A 6-GSamples/s Multi-Level Decision Feedback Equalizer Embedded in a 4-Bit Time-Interleaved Pipeline A/D Converter | 10-way TI closed-loop 1.5-bit/stage pipeline; embedded adjustable single-tap multi-level DFE subtracts partial ISI at stage outputs; code overlap plus digital error correction | 论文卡 |
| TI081 | 2026 A-SSCC 2026 | An area-efficient 16×-interleaved 128-GS/s time-domain pipelined-SAR ADC with >60-GHz input bandwidth in 16-nm FinFET | 16-way hierarchical current-integrating sampler + VTC + 3-stage pipelined TDC with last 2-bit SAR | 论文卡 |
| TI082 | 2024 ISSCC 2024 9.3 | A 71dB SNDR 200MHz BW Interleaved Pipe-SAR ADC with a Shared Residue Integrating Amplifier Achieving 173dB FoMs | 4× interleaved 6b first-stage SAR + shared continuous ring-amp residue integrator + 4× interleaved 8b second-stage SAR, 2b redundancy and first-order NS | 论文卡 |
| TI085 | 2021 ISSCC 2021 27.5 | An 80MHz-BW 640MS/s Time-Interleaved Passive Noise-Shaping SAR ADC in 22nm FDSOI Process | Two-channel coarse/fine TI-NS-SAR with shared fine stage and passive cross-channel residue transfer | 论文卡 |
| TI086 | 2019 ISSCC 2019 3.3 | A 5GS/s 158.6mW 12b Passive-Sampling 8×-Interleaved Hybrid ADC | 8-way passive sampling with three-stage 4b/4b/6b dynamic pipelined-SAR slices and two residue amplifiers | 论文卡 |
| TI087 | 2017 ISSCC 2017 16.1 | A 13b 4GS/s Digitally Assisted Dynamic 3-Stage Asynchronous Pipelined-SAR ADC | Two 2GS/s ADC units, each four 500MS/s 3-stage asynchronous pipelined-SAR slices with open-loop integrating residue amplifiers | 论文卡 |
| TI089 | 2015 JSSC 2015 12 | A 5 GS/s 150 mW 10 b SHA-Less Pipelined/SAR Hybrid ADC for Direct-Sampling Systems in 28 nm CMOS | Two interleaved 2.5b 2.5GS/s MDACs followed by eight 8b 625MS/s SARs; SHA-less pipeline/SAR hybrid | 论文卡 |
| TI094 | 2014 JSSC 2014 12 | A 1.5mW 68dB SNDR 80MS/s 2× Interleaved Pipelined SAR ADC in 28nm CMOS | Two interleaved 2-stage pipelined SAR converters with integrator-based residue amplifier and background calibration | 论文卡 |
| TI097 | 2012 ISSCC 2012 27.5 | A 1.7mW 11b 250MS/s 2× Interleaved Fully Dynamic Pipelined SAR ADC in 40nm Digital CMOS | Two interleaved 6b coarse + dynamic residue integrator + 7b fine SAR with factor-2 interstage/bit redundancy | 论文卡 |

## 时间域 VTC、TDC、振荡器（关键词候选 12 条）

| 编号 | 来源 | 题名 | 原表架构 | 核验入口 |
|---|---|---|---|---|
| TI001 | 2026 JSSC | A 40-GS-s 8-bit Time-Interleaved ADC Featuring SFDR-Enhanced Sampling and Power-Efficient Time-Domain Quantization in 28-nm CMOS | TI-GRO | 论文卡 |
| TI003 | 2026 CICC | A RF Sub-Sampling ADC with Hierarchical Sharing Interleaver Achieving >34.5/41dB SNDR/SFDR for Up to 40GHz Ka-Band Inputs | HSI-TI-time-domain | 论文卡 |
| TI010 | 2023 JSSC | A 52.5-dB 2× Time-Interleaved 2.8-GS/s SAR ADC With 5-bit/Cycle Time-Domain Quantization and a Compact Signal DAC | 2x-TI-multibit-SAR | 论文卡 |
| TI011 | 2020 JSSC | An 8-Bit 10-GS/s 16× Interpolation-Based Time-Domain ADC With <1.5-ps Uncalibrated Quantization Steps | TI-time-domain | 论文卡 |
| TI019 | 2026 A-SSCC | A 6.4GS/s 10b Pipeline ADC Featuring V2T-Integration-Sampling-Based Ahead Quantization and Frequency-Insensitive Time Skew Calibration | 2-way TI V2T-IS time-domain pipeline ADC | 论文卡 |
| TI020 | 2026 A-SSCC | A 9.3-bit 1.23-GS/s Time-Interleaved Hybrid ADC with Shared Fine Stage Using Gm-Switching VTC | 4路5-bit粗SAR + 共享5-bit VTC/Flash-TDC细级（0.7-bit redundancy） | 论文卡 |
| TI021 | 2025 ISSCC | 24.3 A PVT-Robust 2× Interleaved 2.2GS/s ADC with Gated-CCRO-Based Quantizer Shared Across Channels and Steps Achieving >4.5GHz ERBW | 2-way TI gated-CCRO two-step time-domain ADC | 论文卡 |
| TI030 | 2022 JSSC | A 7-Bit Two-Step Flash ADC With Sample-and-Hold Sharing Technique | 双通道TI两步Flash；共享C-DAC采样；coarse Flash + fine VTC/interpolation | 论文卡 |
| TI036 | 2020 JSSC | A 5-GS/s 7.2-ENOB Time-Interleaved VCO-Based ADC Achieving 30.5 fJ/cs | 8-way TI VCRO/VCO时间域ADC；片上分段逆映射校正与时偏延迟调整 | 论文卡 |
| TI038 | 2023 IEEE ASID | A 10GS/s 7b Time-Interleaved Time-Domain ADC with Speed-Enhanced Bootstrapped Switch | 4-way 2.5GS/s VTC+7-bit SAR-TDC time-domain ADC (simulation only) | 论文卡 |
| TI057 | 2014 JSSC | A 69.5 mW 20 GS/s 6b Time-Interleaved ADC With Embedded Time-to-Digital Calibration in 32 nm CMOS SOI | 8路6b Flash + embedded TDC；校准比较器、全局DAC、DLL、片上校准处理器 | 论文卡 |
| TI081 | 2026 A-SSCC 2026 | An area-efficient 16×-interleaved 128-GS/s time-domain pipelined-SAR ADC with >60-GHz input bandwidth in 16-nm FinFET | 16-way hierarchical current-integrating sampler + VTC + 3-stage pipelined TDC with last 2-bit SAR | 论文卡 |

## 接收链路与均衡（关键词候选 7 条）

| 编号 | 来源 | 题名 | 原表架构 | 核验入口 |
|---|---|---|---|---|
| TI011 | 2020 JSSC | An 8-Bit 10-GS/s 16× Interpolation-Based Time-Domain ADC With <1.5-ps Uncalibrated Quantization Steps | TI-time-domain | 论文卡 |
| TI047 | 2017 JSSC | A 56-Gb/s PAM4 Wireline Transceiver Using a 32-Way Time-Interleaved SAR ADC in 16-nm FinFET | 56Gb/s PAM4 transceiver RX with 4x7GHz first-stage S/H x8x875MHz sub-ADC =32-way 8b asynchronous TI-SAR; top plate 7b CDAC | 论文卡 |
| TI056 | 2014 JSSC | A 6 bit 10 GS/s TI-SAR ADC With Low-Overhead Embedded FFE/DFE Equalization for Wireline Receiver Applications | 64-way 6b TI-SAR with CDAC-embedded 2-tap FFE and 1-tap DFE | 论文卡 |
| TI077 | 2007 JSSC | Dual Time-Interleaved Successive Approximation Register ADCs for an Ultra-Wideband Receiver | dual independent I/Q ADCs, each 6-way asynchronous 5-bit TI-SAR | 论文卡 |
| TI079 | 2006 JSSC | A 10-bit 44-MS/s 20-mW Configurable Time-Interleaved Pipeline ADC for a Dual-Mode 802.11b/Bluetooth Receiver | Configurable dual-mode 2-way TI pipeline; flash and 2x flash-interpolation stages; shared-OpAmp front-end S&H; reference-branch online MDAC calibration | 论文卡 |
| TI080 | 2006 JSSC | A 6-GSamples/s Multi-Level Decision Feedback Equalizer Embedded in a 4-Bit Time-Interleaved Pipeline A/D Converter | 10-way TI closed-loop 1.5-bit/stage pipeline; embedded adjustable single-tap multi-level DFE subtracts partial ISI at stage outputs; code overlap plus digital error correction | 论文卡 |
| TI093 | 2014 ISSCC 2014 22.5 | A 1.62GS/s Time-Interleaved SAR ADC with Digital Background Mismatch Calibration Achieving Interleaving Spurs Below −70dBFS | 12-way 135MS/s 9b TI-SAR with digital derivative-FIR timing skew, gain and offset background equalization | 论文卡 |

## 需要继续补的证据

- 37 份首页无文本 PDF 与约 1030 个低文字页是历史待核队列；这里未声称完成。
- 不按 SNDR 或功耗直接排名；校准是否片上、FFT 条件、输入频率和电源边界可能不同。
- 同篇会议稿和扩展期刊稿以及参考文献页归属需单独核对。

生成脚本：`电路结构库/工具/build_subject_index_20261118.py`；数据：`wiki/meta/TI-ADC_论文总表_20261104.tsv`。
