---
card_id: "TH06"
layer: "L1"
card_type: "topic"
title: "TH06 — TI-ADC 电路复现与 AI Checker 十大工程防坑护栏（Safeguard Checklist）"
paper_id: ""
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# TH06 — TI-ADC 电路复现与 AI Checker 十大工程防坑护栏（Safeguard Checklist）

← 返回总入口 · TH01 失配公式 · TH02 校准决策树

> [!caution] 为什么必须立这张防坑护栏卡？（人对 Testbench 负责！）
> 无论是自己搭建 TI-ADC 电路，还是让 AI 自动迭代尺寸/写校准代码，**最危险的错误从来不是仿真跑不通，而是 Testbench 漏测了边界激励，导致看似“校准后 ENOB 飙升 3 bit”，实则一换输入频率或一上版图立刻崩盘**。以下 10 条铁律全部提炼自本库 120+ 篇流片论文的 `实现边界` 与你自己的 28nm SAR 后仿经验，写 Testbench / Checker 时必须逐条勾验！

---

## 十条硬性工程护栏（SG-01 ~ SG-10）

### SG-01：严禁把“短样本循环重放”当成独立样本收敛结果（28nm SAR 项目实际踩过的第一准则）
- **陷阱现象**：把 1024 点瞬态仿真数据循环拼接 16 次喂给 LMS 后台校准，ENOB 看似从 8.29 bit 涨到 11.63 bit，实际上权重对这 1024 个固定相位样本发生了**周期过拟合（Overfitting to Periodic Pattern）**！
- **Checker 硬约束**：验收数字校准收敛与稳态性能时，**训练段（Training）与评估段（Evaluation FFT）必须使用完全不重叠的独立样本（或不同非相干/互质频点测试音）**，且必须冻结或继续运行权重观察其在切换输入频率后的泛化保持能力。

### SG-02：时偏后台校准 Testbench 必须扫过「相关盲区频点」与「跨奈奎斯特区」
- **陷阱现象**：只在单一“幸运频点”（如 $f_{\text{in}} \approx 0.19 f_s$）验证相邻自相关或一阶导数时偏校准，一碰到 **$f_{\text{in}} \to f_s/2$、$f_{\text{in}} = f_s/4$ 或窄带调制双音**，误差检测器增益归零甚至**符号反转导致正反馈发散**（见 `S006`、`S007`、`Stepanovic Ch.4`）！
- **Checker 硬约束**：时偏校准验收激励必须至少包含 4 组工况：① 低频单音（$0.05 f_s$）；② $f_s/4$ 附近单音；③ 近 Nyquist 高频单音（$0.47 f_s$）；④ 高斯带限多音/QAM 随机包络信号，检查权重是否零漂移、无符号翻转。

### SG-03：参考通道轮转周期必须与主通道数 $M$ 互质（Relative-Prime / Pseudo-Random）
- **陷阱现象**：$M=4$ 路 TI-ADC 配 1 路参考通道，若参考通道每隔 4 个周期固定对齐同一通道，其接入开关的采样电容 $C_{\text{ref}}$ 会对输入信号源造成周期性负载调制，直接在频谱上制造出**新的人工交织杂散**！
- **Checker 硬约束**：参考通道步进周期 $N_{\text{ref}}$ 必须满足 $\gcd(M, N_{\text{ref}}) = 1$（或采用伪随机抖动轮转，详见 `S004` Mabilangan 2026 RPR-MAD），且 Testbench 的信号源必须串联真实 **50 $\Omega$ 源阻抗 + 封装键合线电感 $L_{\text{bond}}$**（绝不能用理想零内阻 `vsin` 直接硬驱采样网表！）。

### SG-04：必须先收敛 Offset 与 Gain，或验证 Gain 失配对 Skew 检测器的交叉污染
- **陷阱现象**：在无参考自相关法中，$\Delta g_m$ 与 $\Delta t_m$ 在相关矩阵中存在耦合项；若带 $1\%$ 增益失配直接开大步长 Skew 环路，Skew VDL 会被错误拉偏去抵消增益误差，换一个输入频率立刻出现巨型镜像杂散。
- **Checker 硬约束**：仿真初始化必须**同时注入三类随机失配**（例如 $\sigma_{\text{os}} = 5\text{ mV}$、$\sigma_g = 0.5\%$、$\sigma_{\Delta t} = 1\text{ ps}$），不允许在 $\Delta g_m = 0$ 的洁净假设下单独吹嘘 Skew 算法收敛精度。

### SG-05：模拟可变延时线（VDL）必须联合检查「步长量化极限环」与「附加随机 Jitter」
- **陷阱现象**：为了追求 $\pm 10\text{ ps}$ 大调节范围在采样时钟路径上串了 8 级慢速反相器延时链，结果静态 Skew 修掉了，采样时钟随机热噪声抖动 $\sigma_j$ 却从 $40\text{ fs}$ 恶化到 $250\text{ fs}$，高频全带底噪塌陷，怎么校准都救不回来！
- **Checker 硬约束**：对模拟 VDL 必须跑 Spectre **PNOISE（Edge-Crossing Jitter / Sampled Jitter）**，确保 VDL 贡献的积分随机抖动 $\sigma_{j,\text{VDL}} < \frac{1}{3}\sigma_{j,\text{budget}}$，且最小调节步长 $\Delta t_{\text{LSB}} \le 0.5 \sigma_{\Delta t,\text{target}}$。

### SG-06：严格区分 `complete_lanes`（完整通道速率）与 `partial_backend` / `shared_stages`
- **陷阱现象**：某论文宣称“4 GS/s 4-way TI-Pipelined-SAR”，误以为每条单通道子 ADC 能跑 1 GS/s；拆开原图才发现首级是 1 个 4 GS/s 共享 MDAC，只有第二级细 SAR 是 4 路 1 GS/s，或者反过来首级单通道 2.8 GS/s、第二级拆 4 路 700 MS/s（如 `S026`、`S028`）。
- **检索与对比硬约束**：调用本库 `query_performance` 对比单通道速度时，默认 `include_partial=False` 只比完整独立子通道（`complete_lanes`）；跨架构对比必须注明 `channel_scope`。

### SG-07：严格核查功耗口径（`power_scope`）——片外校准、输入缓冲与参考缓冲不能漏算
- **陷阱现象**：直接拿一篇“核心功耗 2.4 mW（不含输入缓冲、参考外供、数字校准在 FPGA 片外完成）”的 FoM 去压另一篇“含片上高速推挽输入 Buffer + 片上 LDO/参考缓冲 + 片上全套数字 LMS 引擎共 25 mW”的工业完整芯片！
- **对比硬约束**：汇报和选型对比表中必须单独列明 **是否含片上 Input Buffer、是否含片上 Reference Buffer、数字校准在 On-Chip 还是 Off-Chip**。

### SG-08：Sub-Radix / 流水线级间冗余窗口必须覆盖「动态失调 + 参考未稳态踢回」之和
- **陷阱现象**：静态 DC 下算出的冗余量够用，一跑满速动态采样，前几拍 MSB 大电容翻转把参考电压拉塌（Reference Droop），叠加比较器动态输入共模跳变引起的动态失调，超出非二进制（如 Radix 1.86）或级间 1-bit 冗余纠正上限，出现不可逆缺码（Missing Codes）。
- **Checker 硬约束**：在包含真实参考缓冲输出阻抗与退耦电容的瞬态仿真中，检查最大未决残差是否始终落在下一级满量程的 $\pm 75\%$ 安全区内。

### SG-09：电压-时间混合（VTC/TDC）架构必须跑全工艺角 + 温度梯度（$-40^\circ\text{C} \sim 125^\circ\text{C}$）增益漂移
- **陷阱现象**：TT $27^\circ\text{C}$ 下 $K_{\text{V2T}}$ 调得刚好对齐粗级 $1\text{ LSB}$，一换 `SS 125°C` 或 `FF -40°C`，$K_{\text{V2T}}$ 漂移 $\pm 25\%$，直接撑爆 TDC 量程或产生粗细拼接死区！
- **Checker 硬约束**：任何开环时间域转换级与开环动态残差放大器都必须验证其片上 PVT 跟踪环路或后台数字增益自适应在极端 `SS/FF + 温度 + ±5% VDD` 角下的闭环锁定能力。

### SG-10：版图对称性与时钟树物理走线偏斜预算必须在原理图阶段前置
- **陷阱现象**：原理图假定各通道天然 Skew 只有 $300\text{ fs}$，版图随便拉非对称时钟总线导致固定物理走线 Skew 高达 $4\text{ ps}$，直接顶穿模拟 VDL 的最大调节范围（$\pm 2\text{ ps}$）而彻底无法校准！
- **物理前置约束**：多通道交织版图必须采用严格 H-Tree 等长屏蔽时钟分发与通道镜像对称阵列，VDL 总调节量程需按 `3σ 器件随机失配 + 后仿寄生提取固定偏斜 + 50% 安全裕量` 设计。
