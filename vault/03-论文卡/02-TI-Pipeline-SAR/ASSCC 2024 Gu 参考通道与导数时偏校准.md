---
type: paper
status: 核心图文已读
created: 2026-12-01
updated: 2026-12-01
venue: IEEE A-SSCC
year: 2024
author: Mingyang Gu; Yunsong Tao; Xiyu He; Yi Zhong; Lu Jie; Nan Sun
doi: 10.1109/A-SSCC60305.2024.10849123
architecture: 参考 ADC 与导数符号估计，片上时偏校准
fs_gss: 1.2
resolution_bits: 11
process: 28 nm CMOS
power_mw: 4.6
power_scope: 原文芯片功耗；offset和gain数字校准在片外

tags: [paper, ti-adc, ti-sar, timing-skew, reference-adc]
venue_group: "A-SSCC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
primary_category: "交织时钟与时偏调节"
calib_mode: "hybrid_fg_bg"
research_group: "清华_孙楠_揭路"
circuit_modules: ["交织时钟与时偏调节"]
mismatch_focus: ["timing_skew"]
paper_id: S005
---
# ASSCC 2024 Gu 参考通道与导数时偏校准

[[08-TI-ADC校准入门与新增文献|← 校准阅读入口]] · [[TI-ADC 时偏校准方法对照 2026-12-01|方法对照]] · [IEEE 题录](https://ieeexplore.ieee.org/document/10849123)

**结构与方法**：参考 ADC 与被校准通道的差值、输入导数符号共同形成时偏方向信息，并调节可变延时线；Fig. 1–2 给出系统及导数估计（PDF p.2）。这是另一篇设计，不因作者重合就等同于 JSSC 2025 Gu 相邻自相关时偏校准。

**实现边界**：原文说明时偏校准引擎在片上，offset 和 gain 的数字校准在片外（PDF p.1）。Fig. 4 的例子标注 519 MHz 输入及 33 倍抽取；文中报告近 Nyquist 下 58.4 dB SNDR、74.7 dB SFDR。Fig. 5 给出功耗分项和特定测试条件下的收敛曲线（PDF p.2）。

**已核范围**：核对短文正文、Fig. 1–6 和图注；尚未复现电路或独立验证所有测试条件。
<!-- 2026-12-10-DEEP-UPGRADE -->
## 全文深度拆解（2026-12-10 补充核验）

### 1. 核心痛点与方案定位
高速时间交织（TI）SAR ADC 面临的时偏（timing skew）误差严重恶化线性度。传统背景校准方法依赖自相关或方差估计需要数百万至数十亿样本导致收敛极慢，或依赖数字 FIR 滤波器导致计算密集并限制输入带宽，亦或增加两个额外通道构建模拟微分滤波器带来巨大面积与功耗开销。本文提出仅用一个额外参考通道（ref-ADC）同时提取 $\Delta V_{\text{in}}$ 与 $\mathrm{d}V_{\text{in}}/\mathrm{d}t$，实现低成本、快速收敛的时偏背景校准。

### 2. 数学模型与算法收敛机理
时偏符号估计公式为 $\operatorname{sgn}(\Delta t) = \operatorname{sgn}(\Delta V_{\text{in}} \cdot \mathrm{d}V_{\text{in}}/\mathrm{d}t)$，其中 $\Delta V_{\text{in}} = D_i - D_{\text{ref}}$（Fig. 1-2）。在采样前阶段（相位1），采样电路表现为高通滤波器，比较器输入端电压 $V_x \approx (\mathrm{d}V_{\text{in}}/\mathrm{d}t)\cdot R_1 C_s$（其中 $C_s$ 为 CDAC 电容）。在采样后阶段（相位2），$\phi_{se}$ 开关关断而 $\phi_s$ 保持导通，$\dot{V}_{\text{in}}$ 与 $V_x$ 通过 CDAC 交流耦合，在孔径时间 $t_a$ 内的电压变化为 $\Delta V_x = \Delta V_{\text{in}} = (\mathrm{d}V_{\text{in}}/\mathrm{d}t)\cdot t_a$。比较器孔径时间内的等效输入为时域平均值 $(\mathrm{d}V_{\text{in}}/\mathrm{d}t)\cdot R_1 C_s + (\mathrm{d}V_{\text{in}}/\mathrm{d}t)\cdot t_a/2$，从而在采样瞬间触发比较器即可直接反映 $\operatorname{sgn}(\mathrm{d}V_{\text{in}}/\mathrm{d}t)$。

### 3. 电路结构与硬件开销
本设计包含 4 个子 ADC 和 1 个参考 ADC（共 5 通道），参考 ADC 以 $f_s/127$ 顺序同步各子 ADC，并采用虚设负载消除阻抗调制效应。通过数据多路选择器（Data MUX）将子 ADC 已转换的高 8 位直接传输至参考 ADC，使其仅需转换最后 4 位（含 1 位冗余），大幅降低参考通道功耗。同时，比较器采用 28nm 工艺下最大沟道长度（$1\,\mu\text{m}$）的 NMOS 电容作为可变负载（$C_L$），利用 $V_{GS}$ 相关的栅电容非线性（在 $V_{GS}=V_{DD}$ 时为 20fF，$V_{GS}=0$ 时降至 2fF），在积分阶段提供大电容抑制噪声，在再生阶段自动减小电容以提升速度并降低能耗。

### 4. 工程实现边界与复现启示
片上集成包含 1.2GS/s 11b TI SAR ADC、时偏校准引擎、参考 ADC、虚设负载及数字处理单元（功耗 0.48mW，占总功耗 10%），而失调（offset）与增益（gain）的数字校准在片外完成。芯片采用 28nm CMOS 工艺制造，总面积 $0.024\,\text{mm}^2$，在近奈奎斯特频率输入下实现 58.4dB SNDR 与 74.7dB SFDR，总功耗 4.6mW。

在 MATLAB/Python 行为级建模时，可借鉴“单参考通道结合采样点比较器直接获取微分符号”的低复杂度架构，避免高阶数字 FIR 滤波器。在 T28 电路设计中，利用长沟道 NMOS 栅电容的电压依赖性来实现无需复杂时序控制的可变负载比较器，是优化噪声与再生速度/能耗平衡的高效途径。
