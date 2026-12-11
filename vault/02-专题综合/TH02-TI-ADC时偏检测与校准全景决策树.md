---
type: topic
topic_id: TH02
status: 核心理论已核
created: 2026-12-10
updated: 2026-12-10
primary_category: "数字校准与失配修正"
tags: [topic, super-node, timing-skew, calibration, decision-tree]
---
# TH02 — TI-ADC 时偏（Timing Skew）检测与校准全景决策树

[[00-从这里开始|← 返回总入口]] · [[TH01-TI-ADC四大通道失配时频域数学模型与良率预算速查卡|← TH01 失配数学模型]] · [[09-ASSCC与CICC高价值TI-ADC专题索引|A-SSCC/CICC 专题]]

> [!important] 定位
> 本卡将全库 **120+ 篇论文与 Stepanovic / Manar 两本博士论文** 中的时偏处理路线收敛为一棵可直接用于方案选型的**两层正交决策树**（**第 1 层：架构免校准 vs 检测器体制**；**第 2 层：模拟时钟 VDL 补偿 vs 纯数字 FIR 补偿**），并标明每种方案的**信号盲区与复现踩坑点**。
> **核心综述锚点**：`S006`（[[OJSSCS 2025 Gu 交织时偏校准综述]]）、`S013`（[[JSSC 2013 Razavi 交织ADC原理与时偏校准]]）、`2012_Stepanovic_TI_SAR_Calibration_UCB_EECS-2012-225`（Ch. 4–5）。

---

## 一、第一性原理选型总图

```mermaid
flowchart TD
    A["f_s 与目标精度触发时偏瓶颈 (σ_Δt < 200 fs)"] --> B{"能否在模拟前端消灭多相采样边沿?"}
    B -- "可以 (≤4~8路, 输入BW ≤ 15~20 GHz)" --> C["路线 0：前端免时偏架构<br/>Master T/H · 公共采样开关 · HSI 层级共享"]
    B -- "不行 (通道数多 / >20 GHz 超宽带直接交织)" --> D{"允许打断正常工作注入测试音吗?"}
    D -- "允许 (仪器/启动标定, PVT 温漂慢)" --> E["路线 1：前台标定 (Foreground)<br/>片上正弦/斜坡/过零统计标定"]
    D -- "不允许 (通信链路连续工作 + 追随温漂电压漂)" --> F{"后台时偏检测器 (Detector) 选哪派?"}
    F --> G["派系 2A：无参考通道·相邻自相关法<br/>(El-Chammas / Gu JSSC25 / Pu S007)"]
    F --> H["派系 2B：额外参考通道/参考边沿 + 导数方向法<br/>(Stepanovic / Gu ASSCC24 S005 / Linnhoff S002)"]
    F --> I["派系 2C：抖动注入 (Dither) / 趋势演化 / V2T 超前采样<br/>(张明磊组 TI019, S024 / 清华 Tao ISSCC24)"]
```

---

## 二、五大主流技术路线工程指标与盲区横评

| 技术流派 | 代表卡片与论文 | 核心误差提取数学量 | 收敛样本量级 | 致命盲区与输入信号约束（必查！） | 硬件代价 |
|---|---|---|---|---|---|
| **0. 前端物理免时偏**<br>（Master T/H / 共享采样） | `TI002` (CICC26 Cao)<br>`TI003` (CICC26 张明磊)<br>`TI092` (ISSCC14 Le Tual)<br>`S009` (Yu 2026) | 单一主时钟边沿完成采样，后级分时放大或量化 | 无需时偏环路 | 主采样开关需承受全速 $f_s$ 建立与大负载功耗；当 $f_s > 20\text{ GS/s}$ 时主 T/H 线性度与建立成为新瓶颈 | 前端功耗高，数字零开销 |
| **2A. 无参考·相邻通道自相关法** | `thesis_manar` (El-Chammas)<br>`TI016` (JSSC25 Gu)<br>`S007` (TCAS-II 25 Pu)<br>`S011` (Sahoo 2026) | 比较相邻通道乘积期望：<br>$R_{m,m+1} - R_{m-1,m} \propto (\Delta t_{m+1} - 2\Delta t_m + \Delta t_{m-1})\cdot R_{\dot{x}}(T_s)$ | $10^5 \sim 10^7$ 点（加窗自相关 `S007` 可加速至 $10^4$ 点） | **三大硬盲区**：<br>① 输入不能恒驻在 **$f_{\text{in}} = k \cdot \frac{f_s}{2}$ 或特定相关零点**（斜率自相关变号或归零！）；<br>② **增益失配 $\Delta g_m$ 会耦合进自相关差值**，必须先校准 Offset/Gain；<br>③ 输入包络剧烈跳变（突发信号）时均值漂移（需加窗或归一化） | **无模拟额外通道**，输入电容负载最干净 |
| **2B. 参考 ADC + 导数符号 LMS 法** | `Stepanovic 2012`<br>`S005` (ASSCC24 Gu)<br>`S002` (TMTT26 Linnhoff)<br>`S004` (OJSSCS26 Mabilangan) | 参考通道与通道 $m$ 同时采样差值乘导数符号：<br>$e_m = (y_m - y_{\text{ref}})\cdot \text{sgn}(\hat{\dot{x}}) \approx \Delta t_m |\dot{x}|$ | **$10^3 \sim 10^4$ 点**（比自相关法快 1–2 个数量级！） | ① **输入阻抗周期调制（致命坑！）**：参考通道切入不同主通道时若周期不与 $M$ 互质，会自己把参考节拍调制成新的交织杂散（须采用**相对素数轮转 RPR** `S004` 或伪随机接入！）；<br>② 一阶差分导数 `[1, 0, -1]` 在近 Nyquist 处相位反转，跨奈奎斯特区工作需切换导数核符号 | 多 1 路低速参考 ADC 或参考比较器 + 输入开关扇出电容 |
| **2C. 频率不敏感 / 趋势演化 / Dither 注入法** | `TI019` (ASSCC26 张明磊 V2T-IS)<br>`S024` (ASSCC26 张明磊 4GS/s)<br>`TI083` (ISSCC24 Tao) | 利用 V2T 积分斜率比、时钟边沿抖动解调或采样序列单调趋势演化提取时偏 | $10^4 \sim 10^5$ 点 | 彻底规避传统一阶导数滤波器在跨奈奎斯特区时的符号翻转问题（**Frequency-Insensitive**），但需仔细预算 Dither 注入幅度或斜率检测器比较器失调 | 极低数字逻辑开销 |

---

## 三、补偿执行器（Actuator）选型：模拟调延时线（VDL） vs 纯数字重构（FIR）

| 对比维度 | 模拟时钟微调（Variable Delay Line, VDL） | 纯数字分数延时滤波（Farrow / Taylor Derivative FIR / 矩阵分解） |
|---|---|---|
| **代表卡片** | `ST116`、`S005`、`TI019`、`S024`、`Stepanovic Ch.5` | `TI093` (Le Dortz)、`S001` (TCAS-II 26 Ye 矩阵二进制分解)、`S007` |
| **工作原理** | 数控电容阵列（Shunt-Cap DAC）或精细电流饥饿反相器直接把各路采样边沿拉齐 | 允许模拟采样偏斜存在，在数字域用 $y_{\text{cal}}[n] = y[n] - \Delta t_m \cdot (h_{\text{deriv}} * y)[n]$ 减掉一阶/高阶泰勒误差 |
| **最大优势** | **从源头消除误差，不消耗全速 DSP 乘法器功耗，且天然跨第 1/2/3 奈奎斯特区通用！** | 完全不碰敏感的高速模拟时钟树（**不增加时钟相位噪声/Jitter**），可同时补偿频率相关带宽失配 |
| **核心瓶颈** | ① VDL 步长必须小于 $\sim 5\sim 15\text{ fs}$（否则产生极限环抖动）；<br>② 延时线级数过多会恶化孔径抖动 $\sigma_j$（见 [[TH06-TI-ADC复现与AI-Checker十大工程防坑护栏]]） | ① 数字微分滤波器在 $f_{\text{in}} \to 0.45 f_s$ 以上逼近奈奎斯特边界时需 **25~65 阶抽头**，全速运行功耗巨大（`S001` 用增量矩阵分解降乘法器）；<br>② 跨奈奎斯特欠采样时需重配系数 |
| **黄金折中建议** | **$\le 12\text{ bit}$、$\le 16\text{ GS/s}$ 芯片流片首选模拟 VDL**（粗调反相器 + 细调飞秒级变容管/MOM 电容阵列，总调节范围覆盖 $\pm 3\sigma_{\Delta t} \approx \pm 3\sim 5\text{ ps}$，步长 $\le 10\text{ fs}$） | **$>28\text{ GS/s}$ DSP-SerDes 接收机或宽带仪器**（已有重型数字均衡 FFE，顺带在数字域统一修 Skew + BW Mismatch） |
