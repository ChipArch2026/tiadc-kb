---
card_id: "ST143"
layer: "L2"
card_type: "structure_card"
title: "Kull 2018：16 路 direct sampling → 64 路 8-bit SAR"
paper_id: "TI043"
arch_family: "ti_sar"
signal_domain: "voltage"
venue_group: "JSSC"
research_group: "其他高校与工业界"
calib_mode: "foreground"
primary_category: "TI-ADC整机与交织组织"
source: "tiadc-kb 0.9.0-preview.1"
---

# Kull 2018：16 路 direct sampling → 64 路 8-bit SAR

> [!info] 视觉证据
> 来源 TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR。实际查看 JSSC 原 PDF p.2–7（印刷3509–3514），Fig.1/2/6/7/9/13/15、Table I；**核心图文已核对，不是完整 transistor netlist**。

## 架构图（Fig.1, PDF p.2）
*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

- 差分输入经过 16 个独立 NMOS 采样前端，各由 4 个异步 8b SAR 后级量化，即16×4=64；64×8=512-bit 结果输入采集存储；shift-register memory 可存 16384 samples。不是 16384 路通道。
- Fig.2 两层采样时钟 ck16 / ck64；interleaver source follower 直接驱动四路二级 SAR CDAC 采样。

## 子结构和关键信号

- **TI043 16路直接采样与feedthrough补偿**（ST243）：Fig.6，PDF p.3；输入采样 M1/M2、M3/M4 补偿与 M6–M9 source followers；与 sub-ADC CDAC 的二次 bootstrapped sampling 区分。
- **TI043 5bit电容式时偏微调**（ST244）：Fig.7，PDF p.4，passgate 选择 1/8 duty pulse，5-bit 1/2/4/8/16× clock-node 电容，作者给 10–20 fs 调整步进；校准参数求解在片外。
- Fig.9，PDF p.4：8 个 comparator 分担不同 decision、异步串行接力并触发尾部 offset calibrator。与单 comparator 多次复位的 SAR 相比以空间换速度，不能忽略多个比较器在 CDAC 上的寄生负载。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 性能和证据边界

- Table I（PDF p.7）：48 GS/s、VIN diff≈0.5V、VDDI/VDDA=0.75/0.65V、功耗97mW、高频 SNDR34.4dB@24.1GHz；72 GS/s、VIN diff≈0.65V、0.9/0.8V、功耗235mW、高频SNDR30.4dB@36.1GHz。
- Fig.15（PDF p.7）72GS/s 实测：低频 SNDR39.30/SFDR46.67dB，近Nyquist SNDR30.51/SFDR44.12dB。Fig.13 扫频注释的输入幅度 0.6V 与 Table I 的 0.65V 保留原文位置。
- 72GS/s 235mW=interleaver77mW+SAR array158mW；Table I 3-dB BW≈21GHz，而 p.6 正文的 9-dB BW≈36GHz，不能当同一带宽。
- Fig.4–5 采样配置权衡为模型分析；Fig.13–16为测量。没有跑独立布局后仿、器件尺寸或时钟 jitter RMS 实测。

## 技术对照

- ST147：ST143 16×4 + 每 SAR 八 comparator；ST147 4×8 + 每 SAR 单 comparator，主要对照架构，不声明先后沿袭。
- 原图来源索引 · TI-ADC 结构关系图.canvas
## 结构导航与原论文（自动索引）

- **原论文**：TI043 JSSC 2018 Kull 72GSps 8b 64路 TI-SAR；**总表**：TI043
- **功能分类**：比较器与异步SAR、TI-ADC整机与交织组织、采样与自举开关
- **同篇论文其他结构卡**：TI043 16路直接采样与feedthrough补偿、TI043 5bit电容式时偏微调
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 037 2020 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、TI-SAR结构 042 2018 已核对核心图文
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
