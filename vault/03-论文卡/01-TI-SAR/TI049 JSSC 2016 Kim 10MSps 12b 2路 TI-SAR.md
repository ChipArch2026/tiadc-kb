---
sfdr_db: 83.8
sndr_db: 64.3
review_stage: "selected_original_PDF_circuit_and_measurement_pages_verified"
channels: 2
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: "JSSC"
year: 2016
author: "Wan Kim; Hyeok-Ki Hong; Yi-Ju Roh; Hyun-Wook Kang; Sun-Il Hwang; Dong-Shin Jo; Dong-Jin Chang; Min-Jae Seo; Seung-Tak Ryu"

pdf_page: "PDF p.2 Fig1 SATI-SAR; p.8 Fig11/12 async timing and leakage; p.11 Fig19 measured; p.12 Fig20–22/TableII"
architecture: "SAR-assisted TI-SAR (SATI-SAR)"
fs_gss: 0.01
resolution_bits: 12
power_mw: 0.083
process: "65 nm CMOS"
power_scope: "83µW ADC core including clock drivers @0.6V/10MS/s; dual-mode low-jitter clock generator adds 4µW at 10MS/s, so 83µW is not system-total including generator"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 049 2016 核心图文文献卡", "TI-SAR 049 2016 摘要文献卡"]
venue_group: "JSSC"
arch_family: "ti_sar"
signal_domain: "voltage"
primary_category: "TI-ADC整机与交织组织"
calib_mode: "calibration_free_or_uncalibrated"
research_group: "其他高校与工业界"
circuit_modules: ["TI-ADC整机与交织组织", "比较器与异步SAR", "CDAC与参考网络", "交织时钟与时偏调节"]
mismatch_focus: ["none_or_single_channel"]
paper_id: TI049
---
# A 0.6 V 12 b 10 MS/s Low-Noise Asynchronous SAR-Assisted Time-Interleaved SAR (SATI-SAR) ADC

## 原始电路与测量（已逐图核实的范围）
> [!info] JSSC 2016 **PDF p.2/5/8/11/12**；Fig.1 系统/时序、Fig.11/12 时序及 leakage、Fig.19–22/TableII 实测。部分其它图仍未逐管精读。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- **2× Main-SAR + Assist-SAR** 架构，Assist-ADC 比 Main-ADC 提前做首几 MSB 决策，Main ADC 在当前位转换期间完成 CDAC settling，称 **Settling-While-Conversion（SWC）**，通过异步时序减少主 SAR 的 bit-cycle 等待。不要理解为两个相同 Main ADC 各自独立的三位前端。
- Fig.1：Main 每路 12-bit，两个 interleaved Main paths；辅助 CDAC 小于主 CDAC。Measured p.11：Main CDAC约 **1.2pF**，Assist CDAC约 **40fF**；gain-boosting dynamic preamplifier/embedded self timing reference 改善低压比较器噪声与异步时序。
- Fig.11–12 p.8：offset/calibration clock、leakage 在主 CDAC 复位/standby 时的相序，**不是**单纯固定频率比较器时钟；Dual-mode generator 在高速进入 low-jitter sampling pulse，低采样率进入 low-power mode。对采样 clock 的影响需区分 SNR 和切换时机。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- **实测 @0.6V、fs=10MS/s**：Fig.19 fin=500kHz **SNDR65.0dB/SFDR84.5dB（10.5 ENOB）**；Nyquist 输入 **SNDR64.3dB/SFDR83.8dB（10.4 ENOB）**，不可混为同一个频点。Fig.17/18 五颗芯片 DNL/INL 和 shuffling 后改善；正文给出的 measured peak DNL约±0.24LSB、INL约±0.45LSB。
- Fig.20/21/22 p.12：不同输入/采样率动态扫描，clock low-jitter/low-power 对比；**83µW** 是 ADC core **含 clock drivers**，**dualmode clock generator 额外4µW @10MS/s**，500kS/s low-power mode 时附加约100nW。总时钟电路不能默认为已包含于83µW，文中 Walden FoM6.2fJ/step基于core口径。
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*
- **局限**：skew ≈1.5ps 来自测得 skew tone 的估算，dual-mode low-power pulse jitter≈20ps 为基于数据的估计；未经单独时钟抖动仪测。还没有 Spectre 验证 Assist timing/漏电与 shuffling 单元 parasitic。

## 原始来源
[[TI-SAR结构 049 2016 已核对核心图文]] · [[TI049 JSSC 2016 Kim 10MSps 12b 2路 TI-SAR#TI049|TI049]]
