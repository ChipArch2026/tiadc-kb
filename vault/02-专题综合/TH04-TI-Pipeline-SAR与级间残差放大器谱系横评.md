---
type: topic
topic_id: TH04
status: 核心理论已核
created: 2026-12-10
updated: 2026-12-10
primary_category: "流水线、残差与噪声整形"
tags: [topic, super-node, residue-amplifier, ringamp, fia, pipeline-sar, evolution-tree]
---
# TH04 — TI-Pipeline-SAR 与级间残差放大器（RA）谱系横评

[[00-从这里开始|← 返回总入口]] · [[TH03-高速交织采样前端与层级交织器演进树|← TH03 采样前端演进]] · [[电路结构分类管理.base|结构卡分类看板]]

> [!important] 定位（可对照 ISSCC 2025 24.7 与混合流水线方向）
> 当单通道分辨率推进到 $10\sim 14\text{ bit}$ 且单路速率达 $400\text{ MS/s}\sim 5\text{ GS/s}$ 时，纯逐次逼近（SAR）受制于比较器热噪声与 $N$ 步串行周期，必须转向 **Pipeline / Pipelined-SAR**。此时**级间残差放大器（Residue Amplifier, RA）**成为决定能效（$\text{FoM}_W / \text{FoM}_S$）、线性度与 PVT 鲁棒性的心脏。本卡横评全库 56 张流水线/残差相关卡片的六大主流 RA 拓扑。

---

## 一、六大级间残差放大器（RA）架构能力与代价全景表

| RA 拓扑流派 | 本库代表卡片 | 静态功耗 | 开环/闭环 | 建立速度天花板 | PVT 与增益失配稳定性 | 核心机制与致命短板 |
|---|---|---|---|---|---|---|
| **1. 经典闭环宽带运放（Two-Stage / Telescopic OTA）** | 早期 Pipeline 卡 | 极高 | 闭环电容反馈 | 中（受 GBW 与相位裕度制约） | **极稳**（高环路增益锁定 $C_1/C_2$） | 28nm 以下本征增益 $g_m r_o$ 跌至 $<15$，高增益高摆幅与大 GBW 不可兼得 |
| **2. 开环动态积分器（Dynamic Residue Integrator）** | `TI094` (van der Goes)<br>`TI097` (Verbruggen)<br>`TI082` (ISSCC24 He 共享积分器) | **零静态**（纯动态放电） | 开环定时积分 | 高（$200\text{ MS/s}\sim 1\text{ GS/s}$） | **极敏感**（增益 $G \propto \frac{g_m T_{\text{int}}}{C_L}$ 随温度/电压剧烈漂移） | 低噪声高能效，但**必须配后台级间增益校准（Gain Calibration）**或片上积分时间锁相跟踪 |
| **3. 环形放大器（RingAmp / Switched-Deadzone RingAmp）** | `TI018` (ASSCC26 Cao)<br>`S015` (CICC26 Wei)<br>`S026` (ASSCC26 澳大开关死区)<br>`S039` (2GS/s Sturdy RingAmp) | 准动态（稳态死区关断） | **闭环高增益**（三级反相器级联 $A_0 > 60\text{ dB}$） | **极高**（大摆率充电 + 自稳定死区，直达 $1\sim 3\text{ GS/s}$ 12–14b） | **高**（闭环锁定电容比，仅需死区偏置抗 PVT 设计） | 兼具高线性闭环精度与动态能效，是目前 **$1\sim 4\text{ GS/s}$、$12\sim 14\text{ bit}$ 流水线 SAR 的统治级方案**；难点在死区电压随工艺角偏移导致过冲振铃或建立变慢 |
| **4. 浮动反相器放大器（Floating Inverter Amplifier, FIA）** | `S040` (1GS/s 开环 FIA + 积分时间补偿)<br>`CICC26 Nested FIA` | **零静态**（储能在浮动水箱电容 $C_{\text{res}}$） | 开环或闭环均可 | 中高（$\le 1\text{ GS/s}$） | 中（开环仍需积分时间补偿，闭环受浮动电源摆幅限制） | **天然抑制共模漂移**（浮动电源强制输入输出共模恒定，免共模反馈 CMFB！），且电流复用使噪声效率接近理论极限 |
| **5. 开环源跟随器 / $G_m$-Ratio 放大器** | `S014` (CICC26 2.2GS/s $G_m$-Ratio)<br>`S033` (ASSCC25 堆叠动态源跟随器) | 低~中 | 开环（增益由器件尺寸比或电容自举比决定） | **极高**（无主极点密勒补偿，轻松 $>2\sim 5\text{ GS/s}$） | **高**（同类管 $g_{m1}/g_{m2}$ 比值对温度/工艺一阶抵消！） | 增益倍数通常较小（$2\times \sim 8\times$），需第一级多量化位数或后级低噪声细 SAR 配合 |
| **6. 无源乒乓残差共享 / 时间域残差放大（V2T + TA）** | `S025` (ASSCC26 清华 4GS/s 乒乓无源)<br>`S016` (CICC26 西电 12GS/s 自适应 TA)<br>`S035` / `S046` | 极低 | 开环时间域或半无源 | **超高**（$2\sim 12+\text{ GS/s}$） | 时间放大器（TA）对失调和亚稳态极敏感，需自跟踪校准 | 彻底绕开低电源电压下的电压摆幅压缩瓶颈，将残差转为脉冲宽度差放大，详见 [[TH05-电压时间混合与时间域交织ADC技术路线图]] |

---

## 二、TI-Pipeline-SAR 交织特有的三大级间失配与省功耗巧思

1. **跨通道共享残差放大器 / 共享后端细级（Shared RA / Shared Fine Stage）**：
   - 代表卡：`TI020`（ASSCC 2026 4路粗 SAR + 共享 1 路 $G_m$-切换 VTC/TDC 细级）、`TI082`（ISSCC 2024 共享残差积分器）。
   - **收益**：消除多通道 RA 之间的级间增益失配（全芯片只有 1 个 RA！），同时把放大器空闲半周期全部榨干。
2. **首级采样与级间 MDAC 合一（TI-MDAC behind Shared T/H）**：
   - 代表卡：`TI002`（[[CICC 2026 Cao 单采样四路MDAC与后台位权校准]]）：前端单 T/H 解决时偏，后级拆成 4 路 TI-MDAC，让每路 RingAmp/RA 获得 **$4\times$ 延长的建立时间窗口**！
3. **Detect-and-Skip（DAS）与级间冗余位（1-bit Overlap Redundancy）**：
   - 第一级粗 SAR 必须留出至少 $\pm 0.5\sim 1\text{ LSB}_{\text{coarse}}$ 的数字冗余窗口，用来吸收粗比较器动态失调、参考未完全建立残差与顶板寄生偏移；当输入落在小信号区时可跳过部分电容翻转或放大（如 `S018` CICC 2026），大幅削减动态开关功耗。
