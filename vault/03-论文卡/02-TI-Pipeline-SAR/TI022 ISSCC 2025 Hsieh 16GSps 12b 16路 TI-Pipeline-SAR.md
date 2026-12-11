---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-04
venue: ISSCC 2025
year: 2025
author: "Cheng-En Hsieh; Gabriele Manganaro; Sheng-Hui Liao; Jack Weng; Tsun-Yuan Fan; Alec Chin; Tsung-Chih Hung; Jonathan X Wu; Chi-Lun Lo; Andy Pan; Ming-Hang Hsieh; Yun-Shiang Shu; Wei-Hsin Tseng; Kuan-Dar Chen"

pdf_page: "615-617"
architecture: "4 THAs × 4 sub-ADCs; 16 pipeline-SAR backends; shared 2× MDAC; per-lane 7-bit SAR"
fs_gss: 16
channels: 16
resolution_bits: 12
process: "4 nm FinFET"
sndr_db: 47
sfdr_db: 58
power_mw: 570
power_scope: "整颗 ADC，包括采样前端、参考缓冲、LDO、时钟、数字校准；full-scale input 1.1 Vppd"
tags: [paper, ti-sar, core-reviewed]
aliases: ["TI-SAR 022 2025 核心图文文献卡", "TI-SAR 022 补录文献卡"]
venue_group: "ISSCC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["dac_or_interstage_nonlinearity"]
paper_id: TI022
---
# ISSCC 2025 24.6｜A Power- and Area-Efficient 4nm Self-Calibrated 12b/16GS/s Hierarchical Time-Interleaving ADC

> [!info] 阅读范围与原文
> 使用 `$ic-paper-vision` 的本地原 PDF 页面流程，实际目视检查 PDF 第 615、616 页，包括 Fig.24.6.2–6 的架构、电路、时序与测量数据；第 617 页列 Fig.24.6.7 die photo 与参考文献，尚未在本轮单独渲染。**核心图文已读，非全文每处公式精读**。原始 PDF 不修改。

## 一、架构与层级交织

- **Fig.24.6.1，PDF p.616，印刷 p.439**：16 路 sub-ADC，前端 4 个 track-and-hold amplifiers（THAs），每个 THA 后接 4 个 sub-ADC；四相采样时钟每相 25% 占空比，有助于延长 hold 时间。p.615 作者称 4× THA 与 2× 相比，在理想简化模型下有约 33% 总效率改善，该结论属于作者分析，不是单独电路实测功耗。
- **Fig.24.6.2，PDF p.616**：每一路含 5 个 1.5-b/stage MDAC + 7-bit SAR 后级；两套 pipeline MDAC 通道共享时钟为 fs/8，SAR-A/SAR-B 仍分别运行在 fs/16。共享的是 MDAC amplifiers，**不是所有 16 个 SAR 后级都共用同一比较器**。
- 图示输入 Class-AB push-pull buffer → 4× THA → 2×交织MDAC → 7b SAR → radix calibration/data alignment。各 sub-ADC 的 radix error 用数字校准。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 二、THA 采样电路及控制时序

- **Fig.24.6.3，PDF p.616**：flip-around THA 具有 bootstrap S1/S2、差分互补伪差动放大器、split capacitor Cs/2 以及采样共模控制。放大器同时接收不同共模的 Vih±、Vil±；S3 下半共模开关的复合 3-nMOS MBP 通过 CPMP3 和 bootstrap gate Vbtsn 控制。
- p.615 作者解释 S3 在 φe 高电平时将 Vil 置为 Vcml，φe 下降沿采样；gate 电压在 φe 高时提升到约 Vcml+VDD，旁路 MFTR 用于抑制 clock feedthrough。**图中开关时序/共模方向由原文说明，非独立晶体管仿真**。
- S1/S2 为近常规 bootstrap；S3 为低共模近地切换优化；上半共模 pMOS 有互补方式，输出 reset S4 又采取简化高压开关，不能笼统把四种开关归为同一 bootstrap。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 三、后台校准结构

- **PDF p.615 正文**：blind autocorrelation-based background calibration 同时处理 interleaving gain、offset 与 sampling time skew。16 路 gain/offset 为数字校正；**4 个 THA 的采样时偏**则由 DCDL 调采样边沿，属于实际模拟采样时钟调节。
- 数字 singularity detector 根据各 TI paths 的 peak autocorrelations 差异识别非 modulo-N 准平稳输入问题；达到阈值时暂停更新系数，输入回常态后再继续。此结构边界不能误写成纯片外时偏校准或永久冻结。

## 四、测量图与功耗

- **Fig.24.6.4，PDF p.616（实测频谱）**：16GS/s、−1dBFS，输入约 1.226GHz 的曲线图内标 SNDR 54dB / SFDR(HD3) 67dBc；fin≈4.238GHz 为 SNDR50dB / SFDR(HD3)63dBc；fin≈7.433GHz 为 SNDR47dB / SFDR(HD2)58dBc。不同频点不能混用。
- **Fig.24.6.6，PDF p.616（作者性能比较表）**：比较表用四舍五入的 fin≈1.2/7.4GHz，SNDR 53/47dB、SFDR 67/58dBc；图内精确频谱条件与比较表定义保留为各自来源，不强行统一。
- **PDF p.615 正文**：芯片面积 0.430mm²；570mW 为 full-scale 1.1Vppd 输入下**完整 ADC**，含片上 LDO、reference buffer、clock 及数字校准。分项（作者给出）sub-ADC约40%、clock 27%、THA 23%、front-end buffer 4%、TI calibration 6%。时钟 PLL jitter 约 80fs rms 是估计值，不是直接抖动仪测量。
- **Fig.24.6.5，PDF p.616**：400MHz 宽的 64QAM 调制输入，中心 fc=4.4GHz，图文对比 TI calibration 前后 spur；不能把此调制测试当成 Fig.24.6.4 的单音 FFT。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 五、范围限制和下一步

- 该电路的 SAR 是流水级后端 7-bit SAR；不能把整个 12-bit 系统称作纯 16-way 单级 SAR。
- Fig.24.6.6 中其它芯片功耗可能排除数字/参考，不能直接以 570mW 排名。本论文 570mW 口径更全。
- 未核验具体 transistor sizes、THA settling 寄生、校准收敛时间、完整 64QAM EVM；亦未仿真或重绘网表。
- [[TI-SAR结构 022 2025 已核对核心图文]] · [[TI022 ISSCC 2025 Hsieh 16GSps 12b 16路 TI-Pipeline-SAR#TI022|TI022]] · 原图来源索引
