---
type: paper
paper_id: "TI081"
status: 核心图文已读
review_stage: selected_original_PDF_pages_visually_checked_not_transistor_reproduced
venue: "A-SSCC 2026"
year: 2026
author: "Kunmo Kim; Sunjin Choi; Yi-Hsuan Shih; Wahid Rahman; Paul Kwon; Elad Alon; Ali M. Niknejad"

pdf_page: "398–399 (printed 371–372); Fig.1–6"
architecture: "16-way hierarchical current-integrating sampler + VTC + 3-stage pipelined TDC with last 2-bit SAR"
channels: 16
fs_gss: 128
resolution_bits: 6
process: "16 nm FinFET"
sndr_db: 25.9
power_mw: 1021
power_scope: "1021mW whole ADC at128GS/s, 58% TDC+retimer, 25% clock; 350mW is counterfactual estimated optimization, NOT measured"
tags: [paper, ti-adc, ti-sar, core-reviewed]
venue_group: "A-SSCC"
arch_family: "ti_pipeline_sar"
signal_domain: "voltage_time"
primary_category: "时间域VTC/TDC与时量化"
calib_mode: "background"
research_group: "伯克利_斯坦福_UCLA"
circuit_modules: ["时间域VTC/TDC与时量化"]
mismatch_focus: ["timing_skew"]
---
# An area-efficient 16×-interleaved 128-GS/s time-domain pipelined-SAR ADC with >60-GHz input bandwidth in 16-nm FinFET

> [!info] 2026-11-04 本地PDF独立核验
> **TI081** 是全库漏检补录候选 CAND-001 经原始PDF页面视觉与正文交叉检查后确认的正式论文卡。核验范围：398–399 (printed 371–372); Fig.1–6。仅关键架构/时序/测量图已读，不等于全篇每只晶体管级精读，更不等于Cadence实现。

## 原始图版

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 架构、关键电路与测量条件

- **PDF p.398 / printed p.371，架构正文；p.399 / printed p.372，Fig.1。** 外部 RF 经过匹配+ESD/CTLE/ABUF，再到第一级 8 路 current-integrating (CI) T&H、每路二级×2 CI T&H，合计16路，每路8GS/s。前后采样为两个层级，不能把16个子ADC直接并挂 RF 输入。

- **Fig.2，PDF p.399。** 第一级 CI T&H 1 UI 积分/3 UI hold/4 UI reset；第二级扩大到4 UI积分/8 UI hold。积分产生 sinc 型幅频衰减，作者给 Nyquist 理论≈3.9dB 损失；Schmitt detector 缓解 VTC 近门限双交叉/丢沿问题。

- **Fig.3，PDF p.399。** TDC 是两级 2b flash 加最后一级 2b SAR 的 **3-stage pipelined time-to-digital converter**。称作 time-domain pipelined-SAR 有根据，但不是普通 voltage-domain SAR DAC 逐次逼近。

- **Fig.4，PDF p.399。** 级联 injection-locked ring oscillator 产生8相16GHz，再形成16 lane 采样时钟；DCDL 经启动时正弦校准，按 lane 间间隔建 sensitivity 矩阵后用 ridge-regularized LS 和短整数搜索修正时偏。48.04fs rms jitter 为作者报告积分时钟抖动（1kHz–100MHz），与每lane最终残余 skew 不是同一参数。

- **Fig.5，PDF p.399，实测。** 128GS/s，fin2GHz **SNDR26.4dB**；fin63GHz **SNDR25.9dB**；>60GHz 输入带宽。输出8192 samples 片上存储；DNL +0.75/−0.86LSB、INL +2.25/−1.11LSB。63GHz接近Nyquist 64GHz，不能拿频率端点的SNDR作2GHz测试。

- **Fig.6，PDF p.399。** 本工作 16nm、16子ADC、6bit、0.14mm²、1021mW；0.14mm²含0.071mm²活动逻辑/时钟区域及0.069mm²被动匹配区；TDC及retimer耗58%，时钟25%。作者假设改善backend可降至≈350mW，**后者不是已制造芯片的测量值**。

## 证据类型/限制

- **分类：**SAR TDC last stage; not conventional voltage-domain SAR。
- **功耗口径：**1021mW whole ADC at128GS/s, 58% TDC+retimer, 25% clock; 350mW is counterfactual estimated optimization, NOT measured。
- **仍待验证：**新发现不在原80条。A-SSCC短文关键两页已查看，未重建VTC/TDC transistor sizes；Fig.7 die breakdown为正文描述，当前原图图版仅有Fig.1–6。
- 未修改；新补录的正式论文编号 **TI081**，临时排查编号 CAND-001 仅保留作追溯。

[[TI-SAR结构 081 2026 已核对核心图文]] · [[TI081 A-SSCC 2026 Kim 128GSps 6b 16路 TI-Pipeline-SAR#TI081|TI081]] · TI-ADC 全库漏检候选与补录计划
