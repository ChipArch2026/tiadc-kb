---
type: topic
topic_id: TH01
status: 核心理论已核
created: 2026-12-10
updated: 2026-12-10
primary_category: "基础理论与综述"
tags: [topic, super-node, ti-adc, mismatch-model, math-derivation]
---
# TH01 — TI-ADC 四大通道失配时频域数学模型与良率预算速查卡

[[00-从这里开始|← 返回总入口]] · [[TH02-TI-ADC时偏检测与校准全景决策树|TH02 时偏校准决策树 →]] · [[TH06-TI-ADC复现与AI-Checker十大工程防坑护栏|TH06 防坑护栏]]

> [!important] 定位（Knowledge Pyramid 顶层数学契约）
> 本卡汇总 $M$ 通道时间交织 ADC（总采样率 $f_s = 1/T_s$，单通道采样率 $f_s/M$）的**偏移（Offset）、增益（Gain）、采样时刻偏差（Timing Skew）、前端带宽失配（Bandwidth Mismatch）与随机孔径抖动（Aperture Jitter）**闭式时频域公式，作为编写 Python/MATLAB 行为模型、误差诊断 Checker 与制定 SNDR 预算的统一数学基准。
> **原始推导锚点**：`2012_Stepanovic_TI_SAR_Calibration_UCB_EECS-2012-225`（Ch. 2）、`thesis_manar-augmented`（El-Chammas Ch. 2）、`S013`（[[JSSC 2013 Razavi 交织ADC原理与时偏校准]]）、`S012`（[[arXiv 2026 Guichemerre 交织失配频谱与良率]]）。

---

## 一、统一信号模型与杂散频率位置定理

设输入单音信号为 $x(t) = A \cos(\omega_{\text{in}} t)$，$\omega_{\text{in}} = 2\pi f_{\text{in}}$。第 $m \in \{0, 1, \dots, M-1\}$ 个子通道具有失调 $o_m$、线性增益 $g_m = 1 + \Delta g_m$、静态采样时偏 $\Delta t_m$，以及一阶 RC 采样前端传递函数 $H_m(j\omega) = \frac{1}{1 + j\omega/\omega_{p,m}}$（其中 $\omega_{p,m} = \frac{1}{R_{\text{on},m} C_{s,m}}$）。

由于失配序列 $\{o_m\}$、$\{\Delta g_m\}$、$\{\Delta t_m\}$、$\{H_m\}$ 在通道索引 $n$ 上均以 **$M$ 为周期**（$p[n+M] = p[n]$），其离散傅里叶级数仅含 $\frac{k}{M} f_s$（$k = 0, 1, \dots, M-1$）谐波分量，从而决定了**频谱上确定性的杂散落点**：

| 失配类型 | 杂散落点频率 $f_{\text{spur}}$（折叠回第一奈奎斯特区前） | 幅度对 $A$ 的依赖 | 幅度对 $f_{\text{in}}$ 的依赖 | 相位特征（与主信号正交性） |
|---|---|---|---|---|
| **1. Offset Mismatch ($o_m$)** | $\dfrac{k}{M} f_s \quad (k = 1, \dots, M-1)$ | **无关**（零输入仍存在） | **无关**（固定频点 DC 折叠） | 固定相位，不随输入幅度缩放 |
| **2. Gain Mismatch ($\Delta g_m$)** | $\dfrac{k}{M} f_s \pm f_{\text{in}} \quad (k = 1, \dots, M-1)$ | $\propto A$ | **无关**（全频段平坦恶化） | 与输入信号**同相（幅度调制 AM）** |
| **3. Timing Skew ($\Delta t_m$)** | $\dfrac{k}{M} f_s \pm f_{\text{in}} \quad (k = 1, \dots, M-1)$ | $\propto A$ | **$\propto \omega_{\text{in}}$（$+20\text{ dB/dec}$ 随输入频率恶化）** | 与输入信号**正交（$90^\circ$ 相位调制 PM，正比于导数 $\dot{x}(t)$）** |
| **4. 1st-Order BW Mismatch ($\Delta \omega_{p,m}$)** | $\dfrac{k}{M} f_s \pm f_{\text{in}} \quad (k = 1, \dots, M-1)$ | $\propto A$ | 低频段 $\propto \omega_{\text{in}}$（相位项主导）+ $\propto \omega_{\text{in}}^2$（幅度项） | **同时产生同相（AM）与正交（PM）失真** |
| **5. Random Clock Jitter ($\sigma_j$)** | **全奈奎斯特带白化底噪抬升**（无离散杂散） | $\propto A$ | $\propto \omega_{\text{in}}$（高频 SNR 地板） | 随机非周期相位噪声 |

> [!tip] 写自动误差诊断 Checker 的判据
> 1. 频谱在 $\frac{k}{M}f_s$ 处出现与 $f_{\text{in}}$ 无关的固定谱线 $\Rightarrow$ **Offset 失配**；
> 2. 频谱在 $\frac{k}{M}f_s \pm f_{\text{in}}$ 处出现镜像谱线：分别扫低频 $f_{\text{in,low}}$ 与高频 $f_{\text{in,high}}$——若杂散功率不变则为 **Gain 失配**；若按 $20\log_{10}(f_{\text{in,high}}/f_{\text{in,low}})$ 抬升则为 **Timing Skew（或低频等效 RC 带宽失配）**！

---

## 二、闭式杂散功率与期望 $\text{SNDR}$ 上界公式

定义通道间周期序列的离散傅里叶系数（$k = 1, \dots, M-1$）：
$$
O_k = \frac{1}{M}\sum_{m=0}^{M-1} o_m e^{-j\frac{2\pi}{M}km}, \qquad
G_k = \frac{1}{M}\sum_{m=0}^{M-1} \Delta g_m e^{-j\frac{2\pi}{M}km}, \qquad
\mathcal{T}_k = \frac{1}{M}\sum_{m=0}^{M-1} \Delta t_m e^{-j\frac{2\pi}{M}km}
$$

对于小失配（$\omega_{\text{in}} |\Delta t_m| \ll 1$），采用一阶泰勒展开 $x(nT_s + \Delta t_{n \bmod M}) \approx x(nT_s) + \Delta t_{n \bmod M}\dot{x}(nT_s)$：

1. **Offset 杂散总功率与 $\text{SNR}_{\text{os}}$**（设零均值通道样本方差 $\sigma_{\text{os}}^2 = \frac{1}{M}\sum_{m=0}^{M-1}(o_m - \bar{o})^2$）：
   $$
   P_{\text{os,spurs}} = \sum_{k=1}^{M-1} |O_k|^2 = \sigma_{\text{os}}^2, \qquad
   \text{SNR}_{\text{os}} = \frac{A^2 / 2}{\sigma_{\text{os}}^2}
   $$
2. **Gain 失配镜像总功率与 $\text{SNR}_{\text{gain}}$**（$\sigma_g^2 = \frac{1}{M}\sum_{m=0}^{M-1}(\Delta g_m - \overline{\Delta g})^2$）：
   $$
   P_{\text{gain,spurs}} = \frac{A^2}{2}\sum_{k=1}^{M-1} |G_k|^2 = \frac{A^2}{2}\sigma_g^2, \qquad
   \text{SNR}_{\text{gain}} = \frac{1}{\sigma_g^2} = -20\log_{10}(\sigma_g)\text{ [dB]}
   $$
3. **Timing Skew 镜像总功率与 $\text{SNR}_{\text{skew}}$**（$\sigma_{\Delta t}^2 = \frac{1}{M}\sum_{m=0}^{M-1}(\Delta t_m - \overline{\Delta t})^2$）：
   $$
   P_{\text{skew,spurs}} = \frac{A^2}{2} \omega_{\text{in}}^2 \sum_{k=1}^{M-1} |\mathcal{T}_k|^2 = \frac{A^2}{2} (2\pi f_{\text{in}} \sigma_{\Delta t})^2, \qquad
   \text{SNR}_{\text{skew}} = \frac{1}{(2\pi f_{\text{in}} \sigma_{\Delta t})^2} = -20\log_{10}(2\pi f_{\text{in}} \sigma_{\Delta t})\text{ [dB]}
   $$
   > **注（良率与有限通道数 $M$ 修正，详见 `S012` Guichemerre 2026）**：若各通道 $\Delta t_m \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, \sigma_t^2)$，由于公共平均延时 $\overline{\Delta t}$ 不产生交织杂散，单颗芯片上的**实际杂散总功率期望值**为 $\mathbb{E}[P_{\text{skew,spurs}}] = \frac{M-1}{M}\frac{A^2}{2}(2\pi f_{\text{in}} \sigma_t)^2$（特别地，$M=2$ 两路交织时杂散集中在 $f_s/2 - f_{\text{in}}$ 单根谱线上，平均杂散功率带 $\frac{1}{2}$ 因子！）。

4. **一阶 RC 采样带宽失配与低频时偏等效关系（电路晶体管级 $W/L \to \text{Skew}$ 桥梁）**：
   对一阶采样网络 $H_m(j\omega) = \frac{1}{1 + j\omega \tau_m}$（$\tau_m = R_{\text{on},m} C_{s,m} = 1/\omega_{p,m}$），在 $\omega_{\text{in}} \tau_m \ll 1$（即采样前端 $-3\text{ dB}$ 带宽远高于 $f_{\text{in}}$）时作二阶展开：
   $$
   H_m(j\omega_{\text{in}}) = \frac{1}{1 + j\omega_{\text{in}}\tau_m} \approx 1 - j\omega_{\text{in}}\tau_m - \omega_{\text{in}}^2 \tau_m^2
   $$
   与纯延时因子 $e^{-j\omega_{\text{in}}\Delta t_m} \approx 1 - j\omega_{\text{in}}\Delta t_m$ 对照立即得出：
   - **虚部（一阶主导项）完全等效为采样时偏**：$\Delta t_{\text{eq},m} = \Delta \tau_m = \Delta(R_{\text{on},m} C_{s,m})$！这意味着自举采样开关 $W/L$ 失配引起的 $\Delta R_{\text{on}}$ 在中低频下**直接表现为 Timing Skew**，可在 Virtuoso 中用廉价的 DC + Monte Carlo 估出 $\sigma_{R_{\text{on}} C_s}$；
   - **实部（二阶残余项）表现为频率相关增益失配**：$\Delta g_{\text{bw},m}(\omega_{\text{in}}) \approx -\frac{1}{2}\omega_{\text{in}}^2 \Delta(\tau_m^2)$（精确模值为 $|H_m| \approx 1 - \frac{1}{2}\omega_{\text{in}}^2 \tau_m^2$）。当 $\omega_{\text{in}}$ 逼近 $\omega_p$（如 >20 GS/s 超宽带前端）时，仅调时钟延时线（VDL）只能消去相位项，**无法消去实部频率相关幅度滚降**，必须引入宽带前端共享 T/H 或多抽头 FIR 带宽均衡（见 `TI001`、`TI043`、`S001`）。

---

## 三、典型设计/流片快速手算量级表（Nyquist 输入 $f_{\text{in}} \approx f_s/2$）

要使单类误差自身的 $\text{SNR}_{\text{err}} \ge 6\cdot N_{\text{target}} + 10\text{ dB}$（留足约 $8\text{ dB}$ 裕量不吃掉量化与热噪声预算）：

| 目标有效位 / 目标 $\text{SNR}_{\text{err}}$ | 总采样率 $f_s$ | Nyquist $f_{\text{in}}$ | 允许最大增益失配 $\sigma_g$ | 允许最大未校准时偏 $\sigma_{\Delta t}$ |
|---|---:|---:|---:|---:|
| **8-bit 级**（如 ISSCC 2025 24.7：目标 $\text{SNR}_{\text{err}} = 56\text{ dB}$） | $10\text{ GS/s}$ | $5\text{ GHz}$ | $0.16\%$ | **$50.5\text{ fs}_{\text{rms}}$** |
| **10-bit 级**（如 A-SSCC 2026 张明磊组 `TI019`：目标 $\text{SNR}_{\text{err}} = 68\text{ dB}$） | $6.4\text{ GS/s}$ | $3.2\text{ GHz}$ | $0.04\%$ | **$19.8\text{ fs}_{\text{rms}}$** |
| **12-bit 级**（如 CICC 2026 `TI002`：目标 $\text{SNR}_{\text{err}} = 78\text{ dB}$） | $4.0\text{ GS/s}$ | $2.0\text{ GHz}$ | $0.013\%$ | **$10.0\text{ fs}_{\text{rms}}$** |

> **物理直觉结论**：28nm CMOS 下反相器缓冲链与自举开关天然随机失配通常在 **$200\text{ fs} \sim 1.5\text{ ps}_{\text{rms}}$** 量级。因此一旦 $f_s \ge 2\text{ GS/s}$ 且分辨率 $\ge 8\text{ bit}$，若无**顶层共享采样边沿（Master T/H / 公共采样时钟）**或**前后台时偏校准**，$\text{SNDR}$ 必然被卡死在 $35\sim 45\text{ dB}$！
