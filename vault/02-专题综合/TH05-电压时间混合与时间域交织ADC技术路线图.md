---
type: topic
topic_id: TH05
status: 核心理论已核
created: 2026-12-10
updated: 2026-12-10
primary_category: "时间域VTC/TDC与时量化"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
tags: [topic, super-node, time-domain-adc, voltage-time-hybrid, macau, zhang-minglei]
---
# TH05 — 电压-时间混合与时间域交织 ADC 技术路线图（张明磊教授与澳大团队脉络专篇）

[[00-从这里开始|← 返回总入口]] · [[09-ASSCC与CICC高价值TI-ADC专题索引|A-SSCC/CICC 专题]] · [[10-博士论文与教材分章精读索引|Henzler TDC 专著与博士论文库]]

> [!important] 定位（电压-时间混合方向入门导图）
> 随着先进 CMOS 工艺演进（28nm → 16nm → 5nm），电源电压降至 $0.6\sim 0.9\text{ V}$（电压域信噪比空间被压缩），而晶体管开关边沿速度跃升至皮秒/飞秒级（**时间域分辨率天然受益于摩尔定律**）。**张明磊教授、陈知行教授、诸嫣教授、冼世荣教授与 R. P. Martins 院士**领衔的澳门大学模拟与混合信号团队，正是国际上将**电压域粗量化（SAR / Digital-Slope）与时间域细量化（VTC / V2T-IS / SAR-TDC / Pipelined-TDC）深度融合并推向超高速交织**的核心策源地。

---

## 一、三代架构演进主线（从 20 MS/s 低压高精度 → 12+ GS/s 40 GHz Ka 频段直采）

```mermaid
flowchart TD
    P1["阶段 I：低压高能效 TDC-Assisted SAR 基石<br/>S044 (ISSCC19 / JSSC)：0.6V 13b 20MS/s 两步 TDC 辅助 SAR<br/>确立 PVT 跟踪时间步长与速度增强核心范式"] --> P2["阶段 II：高速单通道多位/并行混合量化器突破 (400MS/s ~ 4GS/s)<br/>• S030 (ASSCC25 张明磊)：400MS/s 12b 5.2b 数字斜率模拟单比特异步 SAR<br/>• S031 (ASSCC25 澳大)：800MS/s 12b 并行放大与量化 Pipelined-SAR/TDC"]
    P2 --> P3["阶段 III：超高速多通道交织与频率不敏感时偏校准 (4GS/s ~ 40GHz RF)<br/>• S024 (ASSCC26 张明磊)：4GS/s 4路两步数字斜率 + 符号演化低延迟 + 趋势时偏后台校准<br/>• TI019 (ASSCC26 张明磊)：6.4GS/s 10b 两路 V2T 积分采样超前量化 + 频率不敏感时偏校准<br/>• TI003 (CICC26 张明磊)：12GS/s >34.5dB SNDR 直至 40GHz Ka 频段层级共享欠采样时间域 ADC"]
```

---

## 二、电压-时间混合架构四大核心电路模块与物理瓶颈

### 1. 电压-时间转换器（VTC / V2T）的线性度与增益漂移（第一生死线！）
- **核心矛盾**：基本电流放电型 VTC（采样电压控制尾电流源或放电斜坡比较阈值）只在小摆幅（$\pm 100\sim 200\text{ mV}$）内保持高线性度，且转换增益 $K_{\text{V2T}} = \Delta T / \Delta V$ 随工艺角、温度和电源电压剧烈漂移。
- **三大破局手法**：
  1. **粗级电压域先行吸收大摆幅（SAR-First, TDC-Second）**：先在 CDAC 上跑 5~7 bit 电压域粗量化，把残差摆幅压缩到 $\pm 20\sim 50\text{ mV}$ 的高线性甜点区再喂给 VTC + TDC（如 `S044`、`S031`、`TI020`）——此时 VTC 只需处理毫伏级小信号，天然避开大摆幅三次谐波 HD3！
  2. **V2T 积分采样融合（V2T-Integration-Sampling, `TI019`）**：在采样窗口同步积分并实现超前粗量化（Ahead Quantization），省掉独立采样建立与转换等待时间。
  3. **粗-细域间增益对齐校准（PVT Tracking / One-Hot / Reference-Embedded）**：必须让 VTC+TDC 的满量程时间步长严格对齐粗 CDAC 的 $1\text{ LSB}_C$（加上 $1\text{ bit}$ 级间冗余），否则粗细拼接处会产生周期性 DNL/INL 台阶跳变（见 `S044` PVT 跟踪环路、`S037` One-Hot 后台校准、`S046` 参考嵌入时间域残差放大）。

### 2. 时间放大器（Time Amplifier, TA）的亚稳态与动态线性区
- 当两级时间域流水线需要把皮秒级残差时间差 $\Delta t_{\text{res}}$ 放大 $4\times\sim 16\times$ 时，传统 SR 锁存器型 TA 的增益强烈依赖输入时间差落入亚稳态窄窗口的程度。
- **前沿解法**：自适应时间放大器（Self-Adaptive TA，见西电组 `S016` CICC 2026 12 GS/s >16.1 GHz ERBW）与自跟踪动态偏置开关时间放大（见 `S035` 2 GS/s 13b 时间域流水线 ADC）。

### 3. 数字斜率量化器（Digital-Slope Quantizer）与多位每周期 SAR
- 在 `S030`（A-SSCC 2025）与 `S024`（A-SSCC 2026）中，张明磊教授团队利用**数字斜率（Digital-Slope）单调充放电与时间/阈值穿越检测**，在单次斜坡扫描中同时提取多位信息，既免除了传统多位 Flash/多位 SAR 中大量并行参考阶梯与比较器阵列的面积/输入电容开销，又在 `S024` 中顺势演化出**符号演化延迟压缩（Sign-Evolution-Based Latency）与趋势型后台时偏校准（Trend-Based Timing Skew Calibration）**。

### 4. 时间数字转换器（TDC）选型指南（详见 `Henzler 2010` 专著分章库）
- **延迟线 Flash-TDC / 游标卡尺 Vernier TDC**：速度快，但位数 $>5\text{ bit}$ 时硬件指数膨胀且单元失配严重；
- **两步粗细共享 / 相同粗细 TDC（Identical Coarse/Fine TDCs，`S017` CICC 2026 16nm 3.5 GS/s）** 或 **流水线 SAR-TDC（`TI081` 伯克利 128 GS/s、`S036`、`S045` 乒乓 SAR-TDC）**：通过二进制权重可调延时单元在时间域做逐次逼近，以最小硬件面积达成亚皮秒（$<200\sim 500\text{ fs}$）精细量化步长！

---

## 三、入学前推荐精读与动手复现顺序

1. **打底阅读**：先读 `S044`（张明磊教授 0.6V 13b TDC-Assisted SAR 原文）+ `S049`（电压-时间混合 ADC 综述）+ Henzler《TDC 专著》前 3 章；
2. **紧跟最新三连击**：按时间顺序精读 `S030`（ASSCC 2025 数字斜率多位 SAR）→ `TI019`（ASSCC 2026 V2T-IS 6.4 GS/s）→ `S024`（ASSCC 2026 4 GS/s 趋势时偏校准）→ `TI003`（CICC 2026 12 GS/s 40 GHz HSI 欠采样）；
3. **行为级建模练手**：在 Python 或 Verilog-A（对照 FitzPatrick 专著）里搭一个「6-bit 粗 CDAC + 1-bit 冗余 + 含增益漂移与三次非线性的 VTC + 5-bit TDC」两步模型，亲手观察 $K_{\text{V2T}}$ 失配 $5\%$ 时频谱谐波与 DNL 的劣化及数字增益校准收敛过程。
