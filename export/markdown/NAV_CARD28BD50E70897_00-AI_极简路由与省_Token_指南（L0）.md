---
card_id: "CARD28BD50E70897"
layer: "NAV"
card_type: "navigation"
title: "00-AI 极简路由与省 Token 指南（L0）"
paper_id: ""
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# 00-AI 极简路由与省 Token 指南（L0）

← 返回总入口

> [!important] 给所有接入的 AI（尤其是内网部署的本地模型）
> 不要一上来连搜十几次。按 **L0 路由 → L1 综合卡 → L2 单张卡（compact 检索）→ L3 单节全文** 逐级下钻。多数问题读到 L1 + 1～3 张 L2 卡就能回答。

## 1. 先读哪张 L1 综合卡

| 问题类型 | 直接读 | 覆盖内容 |
|---|---|---|
| 失配公式 / 杂散频点 / SNDR 预算 / $R_{\text{on}}C_s$ 时偏等效 | `TH01` | 四类失配与 Jitter 的闭式时频域公式和手算表 |
| 时偏检测路线 / 自相关 vs 参考通道 / 延时线 vs 数字 FIR | `TH02` | 各检测路线的盲区对比与决策树 |
| 采样前端 / 自举开关 / Master T&H / 层级交织 | `TH03` | 四代采样前端演进与设计要点 |
| TI-Pipeline-SAR / 级间残差放大器 | `TH04` | 六类残差放大器横评 |
| 时间域 / 电压-时间混合（VTC、V2T、SAR-TDC） | `TH05` | 技术路线图 |
| 写 Testbench / AI Checker / 功耗与通道口径核查 | `TH06` | 十条防坑护栏 |

## 2. 按场景选工具

| 场景 | 命令行（离线） | MCP 工具 |
|---|---|---|
| 看路由 | `python app/tiadc.py router` | `get_kb_router` |
| 读综合卡或任意卡 | `python app/tiadc.py card TH01` | `read_knowledge_card` |
| 按关键词 + 分类找卡 | `python app/tiadc.py search "时偏 自相关" --arch ti_sar` | `search_research(compact=True)` |
| 查整机指标（保留功耗与通道口径） | `python app/tiadc.py perf --min-sndr 50 --process 28` | `query_performance` |
| 查引用关系 | `python app/tiadc.py related TI007` | `get_related_papers` |
| 博论与专著的必读章节 | `python app/tiadc.py card TB01` | `read_knowledge_card("TB01")` |
| 推导细节（需挂载全文） | — | `search_fulltext_sections(track=...)` → `read_paper_section` |

## 3. 回答规范

- 数值必须带出处卡号、测试条件（输入频率、采样率）与功耗口径（是否含输入缓冲、时钟、片外校准）。
- 卡内没写的数值不要补猜；会议版与期刊扩展版口径不同的，分开说明。
- 论文是设计证据，不等于已验证的设计方法；落到自己电路前先用 Testbench 复核（见 `TH06`）。
