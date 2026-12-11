---
type: paper
paper_id: "TI087"
status: 核心图文已读
review_stage: key_original_pdf_circuit_figures_and_measurements_read_no_transistor_reproduction
venue: "ISSCC 2017 16.1"
year: 2017
author: "Bruno Vaz; Adrian Lynam; Bob Verbruggen; Asma Laraba; Conrado Mesadri; et al."

pdf_page: "PDF 385 Fig.16.1.1–16.1.7"
architecture: "Two 2GS/s ADC units, each four 500MS/s 3-stage asynchronous pipelined-SAR slices with open-loop integrating residue amplifiers"
channels: "2 top units ×4 slices = 8 slices"
fs: "4 GS/s RF mode; 2GS/s/channel IQ mode"
resolution: "13 bit"
process: "16 nm CMOS"
sn_dr: "57.3 dB @1.9GHz; 64dB peak @200MHz"
sf_dr: "67.0 dB @1.9GHz; 76dB peak @200MHz"
power: "513 mW"
power_scope: "513mW at4GS/s measured including input buffers282mW, ADC core142mW, digital calibration89mW; full RF mode distinct from two-channel IQ mode"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "ISSCC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形", "比较器与异步SAR"]
mismatch_focus: ["none_or_single_channel"]
---
# A 13b 4GS/s Digitally Assisted Dynamic 3-Stage Asynchronous Pipelined-SAR ADC

> [!info] 来源与核验级别
> 原 PDF **CAND-007** 的关键架构/原图/测量页已目视，结合源文正文核对，归档编号 **TI087**。核心图文已读不等于全文逐晶体管深读或Virtuoso实现。同一ISSCC/JSSC芯片不同版本不重复算独立芯片。

## 原始PDF图像

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 系统架构与信号路径

**Two 2GS/s ADC units, each four 500MS/s 3-stage asynchronous pipelined-SAR slices with open-loop integrating residue amplifiers**。通道：2 top units ×4 slices = 8 slices；采样率：4 GS/s RF mode; 2GS/s/channel IQ mode；分辨率：13 bit；工艺：16 nm CMOS。

- Fig.16.1.1: RF mode interleaves 2GS/s units; each uses 4×500MS/s SAR slices, with three 5-bit async pipeline stages and 2 dynamically integrated residue amps.
- Fig.16.1.2: interstage READY handshake resets following stage and starts residue integration only after fine stage ready; asynchronous timing tracks process and sampling frequency.
- Fig.16.1.3: current-feedback NMOS source follower input buffer, open-loop folded-cascode residue-integrator, calibratable integration timing using controlled delay.
- Fig.16.1.4–5: measured DNL/INL and RF SNDR/SFDR; foreground capacitor/comparator/gain calibration versus background gain and offset drift.

## 测量与功耗边界

- 原文实测/条件：Measured 4GS/s RF mode, fin1.9GHz -1dBFS SFDR67/SNDR57.3dB; low fin200MHz peak SNDR64/SFDR76dB; area1.04mm²
- SNDR：57.3 dB @1.9GHz; 64dB peak @200MHz。
- SFDR：67.0 dB @1.9GHz; 76dB peak @200MHz。
- 功耗：**513 mW**。513mW at4GS/s measured including input buffers282mW, ADC core142mW, digital calibration89mW; full RF mode distinct from two-channel IQ mode
- 图号：Fig.16.1.1–16.1.7；原始 PDF：

> [!warning] 比较限制
> Do not take 64dB peak SNDR at200MHz as 4GS/s Nyquist SNDR. 513mW contains 282mW input buffers; a backend-only power figure is 142mW but excludes calibration and front end.

## 结构卡与交叉对照

- [[TI-SAR结构 087 2017 已核对核心图文]]：异步三级SAR/动态残差积分器/handshake。
- [[TI087 ISSCC 2017 Vaz TI-Pipeline-SAR#TI087|TI087]] · [[按电路功能查原始论文]] · 原图来源索引 · TI-ADC 全库漏检候选与补录计划

未运行CAD仿真、未修改原 PDF，未将作者推断的时偏/jitter/FoM当作已测器件值。
