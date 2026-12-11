#!/usr/bin/env python3
"""L0 router shared by the CLI, HTTP API, MCP server and export (stdlib only)."""
from __future__ import annotations

from typing import Any

ROUTER: dict[str, Any] = {
    "kb": "TI-ADC 四层渐进式知识库（芯构工具箱 tiadc-kb）",
    "rule": "先读路由 -> 读 1 张 L1 综合卡 -> 用 compact 检索定位 1-3 张 L2 卡 -> 只有需要推导细节时才查 L3 全文。不要一上来连搜十几次。",
    "L1_synthesis_cards": {
        "TH01": "四大通道失配(Offset/Gain/Skew/BW)+Jitter 的时频域闭式公式、杂散落点、R_on*C_s 低频时偏等效与 SNDR 预算手算表",
        "TH02": "时偏检测与校准决策树：免时偏前端 / 相邻自相关 / 参考通道+导数 / 趋势与 V2T；模拟 VDL 与数字 FIR 的取舍",
        "TH03": "1->128 GS/s 四代交织采样前端（直接自举 / Master T&H / 层级交织 / 积分采样）演进与自举开关设计要点",
        "TH04": "TI-Pipeline-SAR 六类级间残差放大器（OTA / 动态积分器 / RingAmp / FIA / Gm-Ratio / 时间域 TA）横评",
        "TH05": "电压-时间混合与时间域交织 ADC 技术路线（含澳门大学团队 TDC-SAR -> V2T-IS -> 趋势时偏校准脉络）",
        "TH06": "TI-ADC 复现与 AI Checker 十条防坑护栏（循环样本过拟合、fs/4 相关盲区、互质轮转、功耗与通道口径）",
    },
    "L2_filters": {
        "venue": ["JSSC", "ISSCC", "A-SSCC", "CICC", "VLSI_ESSCIRC", "TCAS_TMTT_OJSSCS", "Other_Preprint"],
        "arch_family": ["ti_sar", "ti_pipeline_sar", "ti_pipeline", "time_domain_adc", "single_channel_building_block", "calibration_theory_review"],
        "signal_domain": ["voltage", "time", "voltage_time", "digital_or_theory"],
        "research_group": ["澳大", "张明磊", "孙楠", "清华", "朱樟明", "西电", "伯克利"],
        "card_ids": "论文卡用论文编号直读（TI001.. / S001..），结构卡 ST001..，博论与专著导读卡 TB01..TB16，综合卡 TH01..TH06",
        "performance": "整机性能表 127 条：按 architecture / signal_domain / min_sndr_db / process_nm / max_power_mw 过滤，结果附 channel_scope 与 power_scope 口径",
    },
    "L3_fulltext_tracks": {
        "ti_adc_core_and_calibration": "TI-ADC 整机、失配频谱理论与前后台校准",
        "time_domain_and_hybrid_zml": "时间域 VTC/TDC、电压-时间混合、SAR-TDC",
        "high_speed_sar_and_pipeline_blocks": "高速 SAR / Pipeline / Pipelined-SAR、RingAmp / FIA、参考缓冲",
        "gmid_analog_sizing_and_modeling": "gm/ID 查表设计、Verilog-A 建模、ADC 验证方法",
        "aic_ml_eda_automation": "模拟电路自动化与机器学习 sizing",
        "high_speed_wireline_optical_power": "高速有线/光互连与配套时钟、电源电路",
    },
    "L3_note": "L3 全文层默认不随公开版分发（版权原因）。用户按 docs/03 挂载自有 PDF 的 MinerU 转换结果后才可用；未挂载时只能列出目录。",
    "token_saving_workflow": [
        "1) router（本表）",
        "2) card TH0x：拿到公式、决策树或护栏",
        "3) search(query, compact) 或 perf(...)：定位 1-3 张卡",
        "4) card <ID>：只读需要的那一张",
        "5) 仍不够时才 search_fulltext_sections(track=...) -> read_paper_section",
    ],
    "boundary": "卡片是对公开论文的评述与事实摘录，引用时请保留卡内页码、图号、测试条件与功耗口径；卡内未写明的数值不要补猜。",
}


def router() -> dict[str, Any]:
    return ROUTER


def render_llms_txt(extra_cards: list[tuple[str, str]] | None = None) -> str:
    r = ROUTER
    lines = [
        f"# {r['kb']} — L0 路由",
        "",
        "> 把本文件放进本地大模型的系统提示或知识库首条，作为检索入口。",
        "",
        "## 检索纪律",
        r["rule"],
        "",
        *[f"- {s}" for s in r["token_saving_workflow"]],
        "",
        "## L1 综合卡（先读这一层）",
        *[f"- {k}: {v}" for k, v in r["L1_synthesis_cards"].items()],
        "",
        "## L2 过滤参数",
        *[f"- {k}: {', '.join(v) if isinstance(v, list) else v}" for k, v in r["L2_filters"].items()],
        "",
        "## L3 全文赛道（需本地挂载）",
        *[f"- {k}: {v}" for k, v in r["L3_fulltext_tracks"].items()],
        f"- 说明: {r['L3_note']}",
        "",
    ]
    if extra_cards:
        lines += ["## 常用卡片编号", *[f"- {cid}: {title}" for cid, title in extra_cards], ""]
    lines += ["## 证据边界", r["boundary"], ""]
    return "\n".join(lines)
