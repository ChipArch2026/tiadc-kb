---
type: ic_structure
structure_id: "ST003"
category: "TI-ADC整机与交织组织"
year: 2025
updated: 2026-11-09
venue: "ISSCC"
process: "16 nm FinFET"
source_paper: "[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]]"
status: 已核对核心图文
contains: ["ST001", "ST002"]
compares_with: ["ST004", "ST005"]
derived_from: []
relation_status: 明确区分组成与对照
aliases: ["hierarchical interleaving", "分层采样", "层级交织", "72GS"]
tags: [电路结构, ti-adc]
module_types: ["采样与自举开关", "TI-ADC整机与交织组织"]
paper_id: TI007
arch_family: "ti_pipeline_sar"
signal_domain: "voltage"
calib_mode: "calibration_free_or_uncalibrated"
venue_group: "ISSCC"
research_group: "澳大_张明磊_陈知行_诸嫣_冼世荣"
mismatch_focus: ["timing_skew"]
topology_note: "层级采样"
---
# 72GSps 层级交织采样前端

> [!info] 定位
> **层级采样** · ISSCC 2025 · 工艺：16 nm FinFET  
> 来源：[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]]，Fig. 24.5.1；印刷 p. 436–437；原文 PDF 第 16 页。

两级层级采样：首级 16 路，每支驱动 4 路，共 64 路 1.125 GS/s 子 ADC。

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

## 工作原理

*（原文图未随公开版分发，请按图注中的图号查阅原论文）*

ISSCC Fig. 24.5.1（PDF p. 16，印刷 p. 437）和 JSSC Table II（印刷 p. 4518）共同给出 **M–N–K=2–8–4**：片上 T-coil 与 ESD/50 Ω 输入终端之后由 2 个输入缓冲器驱动；每个缓冲器带 8 个第一级 T/H/子缓冲支路，每个子缓冲再驱动 4 个 unit ADC，总计 64 路。即 $2\times8\times4=64$，每路 1.125 GS/s 汇成 72 GS/s。首级每支 track 时间约 27.78 ps，时钟组内非重叠以减小采样/子缓冲间 kickback 与串扰；测量数字流另做 2295× decimation。

JSSC Fig. 2–3 的参数化分析将输入缓冲数量、首级 track 窗口、子缓冲负载和带宽/功耗一起权衡。少数输入 buffer 可减轻总输入负载，却会缩短首级 track，M=1 的某些选项低于 15 ps；增加 M 会增加输入电容和带宽失配来源；K 增大又压缩子缓冲建立时间。Table II/Fig.3 的 bandwidth 是 settled sub-buffer 处的仿真，所计功耗只包括输入 buffers，不能把 2–8–4 当作任意工艺、负载下的普适最优。

## 指标及边界

20.4785 GHz 输入下整芯片测得 41.9 dB SNDR、55.3 dB SFDR；35.6704 GHz（接近 Nyquist）为 37.0/49.3 dB。393.6 mW 是 64 路整芯片功耗，不是分层前端单块功耗。架构、时钟与宽带缓冲/采样细节见 [[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]] 和 [[JSSC 2025 72GSps 论文扩展版与校准条件]]。

## 设计权衡

分层组织把 72-GS/s 输入拆成可建立的首级与 1.125-GS/s unit ADC，但引入输入 buffer、首级 sampler、子缓冲及布线共同决定的频率相关 mismatch。技术组成见 [[72GSps 双路径自举采样开关]]、[[72GSps 交叉耦合线性化输入缓冲]]；与 [[56GSps 参数增益采样保持前端]] 和 [[12GSps 层级共享欠采样前端]] 是架构/问题对照，不表示技术继承。

## 复现要点

在 MATLAB/行为模型中先按 2–8–4 生成采样时序和 2295×测量降采样，再分别扫描 M/N/K、首级 $T_{ON}$、子缓冲建立时间、输入 RC 和通道 mismatch。Virtuoso 中应分层验证首级 27.78-ps track 与子缓冲 settling，并独立测输入端负载、kickback 和频率响应；论文没有提供可直接复制的完整寄生网表或器件尺寸。

## 结构关系

芯片包含 [[72GSps 双路径自举采样开关]] 与 [[72GSps 交叉耦合线性化输入缓冲]]。与 [[56GSps 参数增益采样保持前端]]、[[12GSps 层级共享欠采样前端]] 可作方案对照，**未确认直接演化关系**。

## 复现状态

仅完成原文和已有笔记的核心图文核对；尚无可直接导入 Virtuoso 的验证网表、PDK 器件尺寸或仿真结果。后续若建立复现工程，记录 PDK、测试平台、版本、波形与参数，并与论文指标分开。
## 结构导航与原论文（自动索引）

- **原论文**：[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC]]；**总表**：[[ISSCC 2025 24.5 澳大组 72GSps TI-ADC#TI007|TI007]]
- **功能分类**：[[按电路功能查原始论文#采样与自举开关|采样与自举开关]]、[[按电路功能查原始论文#TI-ADC整机与交织组织|TI-ADC整机与交织组织]]
- **同篇论文其他结构卡**：[[72GSps 交叉耦合线性化输入缓冲]]、[[72GSps 双路径自举采样开关]]
- **相似方案（技术对照，非引用/演化）**：[[12GSps 层级共享欠采样前端]]、[[38GSps 低占空比加速自举采样开关]]、[[56GSps 参数增益采样保持前端]]
- **全库入口**：[[按电路功能查原始论文]] · [[论文到电路结构反向索引]]
