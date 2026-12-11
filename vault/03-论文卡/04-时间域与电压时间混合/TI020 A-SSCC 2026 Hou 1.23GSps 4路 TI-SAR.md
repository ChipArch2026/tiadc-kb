---
type: paper
status: 核心图文已读
created: 2026-11-04
updated: 2026-11-09
venue: "A-SSCC"
year: 2026
author: "Yong-Jun Hou; Yu-Hsiang Huang; Chih-Cheng Hsieh"

pdf_page: "222-223"
architecture: "4路5-bit粗SAR + 共享5-bit VTC/Flash-TDC细级"
process: "28 nm"
power_scope: "4.14 mW@0.9 V；四路粗SAR offset/gain求值片外，VTC offset一次片上校准"
channels: 4
fs_gss: 1.23
resolution: "9.3 bit（Fig. 6性能表）；10-bit数字输出架构"
sndr_db: 52.61
sfdr_db: 60.58
power_mw: 4.14
tags: [paper, ti-sar]
aliases: ["TI-SAR 020 2026 核心图文文献卡", "TI-SAR 020 补录文献卡"]
venue_group: "A-SSCC"
arch_family: "ti_sar"
signal_domain: "voltage_time"
primary_category: "时间域VTC/TDC与时量化"
calib_mode: "background"
research_group: "其他高校与工业界"
circuit_modules: ["时间域VTC/TDC与时量化"]
mismatch_focus: ["timing_skew"]
paper_id: TI020
---
# A 9.3-bit 1.23-GS/s Time-Interleaved Hybrid ADC with Shared Fine Stage Using Gm-Switching VTC

> [!info] 原文核验范围
> 直接渲染并目视核对合订本 PDF 物理页 222–223（印刷页 195–196）：正文、Fig. 1–6。该记录是两页会议论文的核心图文核读，不代表器件级版图复现。

## 主要结论

论文把四路低速粗 SAR 与单个共享细级结合：每路做 5-bit 粗量化，随后由共享 5-bit VTC/Flash-TDC 完成时间域细量化；整体输出架构为 10 bit，Fig. 6 报告 9.3-bit resolution，并使用 0.7-bit 冗余减轻 coarse-to-fine 权重误差。共享使细级模拟硬件不必在四路重复，但共用路径的误差会成为全局误差。

作者进一步提出 Gm-switching VTC 和流水读出。正文中的约 9% 细级延迟缩短、流水读出的约 10% 延迟缩短与小于 4% 的额外功耗均为仿真结论；作者报告组合后整体转换速度/吞吐提升约 19%，不应写成硅上实测收益。

## 架构和交织时序：Fig. 1–2

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 1 是作者对流水线残差放大、传统交织 coarse-fine 与本文共享细级架构的定性比较。图中文字表达作者对硬件量、通道失配和功耗效率的判断；它不是跨芯片的同条件实测比较。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 2 可见四个带 bootstrap 采样前端的粗 SAR 子 ADC、各自的 DAC/比较器和通道时钟；四路残差送到单一共享 VTC，再由 Flash TDC、温度码寄存和 T2B 编码形成细码，末端对齐粗细结果。图中每路约 308 MHz、通道周期约 3248 ps，共享细级时间槽约 812 ps、总采样率约 1.23 GS/s；这是架构时序标注，不是单独的测试测量值。

正文给出的量化划分是每路 5-bit 粗 SAR + 共享 5-bit 细级，0.7-bit redundancy 用于补偿粗细级权重误差。由 Fig. 1–2 的块图可确认 10-bit 输出路径；性能表将实测/报告 resolution 写为 9.3 bit，两种口径分别保留。

## Gm-switching VTC 的电路观察：Fig. 3

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

**原文说明**：选通直接放在差分输入对，通道切换经源/漏端开关实现；未选通输入对在漏、源节点均被拉到地，目的是隔离并阻止粗量化期间的反向耦合。共享细级还用四组可编程 4-bit 电容阵列做输入对失配前台校准。

**图中可见**：多个通道输入支路由 `sw` / `rst` 控制并汇入共享 `vip_drain` / `vin_drain` 节点，节点接 C-bank 和差分时间输出 `Tp` / `Tn`；下方还画有 VTC 复位、VTC+TDC 与 TM2B 的时序。可解释为“选择一组输入对驱动共享转换节点”，但论文没有给出可直接照抄的器件尺寸、完整版图寄生或 PDK 参数。

图中对比了 residue-switching constant-slope、common-mode、dynamic VTC 与 proposed Gm-switching。作者把减少通道间反馈路径和缩短共享细级延迟作为优点；约 9%/10%/19% 数值对应正文仿真，不是图中的实测值。

## 硅上测量与指标边界：Fig. 4–6

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 4 的两条频谱均标注 1.2312 GS/s、输出抽取 513 倍：输入 76.724 MHz 时 SNDR/SFDR=52.95/65.75 dB；输入 615.524 MHz 时为 52.61/60.58 dB。第二个点接近 Nyquist。曲线是不同输入频率下的 SNDR/SFDR 测量。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 5 包含采样率扫描、跨芯片/供电扫描、功耗分解及 DNL/INL。正文与图给出 0.9 V、1.6 Vpp differential input、28 nm prototype，面积 0.0176 mm²；Nyquist 附近供电扫描时，作者标注经 inner-stage gain calibration 后 ΔSNDR < 2 dB。DNL 为 +0.48/−0.47 LSB，INL 为 +0.88/−0.68 LSB。

Fig. 5 功耗饼图总值 4.14 mW；图示分项为 VDDD 32.9%、VTC 16.2%、Sub-ADC 12.3%、time comparator 11%、TDC 9.5%、clock generator 10.6%、bias 5.8%、S/H 1.6%（合计因四舍五入为 99.9%）。这些是论文图中标注的整机分项，不把片外校准计算算作芯片模块。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

Fig. 6 将分辨率列为 9.3 bit，并报告 9.6 fJ/conversion-step Walden FoM。表中性能比较来自作者列出的不同论文和不同条件，不能直接当作严格同条件排名。

正文另报告 post-layout 仿真：0.1 ps rms 采样时钟抖动对应 Nyquist 下 0.12 dB SNR degradation；此为仿真，和上述硅上曲线分开。

## 证据、推断与复现边界

- **原文明确陈述**：四路 5-bit 粗 SAR、共享 5-bit 时间域细级、0.7-bit 冗余；粗 SAR 的 offset/gain mismatch 求值在片外；VTC offset 做一次片上校准；Gm-switching 与流水读出的延迟收益来自仿真。
- **原图可观察**：共享 VTC/TDC 数据路径、四路时钟和时序安排、Fig. 3 的输入对选通/复位/电容银行、Fig. 4–6 的测量与性能表。
- **工程推断**：共享可减少每通道细级复制，但会将细级误差集中成多通道共同面对的全局误差；四路低速粗 SAR 的通道 mismatch 与共享细级全局误差需要分开建模。
- **论文未给足以复现的细节**：晶体管尺寸、C-bank 电容值、VTC 转换增益/线性范围、TDC 每级延迟、完整校准搜索步骤、版图寄生和测试 FFT 采集长度。缺失项保持待实现，不从相似论文补值。

## 复现建议

1. MATLAB 先建 4 路粗量化 + 单一共享细量化的行为模型，显式加入 0.7-bit 冗余、通道 offset/gain、共享 VTC offset、输入频率和采样时序误差。
2. 复现 Fig. 4 两个输入点、513×输出抽取以及 Fig. 5 的采样率/供电扫描；保持输入幅度、fs、fin、抽取率与论文条件一致，再比较 SNDR/SFDR、DNL/INL。
3. 电路级先单独验证 Gm-switching VTC：未选支路是否在源、漏节点隔离；reset、conversion、TDC capture 和 TM2B readout 的先后关系；再验证 readout 与下一通道转换是否重叠。
4. 把片外粗 SAR mismatch 求值、片上一次 VTC offset 校准、仿真延迟收益和硅上结果分别建账。论文没有的器件参数需由设计目标和工艺仿真确定，并标为复现选择。

关联 [[TI-SAR结构 020 2026 已核对核心图文]] · [[TI020 A-SSCC 2026 Hou 1.23GSps 4路 TI-SAR#TI020|总表 TI020]]。
