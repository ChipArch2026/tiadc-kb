---
card_id: "ST181"
layer: "L2"
card_type: "structure_card"
title: "16-way hierarchical current-integrating sampler + VTC + 3-stage pipelined TDC with last 2-bit SAR"
paper_id: "TI081"
arch_family: "ti_pipeline_sar"
signal_domain: "time"
venue_group: "A-SSCC"
research_group: "伯克利_斯坦福_UCLA"
calib_mode: "background"
primary_category: "时间域VTC/TDC与时量化"
source: "tiadc-kb 0.9.0-preview.1"
---

# 16-way hierarchical current-integrating sampler + VTC + 3-stage pipelined TDC with last 2-bit SAR

> [!info] 来源：A-SSCC 2026，原PDF 398–399 (printed 371–372); Fig.1–6；对应 TI081 A-SSCC 2026 Kim 128GSps 6b 16路 TI-Pipeline-SAR。原始图结构已目视，电路/版图/后仿未复现。

## 核心原图

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 关键复用电路与结构分类

- **PDF p.398 / printed p.371，架构正文；p.399 / printed p.372，Fig.1。** 外部 RF 经过匹配+ESD/CTLE/ABUF，再到第一级 8 路 current-integrating (CI) T&H、每路二级×2 CI T&H，合计16路，每路8GS/s。前后采样为两个层级，不能把16个子ADC直接并挂 RF 输入。

- **Fig.2，PDF p.399。** 第一级 CI T&H 1 UI 积分/3 UI hold/4 UI reset；第二级扩大到4 UI积分/8 UI hold。积分产生 sinc 型幅频衰减，作者给 Nyquist 理论≈3.9dB 损失；Schmitt detector 缓解 VTC 近门限双交叉/丢沿问题。

- **Fig.3，PDF p.399。** TDC 是两级 2b flash 加最后一级 2b SAR 的 **3-stage pipelined time-to-digital converter**。称作 time-domain pipelined-SAR 有根据，但不是普通 voltage-domain SAR DAC 逐次逼近。

- **Fig.4，PDF p.399。** 级联 injection-locked ring oscillator 产生8相16GHz，再形成16 lane 采样时钟；DCDL 经启动时正弦校准，按 lane 间间隔建 sensitivity 矩阵后用 ridge-regularized LS 和短整数搜索修正时偏。48.04fs rms jitter 为作者报告积分时钟抖动（1kHz–100MHz），与每lane最终残余 skew 不是同一参数。

- **Fig.5，PDF p.399，实测。** 128GS/s，fin2GHz **SNDR26.4dB**；fin63GHz **SNDR25.9dB**；>60GHz 输入带宽。输出8192 samples 片上存储；DNL +0.75/−0.86LSB、INL +2.25/−1.11LSB。63GHz接近Nyquist 64GHz，不能拿频率端点的SNDR作2GHz测试。

## 适用边界

- **技术定位：** SAR TDC last stage; not conventional voltage-domain SAR。
- **性能及功耗：**1021mW whole ADC at128GS/s, 58% TDC+retimer, 25% clock; 350mW is counterfactual estimated optimization, NOT measured。
- **限制：** 新发现不在原80条。A-SSCC短文关键两页已查看，未重建VTC/TDC transistor sizes；Fig.7 die breakdown为正文描述，当前原图图版仅有Fig.1–6。
- 不在没有直接引用或一致电路图证据时写 `derived_from`；没有自动生成Virtuoso电路或仿真。

TI081 A-SSCC 2026 Kim 128GSps 6b 16路 TI-Pipeline-SAR · 原图来源索引
## 结构导航与原论文（自动索引）

- **原论文**：TI081 A-SSCC 2026 Kim 128GSps 6b 16路 TI-Pipeline-SAR；**总表**：TI081
- **功能分类**：时间域VTC/TDC与时量化、TI-ADC整机与交织组织、流水线、残差与噪声整形
- **同篇论文其他结构卡**：—
- **相似方案（技术对照，非引用/演化）**：TI-SAR结构 020 2026 已核对核心图文、TI-SAR结构 038 2023 已核对核心图文、两级线性化可配置 V2T 缓冲
- **全库入口**：按电路功能查原始论文 · 论文到电路结构反向索引
