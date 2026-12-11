---
type: navigation
status: 已核验
created: 2026-12-10
updated: 2026-12-11
tags: [navigation, time-domain, voltage-time-hybrid]
---
# 11 — 时间域、电压-时间混合架构与模式提取校准专集（`S034–S046`）

[[00-从这里开始|← 返回总入口]] · [[TH05-电压时间混合与时间域交织ADC技术路线图|TH05 时间域路线图]] · [[模拟IC论文管理.base|论文看板（时间域与混合域视图）]]

> [!tip] 专集说明
> 13 篇按全文核对后建卡的论文，覆盖澳门大学团队的 TDC 辅助 SAR 与 RingAmp / FIA 流水线、西电团队的高速电压-时间混合 ADC，以及 Sub-radix SAR 的 Pattern-Extraction 后台校准。

## 一、澳门大学团队（可与库内 `TI011` / `TI056` / `S024` / `S025` 联读）

1. `S042` [[JSSC 2019 张明磊 0点6V 13b 20MSps PVT跟踪两步TDC辅助SAR基石论文]] — 0.6 V 两步 TDC 辅助 SAR，VTC 充放电比值抵消 PVT
2. `S037` [[JSSC 2024 Hao 张明磊与朱樟明组 2点6GSps 10b 双路径时间辅助残差放大动态流水线ADC]] — 双路径时间辅助动态残差放大
3. `S038` [[JSSC 2024 Cao 张明磊 2GSps 12b 强健RingAmp抗PVT单通道流水线ADC]] — 抗 PVT 的 RingAmp 单通道流水线（与 [[TH04-TI-Pipeline-SAR与级间残差放大器谱系横评]] 联读）
4. `S039` [[JSSC 2026 Chen 澳大冼世荣组 1GSps 12b 开环FIA与残差相关积分时间补偿流水线ADC]] — 开环 FIA 与残差相关积分时间补偿

## 二、高速时间域与电压-时间混合

5. `S034` [[ISSCC 2024 Zhao 朱樟明组 2GSps 13b 乒乓分裂CDAC与自跟踪TA时间域流水线ADC]]
6. `S035` [[JSSC 2022 Liu 10GSps 8b 延迟跟踪流水线SAR-TDC两步时间域ADC]] — 可与 ISSCC 2025 24.7（10 GS/s 8b 电压域）对照
7. `S041` [[TCASI 2024 Liang 朱樟明组 5GSps 8b 四分之一波长传输线时间量化混合ADC]]
8. `S036` [[AICSP 2025 Chang 2GSps 10b One-Hot后台校准电压时间混合流水线ADC]]
9. `S040` [[TCASI 2024 Zhou 1GSps 62点2dB-SNDR 并行转换电压时间混合流水线ADC]]
10. `S043` [[TCASI 2022 Zhao 400MSps 12b 乒乓SAR-TDC速度增强电压时间混合ADC]]
11. `S044` [[JSSC 2025 Lim 150MSps 12b 参考嵌入时间域残差放大电压时间混合流水线ADC]]

## 三、综述与 SAR 模式提取后台校准

12. `S046` [[TCASII 2022 Zhang 朱樟明 电压-时间混合域ADC架构演进与前沿综述]]
13. `S045` [[TCASII 2021 Ding 基于Pattern-Extraction模式提取的14b SAR后台数字校准]] — 14 bit、radix 1.86 的 Sub-radix SAR 模式提取后台校准
