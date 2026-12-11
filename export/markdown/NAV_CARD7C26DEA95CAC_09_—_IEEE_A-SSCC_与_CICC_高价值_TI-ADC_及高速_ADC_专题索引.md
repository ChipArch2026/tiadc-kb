---
card_id: "CARD7C26DEA95CAC"
layer: "NAV"
card_type: "navigation"
title: "09 — IEEE A-SSCC 与 CICC 高价值 TI-ADC 及高速 ADC 专题索引"
paper_id: ""
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# 09 — IEEE A-SSCC 与 CICC 高价值 TI-ADC 及高速 ADC 专题索引

← 返回总入口 · 打开多维论文分类看板 · 打开电路结构分类看板

> [!tip] 为什么要单独补齐 A-SSCC 与 CICC？
> 过去库内以 `JSSC` / `ISSCC` 为主（仅含 6 篇 A-SSCC 与 2 篇 CICC）。但**澳门大学（张明磊、陈知行、诸嫣、冼世荣、R. P. Martins）**、**清华大学（孙楠、揭路）**、**西安电子科技大学（朱樟明、刘术彬、沈易）** 等核心团队每年有大量极具工程巧思的 TI-ADC、时间域交织前端与低开销时偏校准首发在 **A-SSCC** 与 **CICC**。本专题将本地已获原文的 **28 篇 A-SSCC / CICC 论文** 全部完成精拆入库，并整理了 **16 篇高频引用的历史经典 CICC / A-SSCC 必读线索**。

## 一、已入库原文核验卡片（共 28 篇：原 8 篇 + 本次新增 20 篇）

### 1.1 原有已入库的核心 A-SSCC / CICC 卡片（8 篇）

| 题录号 | 会议与年份 | 团队 | 卡片链接 | 核心架构与关注点 |
|---|---|---|---|---|
| `TI002` | CICC 2026 | 西电 沈易/曹越 | CICC 2026 Cao 单采样四路MDAC与后台位权校准 | 12b 4GS/s 共享 T/H 四路 TI-MDAC 免时偏流水线 TI-SAR |
| `TI003` | CICC 2026 | **澳大 张明磊/陈知行** | CICC 2026 Liu 张明磊 12GSps 层级共享欠采样ADC | 40GHz Ka 频段层级共享欠采样交织时间域 ADC |
| `TI019` | A-SSCC 2026 | **澳大 张明磊/陈知行** | A-SSCC 2026 Zhang V2T-IS 6.4GSps ADC | 6.4GS/s 10b 两路交织 V2T 积分采样超前量化 + 频率不敏感时偏校准 |
| `TI018` | A-SSCC 2026 | 西电 朱樟明/沈易 | TI018 A-SSCC 2026 Cao 3GSps 14b 4路 TI-Pipeline-SAR | 14b 3GS/s 4路 TI 流水线 SAR + PVT 稳健高增益 RingAmp |
| `TI020` | A-SSCC 2026 | 清华(新竹) 谢志成 | TI020 A-SSCC 2026 Hou 1.23GSps 4路 TI-SAR | 9.3b 1.23GS/s 4路粗 SAR + 共享 Gm 切换 VTC/TDC 细级 |
| `TI081` | A-SSCC 2026 | UC Berkeley Alon/Niknejad | TI081 A-SSCC 2026 Kim 128GSps 6b 16路 TI-Pipeline-SAR | 16路交织 128GS/s >60GHz 带宽时间域流水线 SAR (16nm) |
| `TI025` | A-SSCC 2025 | 复旦 陈迟晓/蒋文宁 | TI-SAR结构 025 2025 已核对核心图文 | 800MS/s 13b 2路 TI 流水线 SAR + 残差感知快速数字放大 |
| `S005` | A-SSCC 2024 | **清华 孙楠/揭路/顾明扬** | ASSCC 2024 Gu 参考通道与导数时偏校准 | 1.2GS/s 11b TI-SAR + 低开销导数符号后台时偏校准 |

### 1.2 本次新增全文解析并核验入库的 A-SSCC / CICC 卡片（20 篇：`S014–S033`）

| 题录号 | 会议与年份 | 代表课题组 | 论文卡入口 | 关键规格与创新点 |
|---|---|---|---|---|
| `S014` | IEEE CICC 2026 | 其他高校与工业界 | CICC 2026 Fang 2点2GSps 12b 极性集成MDAC流水线ADC | 2.2 GS/s, SNDR 60.8 dB · 采用12位3.5b+4b级联流水线结构（共三级3.5b及末级4b），引入极性基集成MDAC（将比较器与CDAC合并并采用局部电荷中 |
| `S015` | IEEE CICC 2026 | 清华_孙楠_揭路 | CICC 2026 Wei 1GSps 14b 四位每周期子量化器流水线SAR | 1 GS/s, SNDR 64.1 dB · A 14-bit 1-GS/s single-channel pipelined-SAR ADC featuring a 4-bi |
| `S016` | IEEE CICC 2026 | 西电_朱樟明_刘术彬_沈易 | CICC 2026 Liang 朱樟明组 12GSps 7b 自适应时间放大器时间域ADC | 12 GS/s, SNDR 34.9 dB · A single-channel 12GS/s 7b time-domain ADC featuring a split asyn |
| `S017` | IEEE CICC 2026 | 其他高校与工业界 | CICC 2026 Ghahramani 3点5GSps 7b 折叠与时间放大时间域ADC | 3.5 GS/s, SNDR 34.58 dB · A 7-bit 3.5GS/s single-channel time-domain ADC employing a voltag |
| `S018` | IEEE CICC 2026 | 其他高校与工业界 | CICC 2026 Xu 400MSps 12b 免增益校准Detect-and-Skip流水线SAR | 0.4 GS/s, SNDR 63.16 dB · A 12-bit 400-MS/s pipeline-SAR ADC featuring an optimized detect- |
| `S019` | IEEE CICC 2026 | 其他高校与工业界 | CICC 2026 Wen 320MSps 13b 噪声逐次衰减SAR与RC折中参考缓冲 | 0.32 GS/s, SNDR 68.4 dB · This paper presents a 13-bit 320-MS/s noise-successive-attenuated |
| `S020` | IEEE CICC 2026 Forum | 伯克利_斯坦福_UCLA | CICC 2026 Forum6 高性能数据转换器校准与动态匹配综述教程 | 综述/教程 · CICC 2026 Forum 6 covering calibration and dynamic matching techn |
| `S021` | IEEE CICC 2019 | 其他高校与工业界 | CICC 2019 Hassanpourghadi 两路交织10GSps 7点3b无源脉宽收缩时间域折叠ADC | 10 GS/s, SNDR 32.5 dB · A 2-way time-interleaved time-based folding ADC using a passive p |
| `S022` | IEEE CICC 2017 | 其他高校与工业界 | CICC 2017 Aurangozeb 28Gbps PAM4四路交织通道自适应ADC与TDC接收机 | 14 GS/s, SNDR 29 dB · A low-power channel-adaptive 28 Gb/s PAM-4 digital receiver utili |
| `S023` | IEEE A-SSCC 2015 | 澳大_张明磊_陈知行_诸嫣_冼世荣 | A-SSCC 2015 Liu 澳大组 3点4GSps 6b 四倍时间域插值Flash ADC | 3.4 GS/s, SNDR 34.2 dB · A 6-bit 3.4 GS/s Flash ADC utilizing a 4x time-domain latch inter |
| `S024` | IEEE A-SSCC 2026 | 澳大_张明磊_陈知行_诸嫣_冼世荣 | A-SSCC 2026 Hu 张明磊 4GSps 四路交织趋势时偏后台校准两步数字斜率ADC | 4 GS/s, SNDR 46.5 dB · 本论文提出了一种采用4通道（4×-TI）的两步数字斜率ADC（Two-Step Digital-Slope ADC），结合了符号演 |
| `S025` | IEEE A-SSCC 2026 | 清华_孙楠_揭路 | A-SSCC 2026 Yang 清华组 4GSps 12b 乒乓无源残差转移流水线ADC | 4 GS/s, SNDR 56 dB · A 12-bit 4-GS/s pipelined ADC employing a ping-pong passive resid |
| `S026` | IEEE A-SSCC 2026 | 澳大_张明磊_陈知行_诸嫣_冼世荣 | A-SSCC 2026 Zhang 澳大冼世荣组 2点8GSps 12b 开关死区RingAmp流水线ADC | 2.8 GS/s, SNDR 58.2 dB · A 12-bit two-stage pipelined ADC featuring a switched-deadzone (S |
| `S027` | IEEE A-SSCC 2026 | 其他高校与工业界 | A-SSCC 2026 Kwon 1点25GSps 7b 混合CI-TDC高面积效率交织子通道Slice ADC | 1.25 GS/s, SNDR 38.98 dB · A hybrid-domain slice ADC employing a 2-bit common-current SAR (C |
| `S028` | IEEE A-SSCC 2026 | 澳大_张明磊_陈知行_诸嫣_冼世荣 | A-SSCC 2026 Li 澳大冼世荣组 400MHz带宽3点2GSps后端四路TI-SAR连续时间流水线ADC | 3.2 GS/s, SNDR 69 dB · 采用连续时间流水线(CTP)架构，第1级包含具有2阶无源-有源混合DAC镜像滤波器的残差放大器，第2级为9位4通道时间交织SAR |
| `S029` | IEEE A-SSCC 2026 | 清华_孙楠_揭路 | A-SSCC 2026 Wang 孙楠组 100点6dB-SNDR 输入跟踪kT除以C噪声消除流水线SAR | 0.00175 GS/s, SNDR 100.6 dB · Proposed pipelined-SAR ADC with feedback-embedded Gm-C residue am |
| `S030` | IEEE A-SSCC 2025 | 澳大_张明磊_陈知行_诸嫣_冼世荣 | A-SSCC 2025 Zhao 张明磊 400MSps 12b 数字斜率模拟单比特特性异步多位SAR | 0.4 GS/s, SNDR 63.8 dB · A 12-bit 400MS/s single-channel asynchronous MultiBit/Cycle SAR A |
| `S031` | IEEE A-SSCC 2025 | 澳大_张明磊_陈知行_诸嫣_冼世荣 | A-SSCC 2025 Huang 澳大冼世荣组 800MSps 12b 并行放大与量化流水线SAR-TDC | 0.8 GS/s, SNDR 62.3 dB · A 12-bit 800MS/s single-channel two-stage pipelined-SAR/TDC ADC f |
| `S032` | IEEE A-SSCC 2025 | 清华_孙楠_揭路 | A-SSCC 2025 Zhang 孙楠组 2至500MHz带宽异构可编程交织与过采样ADC阵列 | 2 GS/s, SNDR 58.7 dB · 该论文提出了一种异构可编程转换器阵列（H-PCA），包含 3 个大核（Big core）、4 个 lite 核（Lite core |
| `S033` | IEEE A-SSCC 2025 | 其他高校与工业界 | A-SSCC 2025 Jin 78点2dB-SNDR 堆叠动态源跟随器降噪流水线SAR | 0.012 GS/s, SNDR 78.2 dB · A five-stage pipelined-SAR ADC employing noise-reducing Stacked D |

---

## 二、高频引用历史经典 CICC / A-SSCC 必读线索清单（待校内 IEEE Xplore 按需补 PDF）

> [!note] 证据边界说明
> 下列 16 篇均从本库 179 份已核全文的参考文献中交叉提取并去重，属于 TI-ADC / 时偏校准 / 高速混合架构领域的经典里程碑工作。因本地磁盘暂未存放其单篇 PDF，此处**仅作题录导引登记，不混入整机实测性能数据库**。

| # | 年份与会议 | 作者与团队 | 经典论文题名 | 在 TI-ADC 体系中的核心价值 |
|---:|---|---|---|---|
| 1 | **CICC 2012** (Invited) | **Behzad Razavi** (UCLA) | *Problem of Timing Mismatch in Interleaved ADCs* | TI-ADC 时偏机理与校正结构开山综述（扩展版已收录为 `S013` JSSC 2013） |
| 2 | **CICC 2013** | **Yida Duan, Elad Alon** (UC Berkeley) | *A 12.8GS/s Time-Interleaved SAR ADC with 25GHz 3dB ERBW and 4.6b ENOB* | 超宽带 TI-SAR 前端经典（完整推导已收录于本库 Yida Duan 2017 博士论文分章库） |
| 3 | **CICC 2017** | M. Q. Le et al. | *A Background Calibrated 28GS/s 8b Interleaved SAR ADC in 28nm CMOS* | T28 工艺 28GS/s 工业级后台校准 TI-SAR 代表作 |
| 4 | **CICC 2018** | K. Sun, G. Wang, P. Gui et al. | *A 31.5-GHz BW 6.4-b ENOB 56-GS/s ADC in 28 nm CMOS for 224-Gb/s DP-16QAM Coherent Receivers* | T28 56GS/s 超宽带相干光通信 TI-ADC 标杆 |
| 5 | **CICC 2019** | **M. Guo, J. Mao, S.-W. Sin, R. P. Martins** (**澳大组**) | *A 10b 1.6GS/s 12.2mW 7/8-Way Split Time-Interleaved SAR ADC with Digital Background Mismatch Calibration* | 澳大 Split TI-SAR 数字后台失配校准经典 |
| 6 | **CICC 2019** | **Jaeduk Han, E. Chang, E. Alon** (**UC Berkeley BAG**) | *A Generated 7GS/s 8b Time-Interleaved SAR ADC with 38.2dB SNDR at Nyquist in 16nm CMOS FinFET* | **TI-ADC × AIC 自动化生成标杆**：用 BAG 自动生成整颗 7GS/s TI-SAR（详见本库 Zhaokai Liu 2025 博士论文） |
| 7 | **CICC 2022** | Y. Zhu, T. Liu, S. K. Kaile, S. Palermo | *A 38GS/s 7b Time-Interleaved Pipelined-SAR ADC with Speed-Enhanced Bootstrapped Switch in 22nm FinFET* | 38GS/s TI-Pipelined-SAR 与速度增强型自举开关 |
| 8 | **A-SSCC 2022** | **Q. Yu, J. Pu, Z. Zhu** (**西电组**) | *A 12b 8GS/s Time-Interleaved 2b/cycle Pipelined-SAR ADC With Layout-Customized Bootstrap and Super-Source-Follower RA* | 8GS/s 12b TI 2b/cycle Pipelined-SAR 与定制自举/源跟随残差放大 |
| 9 | **CICC 2023** | **Z. Zhang, Z. Gao, N. Sun, L. Jie** (**清华孙楠组**) | *A 1GS/s 6-Core Programmable A/D Converter Array Supporting Architecture Restructuring and Multitasking* | 孙楠组多核可重构交织阵列前作（演进至本次收录的 `S032` A-SSCC 2025） |
| 10 | **CICC 2023** | X. Pan et al. | *A 12b 1GS/s ADC with Lightweight Input Buffer Distortion Background Calibration Achieving >75dB SFDR over PVT* | 高速输入缓冲器非线性轻量级后台校准 |
| 11 | **CICC 2023** | **Y. Shen et al.** (**西电组**) | *A 12b 1.5GS/s Single-Channel Pipelined SAR ADC with a Pipelined Residue Amplification Stage* | 流水化残差放大单通道 1.5GS/s 12b 核心子通道 |
| 12 | **CICC 2023** | S. Su, Q. Zhang, M. S.-W. Chen (USC) | *A 2GS/s 8.5-bit Time-Based ADC Using a Segmented Stochastic Flash TDC* | 2GS/s 分段随机 Flash-TDC 时间域 ADC |
| 13 | **A-SSCC 2023** | Y. Kwon, Y. Chae (Yonsei) | *An 11bit 360MS/s Pipelined SAR ADC with Dynamic Negative-C Assisted Residue Amplifier* | 动态负电容辅助残差放大器 |
| 14 | **A-SSCC 2024** | **Q. Yu, Z. Zhu et al.** (**西电组**) | *A 12b 3GS/s Passive T/H Assisted Time-Interleaved Pipelined SAR ADC With Metastability Reduction and Dynamic-Bias RA* | 无源 T/H 辅助 3GS/s 12b TI-Pipelined-SAR 与亚稳态抑制 |
| 15 | **CICC 2025** | H. Li et al. | *A 12.5GS/s 14.7mW 4× TI Pipelined Hybrid TD-SAR ADC with Residual Time-Voltage Amplification* | 12.5GS/s 四路交织时间-电压混合残差放大 TD-SAR |
| 16 | **CICC / ISSCC 系列** | **W. Zhang, M. Zhang (张明磊), Y. Zhu, C.-H. Chan** (**澳大组**) | *A PVT-Robust 8b 20GS/s Time-Interleaved SAR ADC with Quantization-Embedded Current-Mode Buffer and Differ-Based Dither Timing Skew Calibration* | 张明磊教授团队 20GS/s 量化嵌入电流模缓冲与差分抖动时偏校准代表作 |
