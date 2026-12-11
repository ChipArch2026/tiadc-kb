---
type: paper
paper_id: TI071
title: "A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors"
authors:
  - Chi Ho Law
  - Paul J. Hurst
  - Stephen H. Lewis
venue: JSSC
year: 2010
doi: 10.1109/JSSC.2010.2061630
status: 核心图文已读
architecture: "4-channel 11-bit double-sampled pipeline TI-ADC; timing and interchannel memory calibration demonstrated with off-chip software"
channels: 4
fs_gss: 0.16
resolution_bits: 11
process: "0.35 µm 2P4M CMOS"
sndr_db: 61.6
sndr_conditions: "Table II, fin=8.7 MHz, fs=160 MS/s; 44.8 dB without calibration. Fig.18 at fin=43.309 MHz shows 51.6 dB after all listed calibrations, with output downsampled by 37."
sfdr_db: 78.6
sfdr_conditions: "Table II, fin=8.7 MHz, fs=160 MS/s; 47.3 dB without calibration. Fig.18 at fin=43.309 MHz shows 59.6 dB after all listed calibrations, with output downsampled by 37."
power_mw: 594
power_scope: "Table II: 540 mW analog / 594 mW total. With digital calibration the same measured ADC power is listed plus external calibration; all digital calibration was run in off-chip software. Table I's calibration hardware figures are estimates, not measured chip power."
active_area_mm2: "13.3 (Table II); text p.8 says approximately 13.9"

pdf_sha256: 639bd1dfd1891ecc66eca8be444971ce4f561c4646630731b91ced94e15e744d
pdf_pages: "1-13 total; body and key evidence pp.1-11 (print pp.2091-2101); key figures pp.1-3,6,8-10; Tables I-II pp.9,11"
tags: [ti-adc, time-interleaved, pipeline, double-sampling, memory-error-calibration, timing-skew, non-ti-sar, jssc]
venue_group: "JSSC"
arch_family: "ti_pipeline"
signal_domain: "voltage"
primary_category: "流水线、残差与噪声整形"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["流水线、残差与噪声整形"]
mismatch_focus: ["timing_skew"]
---

# A Four-Channel Time-Interleaved ADC With Digital Calibration of Interchannel Timing and Memory Errors

> [!abstract] 一句话结论
> 这篇 JSSC 论文把 **四路交织流水 ADC 的采样时偏与双采样级间记忆误差**作为联合校准对象。作者让两路共享同一 MDAC 运放、在相反时钟相位执行采样/放大，并用已知随机序列相关法估计 memory 系数；时偏校准则用相邻通道数据与 FIR 重构条件抑制交织镜像。硅片结果显示 SNDR/SFDR 明显改善，但数字校准由片外软件完成，因此不能把它表述为已实测的片上后台校准器。

> [!warning] 证据与状态
> 下文按“作者文字 / 原图可见 / 本文推断”区分结论。物理页码指本地 PDF 页，括号中为 JSSC 印刷页码。论文为 **pipeline，不含 SAR 子 ADC**；这是一篇 TI-ADC 校准与双采样的对照论文，不建立 SAR 结构卡。

## 论文入口与原文

- 正式记录：[[TI071 JSSC 2010 Law 160MSps Double-Sampled Pipeline TI-ADC#TI071|TI071]] · 指标总表 · 代表论文与技术路线
- JSSC vol.45 no.10，pp.2091–2103 (2010)，DOI `10.1109/JSSC.2010.2061630`。
- 本地 PDF SHA-256：`639bd1dfd1891ecc66eca8be444971ce4f561c4646630731b91ced94e15e744d`。全文共13个物理页；本次提取并核对正文 PDF pp.1–11。关键整页渲染直接检查 pp.1–3、6、8–11；16张局部图按原页 bbox 以300 dpi裁切，逐项检查。裁图来源、印刷页及bbox见 图源索引。
- “核心图文已读”表示关键架构、校准、电路时序、实测曲线与性能表已核对，不表示晶体管尺寸级复刻或 Cadence/MATLAB 已复现。

## 1. 架构：四路交织流水与双采样 MDAC

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

PDF p.1 Fig.1 是一般 M 路 TI-ADC 的 demultiplexer、并行 ADC 与数字复用示意，不是该芯片全部电路的实现细节。本文具体实现见 PDF p.2 Fig.2–4：4 路、11 bit、总采样率 160 MS/s 的 double-sampled pipeline ADC；Fig.2 画出两路交替的流水级，放大器在两相之间共享。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.4 可见的相位关系是：Channel 1 在 Φ1 采样时，Channel 3 使用其对应的放大相位；到 Φ2 两者角色互换。Fig.16 的开关电容图进一步显示两通道的电容支路经相位开关选接到共享运放。由此能够确认的是**运放/MDAC资源被双相复用**；图中没有给出运放晶体管级实现，不能据此补画器件级拓扑。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

PDF p.8 Fig.15 将每通道流水链画为13级、每级1.5 bit；Fig.16 是 Channels 1/3 的 double-sampled MDAC。按论文总采样率与4路交织均分，单通道平均吞吐为 40 MS/s、总采样周期为 6.25 ns（这是由 160 MS/s 和4路计算得到的派生值，不是 Table II 单列的指标）。作者在 p.9 解释，interchannel memory 校准使其可以使用 double sampling，从而降低模拟面积/功耗；这不代表数字校准逻辑本身集成在芯片内。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.3（PDF p.2）画出每路的 memory calibration，以及通道 offset、gain 和 sample-time error 校准模块。此图表示校准系统划分；实际数字算法在本文测试中由片外软件运行，见 PDF p.8 与 Table II。

## 2. 双采样引入的 interchannel memory error

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**作者模型（PDF p.3 Fig.5）**：共享运放具有有限开环增益且存在非零寄生输入电容，前一相位残留会使后一通道的级间残差带入历史依赖项。它与纯粹的静态通道 offset/gain mismatch 不同；在双采样结构中，前一通道的状态可能污染后一通道的量化输入。

**校准方式（PDF pp.3–4，Fig.5）**：在第 i 级两路相应信号中加入彼此不相关、已知的随机序列 `R1i[n]` 和 `R3i[n]`，峰峰值均为满量程的 1/8。图中显示这些序列与该级 DAC/残差信号一起送入后级；数字端把随机码与重建输出相关，经累加器更新 `β1i`、`β3i`，以估计并补偿交叉通道 memory 系数。论文报告系数约在 50 million samples 后收敛（PDF p.4）。这是作者报告的算法收敛样本数，不是独立硅上收敛时间测量。

这套方法的核心可复现点是让校准扰动可辨认、同时令两路训练序列统计独立。它仍需检查扰动对正常信号/噪声的影响、系数符号约定、各流水级是否共享同一个估计器以及输入统计变化时的收敛行为；论文图文没有提供完整软件源码或全部实现参数。

## 3. 四通道 timing-error calibration 与 FIR 重构条件

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

PDF p.3 Fig.6 先给出两通道 sample-time detector；作者指出直接扩到四路会遇到混叠/通道配对问题。PDF p.6 Fig.11 是四通道方案：Channel 2 的检测结合相邻 Channel 1 与 3；另外的通道沿用前述两通道检测路径，按顺序估计和更新时偏。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

PDF p.6 Eqs. (1)–(4) 给出理想重构条件：输入频率 `ω0` 处各路 FIR 输出按时偏相位加权后应保持目标分量，而在 `ω0 ± ωs/4` 与 `ω0 − ωs/2` 等交织镜像处相互抵消。Eqs. (5)–(8) 在 `|Δti| ≪ T` 的小误差假设下给出近似闭式 FIR 系数关系。这里的图像公式是原文的直接证据；将其概括为“保留基波、抵消交织镜像”是对式子的解释。

作者说明时偏检测要求输入内容低于总采样率的 `fs/8`，本芯片为 20 MHz；四路顺序校准所需样本数约为 50k + 25k + 25k，即约100k samples（PDF p.6）。这限制了它作为宽带实时校准器的直接外推：论文展示的条件不能自动证明任意输入频谱、宽带调制信号下都可观测/无偏。

## 4. 芯片实现与校准位置

PDF p.9（印刷 p.2099）Fig.17 的芯片照片标出四个 ADC 的分组（2&4、1&3）、RNGs 和 clock buffers。作者报告采用 0.35-µm、2P4M CMOS。正文称有源面积约13.9 mm²，而 Table II 给出13.3 mm²；两处存在差异，本文保留原文读数，不自行挑一个“正确”值。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**重要实现边界**：论文 p.8 明确说明本次实验中的数字校准在片外软件执行；Table II 校准列也写作芯片原功耗外加 external calibration。因此，下面 Table I 的校准电路面积/功耗是作者估算的硬件实现，不是这颗实测芯片已集成的数字后台校准功耗。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

| Table I 校准硬件估算 | 0.35 µm 面积 / 功耗 | 0.13 µm 面积 / 功耗 | 性质 |
|---|---:|---:|---|
| Gain calibration + timing detection | 5.0 mm² / 320 mW | 0.7 mm² / 42 mW | 估算 |
| F filters | 14.4 mm² / 920 mW | 2.0 mm² / 120 mW | 估算；占主导 |
| Memory calibration | 1.2 mm² / 80 mW | 0.17 mm² / 10 mW | 估算 |
| Total | 20.6 mm² / 1320 mW | 2.9 mm² / 170 mW | 估算，不并入芯片实测总功耗 |

表中 F-filter 项在0.35 µm估算里是最大项。这提示要把滤波、相关和累加开销单独预算；它不等价于作者报告了一颗1.32-W片上校准器。

## 5. 原文测量与性能边界

默认测试条件（PDF p.9）：1.8 Vpp fully differential input，160 MS/s，3.3 V供电。输入 SHA 在报告结果时被旁路；片外输出数据通路做了降采样。Table II 的温度为25°C。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.18（PDF p.9）用 `fin=43.309 MHz` 比较逐步开启校准的实测频谱。为了减少输出 pin，芯片数据先降采样37倍，图中频率横轴约0–2.2 MHz，是降采样后的谱，不是 ADC 的模拟输入带宽。各阶段标注值如下：

| Fig.18 校准状态 | SNDR | SFDR |
|---|---:|---:|
| 无校准 | 31.2 dB | 32.3 dB |
| 仅 gain mismatch | 32.0 dB | 32.8 dB |
| 加 timing mismatch | 50.0 dB | 56.1 dB |
| 再加 interstage gain calibration | 51.1 dB | 57.1 dB |
| 再加 interchannel memory calibration | 51.6 dB | 59.6 dB |

按图中顺序加入 memory 校准后，相对前一级结果增加0.5 dB SNDR、2.5 dB SFDR；这是对 Fig.18 标签值的差分计算。它说明在该测试点 memory 校准有增益，但不能单凭这一点推导所有输入频率下的普遍改善量。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.19（PDF p.10）显示完整校准下 SNDR 在输入频率到约50 MHz范围保持在50 dB以上，作者将高频性能限制与约12 ps rms采样时钟抖动联系起来。该值是论文给出的时钟抖动说明，不应解释为 TI 校准后的残余 skew。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig.20–21（PDF p.10）为 70 kHz 码密度测试：校准前 INL约 +1.86/−1.8 LSB、DNL约 +0.832/−0.468 LSB；校准后 INL约 +0.674/−0.72 LSB、DNL约 +0.388/−0.356 LSB。Table II 对最大绝对值取整为 INL 1.86→0.72 LSB、DNL 0.83→0.39 LSB。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

| Table II 项目 | 无校准 | 有校准 / 条件 |
|---|---:|---|
| 工艺 / 标称分辨率 | 0.35 µm 2P4M CMOS / 11 bit | 同左 |
| 采样率 / 满量程 | 160 MS/s / 1.8 Vpp | 同左 |
| 供电 / 温度 | 3.3 V / 25°C | 同左 |
| 有源面积 | — | 13.3 mm²（正文另称约13.9 mm²） |
| 功耗（模拟 / 总计） | 540 / 594 mW | 540 / 594 mW + external calibration |
| Max abs INL / DNL @ fin=8.7 MHz | 1.86 / 0.83 LSB | 0.72 / 0.39 LSB |
| SNDR / SFDR @ fin=8.7 MHz | 44.8 / 47.3 dB | 61.6 / 78.6 dB |
| THD @ fin=8.7 MHz | −57.9 dB | −77.8 dB |
| PSRR @ fsupply=0.05 MHz | 63.0 dB | 63.2 dB |
| CMRR @ fin=8.7 MHz | 69.1 dB | 68.9 dB |

Table II 的核心对比是同一采样率和输入频率下的校准开/关结果。`11 bit` 是标称分辨率；论文此表未报告 ENOB，因此这里不把由 SNDR 计算的 ENOB 写成作者指标。SFDR 不跨不同输入频率拼成单一最高值。

## 6. 结论按证据层次区分

| 主题 | 原文 / 图中直接支持 | 我的解释与边界 |
|---|---|---|
| 双采样及共享资源 | PDF p.2 Fig.2–4、p.8 Fig.16：两相交替采样/放大，两个通道支路接入共享MDAC运放 | 可减少模拟放大器资源；实际面积/功耗优势依赖运放负载、相位建立时间和memory校准残差 |
| memory error | p.3 Fig.5 显示跨通道历史路径和 `β` 系数；p.4 给收敛样本数 | 是共享双采样模拟状态所产生的通道记忆效应，不等同一般静态 offset/gain；作者用行为/估计系数补偿 |
| 时偏 FIR | p.6 Fig.11、Eqs.(1)–(8) 给出检测结构与镜像抵消条件 | 属于对已知输入频谱条件下的数字重构/估计；不能外推为无限带宽或任意输入的全时域 skew 测量 |
| 测量改善 | p.9 Fig.18、p.10 Fig.20–21、p.11 Table II | 硅测改善明确；全套数字算法片外运行，不能写成已验证的片上校准功耗/实时实现 |
| 功耗和面积 | p.9 Table I 是校准模块估算；p.11 Table II 是 ADC 测量总结 | 两组数值性质不同；13.3 与约13.9 mm²面积差异也需保留 |

## 7. 对 TI-SAR 研究的启发与复现路线

**分类与可迁移性**：TI071 是 pipeline TI-ADC，非 TI-SAR。对 TI-SAR 更有参考价值的是：若采样网络、MDAC、残差或前端放大器被多个通道/相位复用，历史状态可能形成 memory error；而 FIR/image-cancellation 的时偏检测可作为数字校准思路阅读。它不能证明纯 SAR 子 ADC 中存在相同的误差路径，必须回到具体采样网络和时钟时序验证。

### MATLAB / Python 行为级复现

1. 建立四路交织采样，使用 `fs=160 MS/s`，单通道平均速率40 MS/s；分别注入 offset、gain、静态 timing skew 与带宽差异。再单独打开双采样相邻通道 memory 项，不要把两种误差合并成一个静态增益误差。
2. 按 Fig.5 注入两路互不相关的随机训练序列（峰峰值1/8 FS），计算输出与训练码的相关量并更新 `β`；扫描步长、序列长度和输入统计，检查约50M样本的收敛口径。先实现理想量化器，再加pipeline量化噪声/有限增益模型。
3. 按 Eqs.(1)–(8) 解四路 FIR，首先验证基波保持、交织镜像抑制和小 `Δti/T` 假设；把输入低于20MHz作为论文支持范围，再将更高带宽只作为自己的压力测试。
4. 复现 Fig.18 的43.309MHz测试点及37倍降采样，按图中五种校准状态分别计算SNDR/SFDR；单独报告模型、作者硅测值和片外抽取链。

### Cadence 分块复现

1. 从 Fig.16 建立两相 switched-capacitor MDAC：分别搭建 Channels 1/3 的电容支路和 Φ1/Φ2 开关，再接共享运放；用 transient 检查相位非重叠、每相建立时间和通道交替残留。
2. 扫运放有限增益、输入寄生电容、开关导通电阻、相位偏斜与前一相位残余，测量输出 memory 系数对历史输入的依赖；不要用理想运放后把memory误差“调出来”。
3. 把 ADC 数字估计与模拟块分开：论文算法用片外软件运行，Table I 是0.35/0.13 µm硬件估算，未给本实测芯片集成后的校准功耗。无原始PDK、完整器件尺寸、版图寄生和源码时，结果只能称为电路/算法复现模型。

## 8. 关系与后续阅读

- 本文无 SAR 子级，不新增 SAR 结构卡、结构 Canvas 节点或技术继承边。
- 本轮没有找到足以把 TI071 与知识库中某篇论文建立“同一设计/明确技术演化”关系的原文证据；普通参考文献也不升级为继承关系。书目关系网维持原样。
- 继续跟踪该论文的原文引用时，应分别标为“普通引用”“作者明确采用/改进”“会议/期刊同设计版本”或“机制相似”，不混为一个有向技术路线。

剩余指标二审队列 · 16张原图与bbox · [[00-从这里开始|文献库首页]]
