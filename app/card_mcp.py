#!/usr/bin/env python3
"""AI-facing progressive-disclosure access to TI-ADC knowledge pyramid, cards & chapter fulltexts."""
from __future__ import annotations

from contextlib import closing
from pathlib import Path
from typing import Annotated, Any
import unicodedata

from mcp.server.fastmcp import FastMCP, Image
from mcp.types import ToolAnnotations
from pydantic import Field

import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parent))
import card_store
import fulltext_store
import research_store


INSTRUCTIONS = """这是 TI-ADC 四层渐进式知识库（本地只读，不联网，不需要原 PDF）：
- L0：先调 get_kb_router()，确定该读哪张综合卡与可用过滤参数，不要盲目连搜。
- L1：read_knowledge_card("TH01".."TH06") 获取失配公式、时偏校准决策树、采样前端、残差放大器、时间域路线与 Testbench 护栏。
- L2：search_research(compact=True, venue/arch_family/research_group) 或 query_performance 定位论文卡（编号如 TI007、S042）、结构卡 ST001.. 与导读卡 TB01..TB16。
- L3：全文层需用户本地挂载；未挂载时 list_fulltext_corpus 只返回目录。
- 引用数值时保留卡内页码、图号、测试条件与功耗口径；卡内未写的不要补猜。"""

mcp = FastMCP("TI-ADC Knowledge Cards", instructions=INSTRUCTIONS, log_level="ERROR")
READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)
CardId = Annotated[str, Field(min_length=1, max_length=40, description="卡片编号，支持短编号 TH01..TH06、TB01..TB16、ST001..ST244、论文编号 TI001../S001.. 或 CARD 开头编号。")]


def snippet(text: str, query: str, length: int) -> str:
    folded = unicodedata.normalize("NFKC", text).casefold()
    groups = card_store.concept_groups(query)
    positions = [folded.find(term) for group in groups for term in group if folded.find(term) >= 0]
    starts = {0} | {max(0, position - 100) for position in positions}
    def score(start: int) -> tuple[int, int]:
        window = folded[start:start + length]
        return sum(any(term in window for term in group) for group in groups), -start
    start = max(starts, key=score)
    return text[start:start + length]


@mcp.tool(annotations=READ_ONLY)
def get_kb_router() -> dict[str, Any]:
    """L0 极简省 Token 路由入口：返回 TH01-TH06 顶层综合卡映射、TB01-TB16 博论专著赛道及 6 大全文赛道检索参数。"""
    import kb_router
    return kb_router.router()
    return {  # legacy (unused)
        "L1_synthesis_cards": {
            "TH01": "四大通道失配(Offset/Gain/Skew/BW)+Jitter闭式时频域公式、R_on*C_s低频时偏等效与SNDR良率手算表",
            "TH02": "Timing Skew检测五大流派(免时偏前端/相邻自相关/参考ADC+导数/趋势与V2T)盲区对比 + 模拟VDL vs 数字FIR决策树",
            "TH03": "1->128 GS/s四代交织采样前端(直接自举/Master T&H/层级HSI/电流积分V2T)演进树 + T28自举开关三铁律",
            "TH04": "TI-Pipeline-SAR六大级间残差放大器(OTA/动态积分器/RingAmp/FIA/Gm-Ratio/无源与时间域TA)横评",
            "TH05": "电压-时间混合与时间域交织ADC路线图(张明磊教授与澳大组S042->S030->TI019->S024->TI003脉络)",
            "TH06": "TI-ADC电路复现与AI Checker十大工程防坑护栏(SG01-SG10：防循环样本过拟合、fs/4盲区、互质轮转、功耗与通道口径)",
        },
        "L2_card_filters": {
            "venues": ["JSSC", "ISSCC", "A-SSCC", "CICC", "TCAS_TMTT_OJSSCS"],
            "arch_families": ["ti_sar", "ti_pipeline_sar", "ti_pipeline", "time_domain_adc", "single_channel_building_block", "calibration_theory_review"],
            "research_groups": ["张明磊", "澳大", "孙楠", "清华", "朱樟明", "西电", "伯克利"],
            "thesis_guides": "TB01..TB16（传 card_type='thesis_card' 或直接 read_knowledge_card('TB01') 查看每本博论/教材必读章）",
        },
        "L3_fulltext_tracks": {
            "ti_adc_core_and_calibration": "TI-ADC整机、失配频谱理论与前后台校准全文（含Stepanovic/Manar/Razavi/Gu综述）",
            "time_domain_and_hybrid_zml": "时间域VTC/TDC、电压-时间混合、SAR-TDC全文（张明磊组引文链核心）",
            "high_speed_sar_and_pipeline_blocks": "高速单通道SAR、Pipeline、Pipelined-SAR、RingAmp/FIA与参考缓冲全文",
            "gmid_analog_sizing_and_modeling": "Jespers & Murmann gm/ID专著、Stanford EE214B讲义、Verilog-A建模、ADE-MATLAB与ADC验证手册",
            "aic_ml_eda_automation": "AutoCkt、BagNet、BAG3、Zhaokai Liu数据转换器自动生成与PCAST学位论文",
            "high_speed_wireline_optical_power": "28-224Gb/s PAM4/VCSEL光互连、PLL/DTC及CICC配套电路全文",
        },
        "token_saving_workflow": "1) 先 read_knowledge_card('TH0x') 看全局框架与公式 -> 2) search_research(..., compact=True) 或 query_performance 筛代表卡 -> 3) 仅在抠具体推导步骤时 search_fulltext_sections(..., track=..., compact=True) + read_paper_section。",
    }


@mcp.tool(annotations=READ_ONLY)
def search_knowledge_cards(
    query: Annotated[str, Field(min_length=1, max_length=1000, description="中英文问题、论文作者、结构或方法关键词。")],
    limit: Annotated[int, Field(ge=1, le=10, description="最多返回的卡片数。")]=6,
    card_type: Annotated[str | None, Field(description="可选：paper_card、structure_card、thesis_card、topic 或 navigation。")]=None,
    excerpt_chars: Annotated[int, Field(ge=100, le=1800, description="每张卡片返回的最大字符数。")]=900,
) -> dict[str, Any]:
    """搜索已有论文卡、结构卡、博论导读卡和顶层专题卡：直接使用知识卡，不依赖 PDF。"""
    allowed = {"paper_card", "structure_card", "thesis_card", "topic", "navigation"}
    if card_type is not None and card_type not in allowed:
        raise ValueError(f"card_type 必须是 {sorted(allowed)} 之一。")
    rows = card_store.search(query, limit, card_type)
    results = []
    with closing(card_store.connect()) as con:
        for row in rows:
            figures = card_store.figure_info(con, row["id"])
            results.append({
                "card_id": row["id"], "type": row["kind"], "title": row["title"], "card_relpath": row["vault_relpath"],
                "paper_id": row["paper_id"] or None, "paper_link_basis": row["paper_link_basis"], "bibliography": card_store.paper_info(con, row["paper_id"]),
                "status": row["status"], "matched_concepts": f"{row['matched_concepts']}/{row['query_concepts']}",
                "figures": figures, "excerpt": snippet(row["body"], query, excerpt_chars),
            })
    return {"query": query, "count": len(results), "cards": results, "pdf_required": False}


@mcp.tool(annotations=READ_ONLY)
def read_knowledge_card(
    card_id: CardId,
    offset: Annotated[int, Field(ge=0, description="卡片文本的字符偏移。")]=0,
    max_chars: Annotated[int, Field(ge=100, le=12000, description="最多返回多少字符。")]=6000,
) -> dict[str, Any]:
    """按编号（支持 TH01..TH06、TB01..TB16、ST001..ST244、TI001../S001.. 或 CARD...）读取知识卡正文、文献题录与图示清单。"""
    card = card_store.get_card(card_id)
    body = card.pop("body")
    if offset > len(body):
        raise ValueError("文本偏移超出知识卡长度。")
    end = min(len(body), offset + max_chars)
    card.update({"text": body[offset:end], "offset": offset, "next_offset": end if end < len(body) else None, "pdf_required": False,
                 "caution": "引用原论文时请沿用卡内记录的页码、图号与测试条件；未标明的内容不得补猜。"})
    return card


@mcp.tool(annotations=READ_ONLY)
def read_knowledge_figure(
    card_id: CardId,
    image_name: Annotated[str, Field(min_length=1, max_length=255, description="read_knowledge_card 返回的 figures 清单中的图片文件名。")],
) -> Image:
    """查看某张知识卡已登记的本地原图（架构框图、关键电路或实测频谱），无需原 PDF。"""
    image = card_store.figure_path(card_id, image_name)
    fmt = "jpeg" if image.suffix.casefold() in {".jpg", ".jpeg"} else image.suffix[1:].casefold()
    return Image(path=image, format=fmt)


@mcp.tool(annotations=READ_ONLY)
def knowledge_card_status() -> dict[str, Any]:
    """查看知识金字塔各层卡片、核验附图、整机性能表及 6 大赛道分章全文库的完整统计。"""
    result = card_store.status()
    result["fulltext_layer"] = fulltext_store.status()
    result["mode"] = "四层渐进式本地只读 SQLite FTS5 知识库（L0路由 + L1综合护栏卡TH01-TH06 + L2多维硬标签论文/结构/博论卡 + L3六大赛道分章全文）"
    return result


@mcp.tool(annotations=READ_ONLY)
def get_paper_bibliography(paper_id: Annotated[str, Field(min_length=1, max_length=20, description="论文编号，如 TI016 或 S042。")]) -> dict[str, Any]:
    """按论文编号查题名、作者、发表年份、DOI 和题录核验状态。"""
    with closing(card_store.connect()) as con:
        result = card_store.paper_info(con, paper_id.upper())
    if not result:
        raise ValueError("没有该论文编号的题录。")
    return {"paper_id": paper_id.upper(), "bibliography": result, "pdf_required": False}


@mcp.tool(annotations=READ_ONLY)
def get_domain_index(
    domain_id: Annotated[str | None, Field(max_length=80, description="可选领域编号；不填返回 15 大领域受控标签计数与多维分类总览。")]=None,
) -> dict[str, Any]:
    """获取研究问题、电路模块、会议分布与课题组的多标签分类总入口。"""
    return research_store.get_domain_index(domain_id)


@mcp.tool(annotations=READ_ONLY)
def search_research(
    query: Annotated[str, Field(max_length=500, description="检索问题，可留空并配合 domain_id / venue / arch_family / research_group 浏览分类。") ]="",
    domain_id: Annotated[str | None, Field(max_length=80, description="可选 15 大领域编号，如 timing_skew、ti_pipeline_sar、residue_amplifier。")]=None,
    limit: Annotated[int, Field(ge=1, le=10)]=5,
    offset: Annotated[int, Field(ge=0, le=100)]=0,
    max_chars: Annotated[int, Field(ge=400, le=15000)]=3500,
    compact: Annotated[bool, Field(description="弱模型极简模式：只返回卡号、分类、标题与80字片段，大幅节省上下文。")]=False,
    venue: Annotated[str | None, Field(max_length=40, description="可选按会议/期刊硬过滤，如 'A-SSCC'、'CICC'、'ISSCC'、'JSSC'。")]=None,
    arch_family: Annotated[str | None, Field(max_length=50, description="可选按架构硬过滤：ti_sar、ti_pipeline_sar、ti_pipeline、time_domain_adc、single_channel_building_block、calibration_theory_review。")]=None,
    research_group: Annotated[str | None, Field(max_length=50, description="可选按课题组子串过滤，如 '张明磊'、'澳大'、'孙楠'、'朱樟明'、'伯克利'。")]=None,
    strict_domain: Annotated[bool, Field(description="设为 True 时仅返回受控分类表硬标为该 domain_id 的卡片。")]=False,
) -> dict[str, Any]:
    """支持多维受控硬标签（领域/会议/架构/课题组）与关键词联合检索知识卡。"""
    return research_store.search_research(query, domain_id, limit, offset, max_chars, compact, venue, arch_family, research_group, strict_domain)


@mcp.tool(annotations=READ_ONLY)
def query_performance(
    architecture: Annotated[str | None, Field(description="pipeline、pipeline_sar、pipeline_sar_hybrid、sar、sar_tdc 或 other_adc。")]=None,
    signal_domain: Annotated[str | None, Field(description="voltage、time 或 voltage_time；不填则不限制。")]=None,
    evidence_kind: Annotated[str, Field(description="measured、simulation_only、unconfirmed 或 all。") ]="measured",
    min_nominal_bits: Annotated[int | None, Field(ge=1, le=32)]=None,
    metric: Annotated[str, Field(description="per_channel_gsps 或 total_gsps。") ]="per_channel_gsps",
    include_partial: Annotated[bool, Field(description="是否在单通道结果中纳入内部部分交织或共享的逻辑支路。")]=False,
    limit: Annotated[int, Field(ge=1, le=20)]=5,
    min_sndr_db: Annotated[float | None, Field(description="可选最低整机 SNDR (dB) 过滤。")]=None,
    max_power_mw: Annotated[float | None, Field(gt=0, description="可选最高整机功耗 (mW) 过滤。")]=None,
    process_nm: Annotated[int | None, Field(ge=1, le=500, description="可选工艺节点 (nm) 整数过滤，如 28、65。")]=None,
) -> dict[str, Any]:
    """查询经知识卡机器核对的结构化整机性能记录，严格保留通道范围与功耗边界。"""
    return research_store.query_performance(architecture, signal_domain, evidence_kind, min_nominal_bits, metric, include_partial, limit, min_sndr_db, max_power_mw, process_nm)


@mcp.tool(annotations=READ_ONLY)
def read_performance_record(
    record_id: Annotated[str, Field(min_length=1, max_length=30, description="性能结果中的稳定记录编号，如 TI019-main 或 S024-main。")],
) -> dict[str, Any]:
    """读取性能记录的完整口径、来源卡、证据与题录。"""
    return research_store.read_performance_record(record_id.upper().replace("-MAIN", "-main"))


@mcp.tool(annotations=READ_ONLY)
def get_related_papers(
    paper_id: Annotated[str, Field(min_length=1, max_length=20, description="TI 或 S 论文编号。")],
    direction: Annotated[str, Field(description="outgoing：该论文引用；incoming：引用该论文。") ]="outgoing",
    limit: Annotated[int, Field(ge=1, le=20)]=8,
    offset: Annotated[int, Field(ge=0, le=200)]=0,
) -> dict[str, Any]:
    """读取既有引用索引中的一跳关系。"""
    return research_store.get_related(paper_id.upper(), direction, limit, offset)


@mcp.tool(annotations=READ_ONLY)
def list_theses_and_books(
    doc_id: Annotated[str | None, Field(max_length=120, description="可选博士论文或教材 doc_id；不填返回全部 16 部博士论文与专著目录。")]=None,
) -> dict[str, Any]:
    """浏览底层博士论文与经典教材库（L0）：不传参数看书单与赛道，传入 doc_id 查看该书按章切分的目录与节号。"""
    return fulltext_store.list_theses_and_books(doc_id)


@mcp.tool(annotations=READ_ONLY)
def list_fulltext_corpus(
    track: Annotated[str | None, Field(description="可选 6 大受控赛道之一：ti_adc_core_and_calibration、time_domain_and_hybrid_zml、high_speed_sar_and_pipeline_blocks、gmid_analog_sizing_and_modeling、aic_ml_eda_automation、high_speed_wireline_optical_power。")]=None,
    limit: Annotated[int, Field(ge=1, le=60)]=30,
    offset: Annotated[int, Field(ge=0, le=300)]=0,
) -> dict[str, Any]:
    """按 6 大受控赛道浏览全文目录（未挂载时只返回目录）与一句话摘要，彻底隔离跨赛道噪声。"""
    return fulltext_store.list_corpus(track, limit, offset)


@mcp.tool(annotations=READ_ONLY)
def search_fulltext_sections(
    query: Annotated[str, Field(min_length=1, max_length=500, description="中英文公式推导、电路模块、误差机理或作者检索词。")],
    doc_tier: Annotated[str, Field(description="all（全库）、phd_thesis_or_textbook（仅博论与专著）、paper_fulltext（仅单篇全文）。")]="all",
    doc_id: Annotated[str | None, Field(max_length=120, description="可选限定某一本博士论文/专著或某篇论文的 doc_id。")]=None,
    venue_hint: Annotated[str | None, Field(max_length=40, description="可选按来源过滤：A-SSCC、CICC、ISSCC、JSSC、UCB_PhD_Thesis、Thesis_or_Textbook。")]=None,
    track: Annotated[str | None, Field(max_length=60, description="强烈建议传入 6 大赛道之一（如 ti_adc_core_and_calibration、time_domain_and_hybrid_zml、gmid_analog_sizing_and_modeling）实现零跨界噪声检索。")]=None,
    include_references: Annotated[bool, Field(description="默认跳过参考文献与致谢章以节省 Token；做引文追踪时可设为 True。")]=False,
    limit: Annotated[int, Field(ge=1, le=12)]=6,
    excerpt_chars: Annotated[int, Field(ge=120, le=2000)]=700,
    compact: Annotated[bool, Field(description="弱模型极简模式：只返回 doc_id、赛道、节号、标题与120字摘要。")]=False,
) -> dict[str, Any]:
    """在已挂载的博士论文、专著与论文全文中按赛道与章节精准检索。"""
    return fulltext_store.search_sections(query, doc_tier, doc_id, venue_hint, track, include_references, limit, excerpt_chars, compact)


@mcp.tool(annotations=READ_ONLY)
def read_paper_section(
    doc_id: Annotated[str, Field(min_length=2, max_length=120, description="文档 doc_id，来自 list_theses_and_books、list_fulltext_corpus 或 search_fulltext_sections。")],
    section_ord: Annotated[int, Field(ge=1, le=5000, description="章节/小节序号 section_ord。")],
    offset: Annotated[int, Field(ge=0, description="字符偏移量。")]=0,
    max_chars: Annotated[int, Field(ge=200, le=15000, description="单次返回的最大字符数。")]=7000,
) -> dict[str, Any]:
    """按节读取博士论文、教材或论文全文的完整公式推导、电路描述与关联附图清单。"""
    return fulltext_store.read_section(doc_id, section_ord, offset, max_chars)


@mcp.resource("tiadc-cards://guide")
def card_guide() -> str:
    return INSTRUCTIONS


if __name__ == "__main__":
    mcp.run(transport="stdio")
