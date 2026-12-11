---
card_id: "ST125"
layer: "L2"
card_type: "structure_card"
title: "RDA 与残差相关参考：两路流水线 SAR 的级间增益误差抑制"
paper_id: "TI025"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "A-SSCC"
research_group: "其他高校与工业界"
calib_mode: "background"
primary_category: "流水线、残差与噪声整形"
source: "tiadc-kb 0.9.0-preview.1"
---

# RDA 与残差相关参考：两路流水线 SAR 的级间增益误差抑制

> [!info] 证据范围
> 原始 A-SSCC PDF 物理 p.279（印刷 p.241）正文与 Eq.(1)–(2)、物理 p.280（印刷 p.242）Fig.1–6 均已重新渲染并直接查看。以下拓扑根据 Fig.1–3；实测边界根据 Fig.4–6。300-dpi 裁图、PDF point bbox 和源路径见 原图来源索引。

## 核心结构

### Fig.1：RDA、参考生成与取消 CDAC

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**图中可见**：Stage 1 residue 驱动 RA；RA 输出同时用于 residue 处理和极性判定。辅助 `CA=40fF` 经 FVF 产生差分 `VRCP/VRCN`；八位 `CC=165fF` 由 `SCC[1:8]` 控制并连到 Stage 2 节点。原文另给 `CDAC1=2pF`、`CDAC2=160fF`。作者称 cancellation CDAC 复用第二级 attenuation capacitor，避免对 RA 增加额外负载。

**机制解释**：有限开环增益使闭环残差 `VRES` 不为零，导致级间增益误差。RDA 让 PD 判断误差方向，再改 `CC` 形成的第二级 DAC 电压 `VDAC2=VSP2−VSN2`，让残差逐周期减小。这是基于原文工作步骤的解释；图中没有完整列出全部开关相位边沿。

### Fig.2：更新码和收敛示意

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Step 1 采集 residue 相关参考，Step 2 关闭 RA 并切换 `CC`，Step 3 以开环放大后的 `VO` 极性更新 counter。初值为 `11000000`；作者给出的示例在 17 次 convergence cycles 后到达 `11010000`，并在其相邻码 `11010001` 间循环。图为码值过程示意，不是论文给出的硅上收敛时间测量。码更新在下一周期生效；RTL/晶体管级复现时须明确 PD 采样沿、counter更新沿和 `CC` 生效沿。

### Fig.3：TI-SAR 架构与残差放大器

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 两路各 400MS/s 交织为 800MS/s；每路 7-bit SAR1、RA 级间增益 32×、7-bit SAR2，含 1-bit overlap，最终标称 13-bit。
- RA 为两级 bias-free cascaded inverter-based amplifier，原图可见 M1–M18 和每级 CMFB；正文报开环增益 43dB。未给 W/L、偏置或版图，不能据示意图补造晶体管尺寸。
- `CKIN` 驱动时钟生成与 de-skew 模块。正文说明基于 autocorrelation 的时偏检测，并由片上 clock de-skew 减小时序失配；检测逻辑的片上/片外边界没有说明。

## 关键公式

物理 p.279 Eq.(1) 将 `CC` 码映射到等效闭环增益：

$$
A_{\mathrm{ECL}}=A_{\mathrm{CL}}\left(1+\frac{2A_{\mathrm{FVF}}C_C N_{\mathrm{CN}}}{255C_{2\mathrm{TOT}}}\right).
$$

Eq.(2) 给目标闭环增益 `K` 时的 `CC` 下限：

$$
C_C>\frac{C_{2\mathrm{TOT}}\left(\frac{K}{A_{\mathrm{CL}}}-1\right)}{2A_{\mathrm{FVF}}}.
$$

定义：`A_FVF=0.75`，`N_CN` 为 0–255 counter 值，`C_2TOT=CDAC2+CC+32·CF/33=400fF`。这些式子可作为行为级复现入口；要流片仍缺器件尺寸、寄生、噪声/稳定性和详细时序。

## 指标和校准边界

- **实测**：800MS/s、345MHz 输入时 SNDR/SFDR=64.69/76.78dB；47MHz 时 65.04/81.65dB。Fig.4 使用 65536-point FFT、125× decimation；细节见 TI025 A-SSCC 2025 Li 800MSps 13b 2路 TI-Pipeline-SAR。
- **芯片指标**：28nm、1V、1.6Vpp differential full-scale、0.037mm²、11.44mW；Walden FoM 10.20fJ/conv.-step、Schreier FoM 170.13dB。测试输入 buffer 是否包含于 11.44mW 未明确，片外 offset/gain 数字校准能耗不包含。
- **校准**：RDA 内部抑制 ISGE；comparator/RA 上电前台 offset calibration；时偏由 autocorrelation 估计并用片上 clock de-skew 修正；通道 offset/gain 数字校正片外。不能简化为“整套 TI mismatch 后台校准全片上”。
- **仿真而非实测**：RDA 等效 OL gain/SQNR 增益、8-bit CC 下 gain error≤2.3%、PVT 下 SQNR≥75.5dB；Fig.3 offsets 及 FVF noise/THD 数据也属于仿真。

## 复现与关系

1. 先用 Eq.(1)–(2) 写行为模型，验证 `CC` 阶梯和相邻码极性循环。
2. 单独搭建 RA、FVF、PD、`CC` 网络，检查 200ps extra latency、负载、CMFB、PVT 与 offset。
3. 再接 7b+7b/1-bit overlap SAR 与两路 400MS/s 交织；将片上 de-skew 与片外 gain/offset 计算分开建模。
4. 用 Fig.4 的 65536点 FFT、125×抽取和 47/345MHz 条件对齐基准。

这是建议复现次序，尚未执行。与 TI-SAR结构 018 2026 核心图文、TI-SAR结构 023 2025 核心图文、TI-SAR结构 044 2018 已核对核心图文 是结构方法对照；本轮没有新增原文引用关系或 `derived_from` 关系。

## 结构导航与原论文（自动索引）

- **原论文**：TI025 A-SSCC 2025 Li 800MSps 13b 2路 TI-Pipeline-SAR；**总表**：TI025
- **功能分类**：CDAC与参考网络、流水线、残差与噪声整形、TI-ADC整机与交织组织
- **全库入口**：00-从这里开始 · 02-电路结构卡全集 · 原图来源索引
