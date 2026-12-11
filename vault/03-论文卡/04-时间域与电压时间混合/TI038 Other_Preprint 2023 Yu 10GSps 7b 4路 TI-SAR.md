---
measurement_kind: "simulation only, no verified silicon spectra"
sim_sfdr_db: 50.08
review_stage: "visually_verified_key_original_pdf_pages_not_full_paper"
type: paper
status: 核心图文已读
created: 2026-11-04
venue: "IEEE ASID 2023"
year: 2023
author: "Qinghua Yu; Zhihai Wang; Peiyuan Wan; Xu Liu; Xinyu Du; Zhijie Chen"

pdf_page: "ASID 2023 independent PDF p.1–4, Fig.1–11; DOI 10.1109/ASID60355.2023.10425937"
architecture: "4路时间域 ADC；SAR TDC"
process: "65 nm CMOS"
power_scope: "No power measurement reported; SNR 40.12dB and SFDR 50.08dB at fin4.41GHz, fs10GS/s are SIMULATION ONLY, not silicon measurement"
channels: 4
fs_gss: 10
resolution_bits: 7
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 038 2023 核心图文文献卡", "TI-SAR 038 补录文献卡"]
venue_group: "Other_Preprint"
arch_family: "ti_sar"
signal_domain: "time"
primary_category: "时间域VTC/TDC与时量化"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["时间域VTC/TDC与时量化"]
mismatch_focus: ["timing_skew"]
paper_id: TI038
---
# A 10GS/s 7b Time-Interleaved Time-Domain ADC with Speed-Enhanced Bootstrapped Switch

## 原论文身份与证据
> [!warning] 证据等级：核心电路图已读，但性能**仅仿真**，不能入实测排名。
> 本地4页 IEEE **ASID 2023**（DOI `10.1109/ASID60355.2023.10425937`），已独立打开原PDF **p.1–4**（Fig.1–11）。PDF p.1 第一列说明 prototype fabricated，但 **Section III 明确题为 Simulation Results，Fig.10 也是 simulated spectrum**；未找到经过清楚标识的 silicon measured FFT，保留事实张力。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 时间域 ADC，不是常规电压 SAR
- Fig.1–2：10GS/s 共用 bootstrap 输入采样 + **4×2.5GS/s** 交织 VTC/TDC。每个 VTC 将 sampled voltage 用 constant-current charging 映射成 pulse time，再送 **7-bit SAR TDC** 量化；p.2 说明 VTC full scale time **128ps**，TDC 约 **2ps LSB**。
- Fig.4–5 p.2：binary SAR TDC 采用 Vernier delay line + MUX + phase discriminator（PD），逐阶段按信号早晚切换高低延迟，使时间差逼近 LSB；调节 unit RC 同时改变电容和电阻以避免过小差分电容难以可靠校准。
- Fig.6–7 p.3：speed-enhanced bootstrap 通过额外 passive discharge path 减少关键节点 parasitism/提高门极建立速度；Fig.8–9 三锁存 time comparator/信号自重置结构使 PD 延迟部分绕开主 SAR TDC critical loop。**具体 W/L、寄生差分值本文不能由该图直接认定**。

## 数字结果及限制
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- Fig.10 p.4 **Cadence Virtuoso simulation**：`fin=4.41GHz, fs=10GS/s`，**SNR40.12dB、SFDR50.08dB、ENOB6.37bit**；图内 ENOB 由 SNR/SNDR 定义不够充分（SNR≠SNDR），不能当作 independently measured SNDR。
- Fig.11 p.4 TT27°C/FF125°C/−40°C/SS125°C/−40°C **模拟 corners**；没有论文中明确量化的整片测量功耗、硅片面积及真实 temperature PVT 数据。保持功耗空值。
- 该方案的速度约束由 bootstrap tracking ~50ps、VTC 斜坡脉冲宽和 TDC异步PD延迟共同构成；关注输入共模与开关栅压的 PDK 限制，但本轮没有 transistor-level 验证。

## 类型及使用限制
- 应归入“**含 SAR TDC 的时间域 TI-ADC（simulation evidence）**”而非直接跟 7-bit voltage-domain TI-SAR 的 measured FoM 排名。

## 结构和原文位置
- [[TI-SAR结构 038 2023 已核对核心图文]]
- [[TI038 Other_Preprint 2023 Yu 10GSps 7b 4路 TI-SAR#TI038|总表 TI038]]
