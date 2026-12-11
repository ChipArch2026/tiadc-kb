---
card_id: "TH03"
layer: "L1"
card_type: "topic"
title: "TH03 — 高速交织采样前端与层级交织器演进树（1 GS/s → 128 GS/s）"
paper_id: ""
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# TH03 — 高速交织采样前端与层级交织器演进树（1 GS/s → 128 GS/s）

← 返回总入口 · 78张结构卡全集 · 采样前端时间线

> [!important] 定位
> 在所有 $>2\text{ GS/s}$ 的 TI-ADC 中，**决定整机高频有效带宽（ERBW）与高频 SFDR 天花板的从来不是后端 SAR 逻辑，而是最前端的输入缓冲器（Input Buffer）+ 层级交织采样网络（Sampling Interleaver）**。本卡串联库内 22 张采样自举结构卡与 51 张整机交织组织卡，梳理从 $1\text{ GS/s}$ 到 $128\text{ GS/s}$ 的四代拓扑演进。

---

## 一、四代交织采样前端拓扑演进谱系

```mermaid
flowchart LR
 G1["第一代 (≤ 2~4 GS/s, ≤ 8路)<br/>无缓冲直接多路并列自举开关<br/>(Direct Parallel Bootstrap)"] --> G2["第二代 (4~12 GS/s, 4~16路)<br/>单一主采样保持 + 分时下发<br/>(Master T/H · Shared Front-End)"]
 G2 --> G3["第三代 (10~64 GS/s, 16~64路)<br/>两级/三级层级交织器 + 源跟随缓冲<br/>(M1 × M2 Hierarchical T/H)"]
 G3 --> G4["第四代 (20~128 GS/s, RF/光通信)<br/>量化/积分嵌入电流模或线圈带宽扩展前端<br/>(T-Coil + Buffer/V2T-Embedded HSI)"]
```

### 1. 第一代：直接并列顶板/底板自举采样（Direct Parallel Bootstrapped Switches）
- **适用区间**：$f_s \le 3\sim 4\text{ GS/s}$，通道数 $M \le 4\sim 8$，无需高功耗片上输入 Buffer（外部巴伦直接驱动）。
- **核心痛点**：$M$ 路采样开关关断态寄生电容 $(M-1)C_{\text{off}}$ + 走线电容并联挂在输入端，限制 $-3\text{ dB}$ 输入带宽；且多路异相采样在输入端产生周期性电荷踢回（Kickback），若前级驱动源阻抗非零会直接转化为通道间串扰杂散。
- **本库关键结构卡参考**：`S005`（ASSCC 2024 Gu 1.2 GS/s 8路 TI-SAR）、`S034`（速度增强型自举开关，栅极快速充电路径压缩导通延迟）。

### 2. 第二代：公共首级采样 / Master T&H 免时偏前端
- **代表卡片**：`TI092`（ISSCC 2014 Le Tual 10 GS/s FDSOI Master T&H）、`TI002`（CICC 2026 Cao 单采样四路MDAC与后台位权校准 4 GS/s 12b 共享 T/H 四路 TI-MDAC）、`S009`（5 GS/s 10b 无源 T/H 辅助 TI-Pipelined-SAR）。
- **核心优势**：所有子通道共享同一个采样主时钟边沿，**从根源上把通道间 Timing Skew 压到近零**，省去复杂后台时偏检测环路。
- **工程代价与边界**：主 T/H 必须在短短半个总时钟周期 $T_s/2$ 内完成采样与保持建立（对 $4\text{ GS/s}$ 12b 而言建立时间仅 $\sim 100\text{ ps}$！），无源电荷重分配还会引入电容分压衰减（Signal Attenuation），需要后级高增益低噪声残差放大器（如 `TI002`）把信噪比补回来。

### 3. 第三代：$M_1 \times M_2$ 层级交织采样前端（Hierarchical Sampling Interleaver, HSI）
- **代表卡片**：`TI095`（ISSCC 2013 Janssen $4 \times 16 = 64$ 路 3.6 GS/s 11b）、`TI043` / `TI047`（TI043 与 TI047 高速TI-SAR架构对照 28–56 GS/s 级 $4\times 8$ 层级交织）、`TI003`（CICC 2026 Liu 张明磊 12GSps 层级共享欠采样ADC 40 GHz Ka 频段 HSI）。
- **为什么必须分层？**
 若把 64 路子 SAR 直接挂到同一根输入总线上，总线寄生高达数 $\text{pF}$，带宽跌破 $2\text{ GHz}$。改成 **4 路高速前端 Rank-1 T/H Buffer $\times$ 每路扇出 8~16 路低速 Rank-2 SAR** 后：
 1. **输入总线只看得到 4 路 Rank-1 开关**，寄生立降一个数量级，配合片上 T-coil 电感峰化可把输入带宽推至 $25\sim 60\text{ GHz}$；
 2. **时偏问题被降维**：只有最前面的 **4 路 Rank-1 采样边沿** 采样连续模拟高频输入（只需校准 3 个独立的 Rank-1 时偏参数！）；后面的 64 路 Rank-2 开关采的是 Rank-1 已经保持住的**准静态阶梯电压**，彻底对时偏免疫！

### 4. 第四代：缓冲器/时间积分融合型超宽带前端（Buffer-Embedded & Current-Integrating / V2T Samplers）
- **代表卡片**：`TI081`（TI081 A-SSCC 2026 Kim 128GSps 6b 16路 TI-Pipeline-SAR 伯克利 A-SSCC 2026 128 GS/s >60 GHz BW 层级电流积分采样 + VTC）、`TI019`（A-SSCC 2026 Zhang V2T-IS 6.4GSps ADC 张明磊教授组 V2T 积分采样超前量化）。
- **核心突破**：传统高速输入源跟随器（Source Follower / Push-Pull Buffer）只消耗几十毫瓦直流功耗却不贡献任何增益或量化；第四代前端将**跨导缓冲电流直接对采样电容做定时积分并顺带完成电压-时间转换（V2T）或粗量化**，一举消除独立输入缓冲器与独立 VTC 的级联噪声与非线性叠加！

---

## 二、自举开关（Bootstrapped Switch）高频设计三大铁律（T28 流片必核）

1. **栅源过驱动恒定但体效应（Body Effect）仍在调制 $V_{\text{th}}(V_{\text{in}})$**：深 N 阱（DNW）工艺中若将采样 NMOS 衬底接源端需注意大深阱对地寄生电容直接挂在输入端吞噬带宽；高速前端常采用小尺寸超低阈值（ULVT）管配栅端快速预充辅助管（Speed-Enhanced Bootstrap，见 `S034`）来压缩高频相位非线性（HD3）。
2. **关断态信号馈通（Feedthrough）抵消**：$>10\text{ GHz}$ 输入信号会通过主采样管 $C_{gd}/C_{ds}$ 直接馈通到保持节点破坏保持态平坦度，必须配置交叉耦合虚拟中和电容（Cross-Coupled Dummy Neutralization MOSFETs）。
3. **采样时钟下降沿陡峭度决定孔径抖动与非线性时偏**：决定采样精度的唯一时刻是**关断下拉通路**；自举电路的放电下拉路径绝不能串过多逻辑门，必须由最干净的低抖动主时钟直接快速拉低栅极！
