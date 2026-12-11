#!/usr/bin/env python3
"""Compact, PDF-free research navigation over the existing knowledge cards.

Curated examples are a partial, version-bound view, not a comprehensive survey.
The original cards and figures remain the evidence source.
"""
from __future__ import annotations

import argparse
from collections import Counter
from contextlib import closing
import hashlib
import json
from pathlib import Path
import re
from typing import Any
import unicodedata

import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parent))
import card_store

HERE = Path(__file__).resolve().parent
DOMAINS = HERE / "curation" / "domains.json"
TAXONOMY = HERE / "curation" / "card_taxonomy.json"
ARCHITECTURES = {"pipeline", "pipeline_sar", "pipeline_sar_hybrid", "sar", "sar_tdc", "other_adc"}
DOMAINS_ALLOWED = {"voltage", "time", "voltage_time"}
EVIDENCE = {"measured", "simulation_only", "unconfirmed", "all"}
SCOPES = {"complete_lanes", "partial_backend", "shared_stages", "unknown"}


def _load_domains() -> dict[str, Any]:
    data = json.loads(DOMAINS.read_text(encoding="utf-8"))
    if data.get("schema") != 1 or not isinstance(data.get("domains"), list):
        raise ValueError("Invalid domain index.")
    return data


def _load_taxonomy() -> dict[str, dict[str, Any]]:
    if not TAXONOMY.is_file():
        return {}
    data = json.loads(TAXONOMY.read_text(encoding="utf-8"))
    return data.get("cards", {}) if isinstance(data, dict) else {}


def _normalize_venue_query(v: str) -> str:
    s = v.strip().upper().replace("_", "-")
    if s in {"ASSCC", "A-SSCC", "IEEE A-SSCC"}:
        return "A-SSCC"
    return s


def get_domain_index(domain_id: str | None = None) -> dict[str, Any]:
    data = _load_domains()
    tax = _load_taxonomy()
    dom_counts: Counter[str] = Counter()
    for meta in tax.values():
        for d in meta.get("domain_ids", []):
            dom_counts[d] += 1

    rows = []
    for row in data["domains"]:
        r = dict(row)
        r["hard_tagged_cards"] = dom_counts.get(r["id"], 0)
        rows.append(r)

    if domain_id:
        rows = [row for row in rows if row["id"] == domain_id]
        if not rows:
            raise ValueError("Unknown domain ID; request the domain list first.")

    resp: dict[str, Any] = {
        "domains": rows,
        "count": len(rows),
        "source_navigation": data["source_navigation"],
        "scope": data["description"],
        "hard_taxonomy_enabled": bool(tax),
        "pdf_required": False,
    }
    if not domain_id and tax:
        resp["taxonomy_summary"] = {
            "classified_cards": len(tax),
            "arch_family": dict(Counter(m.get("arch_family", "") for m in tax.values()).most_common()),
            "primary_category": dict(Counter(m.get("primary_category", "") for m in tax.values()).most_common()),
            "venue_group": dict(Counter(m.get("venue_group", "") for m in tax.values()).most_common()),
            "research_group": dict(Counter(m.get("research_group", "") for m in tax.values()).most_common()),
        }
    return resp


def _excerpt(text: str, query: str, length: int = 200) -> str:
    if not query.strip():
        return text[:length]
    folded = unicodedata.normalize("NFKC", text).casefold()
    groups = card_store.concept_groups(query)
    positions = [folded.find(term) for group in groups for term in group if folded.find(term) >= 0]
    starts = {0} | {max(0, position - 70) for position in positions}
    def score(start: int) -> tuple[int, int]:
        window = folded[start:start + length]
        return sum(any(term in window for term in group) for group in groups), -start
    start = max(starts, key=score)
    return text[start:start + length]


def _matches_hard_filters(
    cid: str,
    tax: dict[str, dict[str, Any]],
    domain_id: str | None,
    strict_domain: bool,
    venue: str | None,
    arch_family: str | None,
    research_group: str | None,
) -> bool:
    meta = tax.get(cid, {})
    if strict_domain and domain_id:
        if domain_id not in meta.get("domain_ids", []):
            return False
    if venue:
        vq = _normalize_venue_query(venue)
        vg = (meta.get("venue_group") or "").upper()
        vraw = (meta.get("venue") or "").upper().replace("ASSCC", "A-SSCC").replace("A-A-SSCC", "A-SSCC")
        if vq != vg and vq not in vraw:
            return False
    if arch_family:
        if (meta.get("arch_family") or "").lower() != arch_family.strip().lower():
            return False
    if research_group:
        rg = research_group.strip().lower()
        if rg not in (meta.get("research_group") or "").lower():
            return False
    return True


def search_research(
    query: str = "",
    domain_id: str | None = None,
    limit: int = 5,
    offset: int = 0,
    max_chars: int = 3500,
    compact: bool = False,
    venue: str | None = None,
    arch_family: str | None = None,
    research_group: str | None = None,
    strict_domain: bool = False,
) -> dict[str, Any]:
    if len(query) > 500 or not 1 <= limit <= 10 or not 0 <= offset <= 100 or not 400 <= max_chars <= 15000:
        raise ValueError("Invalid query length, limit, offset or response budget.")
    domain = get_domain_index(domain_id)["domains"][0] if domain_id else None
    if not query.strip() and domain is None and not any((venue, arch_family, research_group)):
        raise ValueError("Provide a query, domain ID, or classification filter (venue/arch_family/research_group).")

    tax = _load_taxonomy()
    search_query = " ".join(x for x in (query.strip(), domain["search_terms"] if (domain and not strict_domain) else "") if x)

    if search_query:
        rows = card_store.search(search_query, limit=300)
    else:
        with closing(card_store.connect()) as con:
            rows = [dict(r) for r in con.execute("SELECT id,kind,title,vault_relpath,paper_id,paper_link_basis,status,body FROM cards ORDER BY paper_id DESC, id")]

    # Apply hard classification filters & domain hard-tag boost
    filtered = []
    for idx_ord, row in enumerate(rows):
        cid = row["id"]
        if tax and not _matches_hard_filters(cid, tax, domain_id, strict_domain, venue, arch_family, research_group):
            continue
        meta = tax.get(cid, {})
        dom_hit = 1 if (domain_id and domain_id in meta.get("domain_ids", [])) else 0
        filtered.append((dom_hit, idx_ord, row))

    # If domain_id is set and search_query was used, also pull in any hard-tagged cards missed by keyword FTS
    if tax and domain_id and search_query:
        seen_ids = {r["id"] for _, _, r in filtered}
        with closing(card_store.connect()) as con:
            for cid, meta in tax.items():
                if cid not in seen_ids and domain_id in meta.get("domain_ids", []):
                    if _matches_hard_filters(cid, tax, domain_id, strict_domain, venue, arch_family, research_group):
                        r = con.execute("SELECT id,kind,title,vault_relpath,paper_id,paper_link_basis,status,body FROM cards WHERE id=?", (cid,)).fetchone()
                        if r:
                            filtered.append((1, 9999, dict(r)))

    if domain_id and not query.strip():
        filtered.sort(key=lambda x: (-x[0], x[1]))
    elif domain_id and query.strip():
        # Keep top concept match rank primary, break ties / boost with hard domain tag
        filtered.sort(key=lambda x: (x[1] - (2 if x[0] else 0)))

    ordered_rows = [r for _, _, r in filtered]

    # Group duplicate cards for the same catalog ID, retaining alternate card IDs
    groups, by_key = [], {}
    for row in ordered_rows:
        key = ("paper", row["paper_id"]) if row["paper_id"] else ("card", row["id"])
        if key in by_key:
            group = by_key[key]
            if len(group["alternates"]) < 3:
                group["alternates"].append(row["id"])
        else:
            group = {"row": row, "alternates": []}
            by_key[key] = group
            groups.append(group)

    candidates = groups[offset:offset + limit]
    results = []
    with closing(card_store.connect()) as con:
        for group in candidates:
            row = group["row"]
            meta = tax.get(row["id"], {})
            if compact:
                results.append({
                    "card_id": row["id"],
                    "paper_id": row["paper_id"] or None,
                    "type": row["kind"],
                    "venue_group": meta.get("venue_group") or None,
                    "arch_family": meta.get("arch_family") or None,
                    "title": row["title"],
                    "snippet": _excerpt(row["body"], search_query or query, 80),
                })
            else:
                figure = con.execute("SELECT 1 FROM figures WHERE card_id=? AND vault_relpath IS NOT NULL LIMIT 1", (row["id"],)).fetchone()
                entry = {
                    "card_id": row["id"],
                    "paper_id": row["paper_id"] or None,
                    "paper_link_basis": row["paper_link_basis"],
                    "type": row["kind"],
                    "title": row["title"],
                    "status": row["status"],
                    "alternate_card_ids": group["alternates"],
                    "excerpt": _excerpt(row["body"], search_query or query),
                    "has_figure": bool(figure),
                }
                if meta:
                    entry["taxonomy"] = {
                        "arch_family": meta.get("arch_family"),
                        "primary_category": meta.get("primary_category"),
                        "venue_group": meta.get("venue_group"),
                        "calib_mode": meta.get("calib_mode"),
                        "research_group": meta.get("research_group"),
                    }
                results.append(entry)

    response = {
        "query": query,
        "domain_id": domain_id,
        "filters": {k: v for k, v in (("venue", venue), ("arch_family", arch_family), ("research_group", research_group), ("strict_domain", strict_domain)) if v},
        "total_groups": len(groups),
        "results": results,
        "next_offset": (offset + len(results)) if len(groups) > offset + len(results) else None,
        "domain_match": ("受控硬标签严格过滤" if strict_domain else "受控硬标签加权 + 关键词联合召回") if domain else None,
        "scope": "同论文编号的卡片分组并保留其他卡片入口。",
        "pdf_required": False,
    }
    while len(json.dumps(response, ensure_ascii=False)) > max_chars and response["results"]:
        response["results"].pop()
        response["next_offset"] = offset + len(response["results"])
    if not response["results"] and len(groups) > offset:
        raise ValueError("Response budget too small for a result; increase max_chars.")
    return response


def _source_health(con, card_id: str, expected_hash: str) -> str:
    row = con.execute("SELECT vault_relpath,card_sha256 FROM cards WHERE id=?", (card_id,)).fetchone()
    if not row or row["card_sha256"] != expected_hash:
        return "index_binding_changed"
    path = (card_store.VAULT / row["vault_relpath"]).resolve()
    if not path.is_relative_to(card_store.VAULT) or not path.is_file():
        return "source_missing"
    try:
        digest = hashlib.sha256(path.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
    except (OSError, UnicodeError):
        return "source_unreadable"
    return "current" if digest == expected_hash else "source_changed"


def _coverage(con) -> dict[str, Any]:
    count, known, unknown = con.execute("SELECT count(*),sum(per_channel_gsps IS NOT NULL),sum(per_channel_gsps IS NULL) FROM performance").fetchone()
    bibliography = con.execute("SELECT count(*) FROM bibliography").fetchone()[0]
    return {"curated_records": count, "known_channel_rate": known or 0, "unknown_channel_rate": unknown or 0,
            "bibliography_records": bibliography,
            "limitation": "仅部分手工整理的已有卡片；排序不代表全库或全球最高。"}


def query_performance(architecture: str | None = None, domain: str | None = None,
                      evidence_kind: str = "measured", min_nominal_bits: int | None = None,
                      metric: str = "per_channel_gsps", include_partial: bool = False,
                      limit: int = 5, min_sndr_db: float | None = None,
                      max_power_mw: float | None = None, process_nm: int | None = None) -> dict[str, Any]:
    if architecture is not None and architecture not in ARCHITECTURES:
        raise ValueError("Unknown architecture family.")
    if domain is not None and domain not in DOMAINS_ALLOWED:
        raise ValueError("Unknown signal domain.")
    if evidence_kind not in EVIDENCE or metric not in {"per_channel_gsps", "total_gsps"} or not 1 <= limit <= 20:
        raise ValueError("Invalid evidence, metric or limit.")
    if min_nominal_bits is not None and (not isinstance(min_nominal_bits, int) or isinstance(min_nominal_bits, bool) or not 1 <= min_nominal_bits <= 32):
        raise ValueError("min_nominal_bits must be an integer from 1 to 32.")
    clauses, params = [], []
    for field, value in (("architecture", architecture), ("domain", domain)):
        if value is not None:
            clauses.append(field + "=?")
            params.append(value)
    if evidence_kind != "all":
        clauses.append("evidence_kind=?")
        params.append(evidence_kind)
    if min_nominal_bits is not None:
        clauses.append("nominal_bits>=?")
        params.append(min_nominal_bits)
    where = " WHERE " + " AND ".join(clauses) if clauses else ""
    with closing(card_store.connect()) as con:
        coverage = _coverage(con)
        rows = con.execute("SELECT * FROM performance" + where, params).fetchall()
        unknown_channel = sum(row["per_channel_gsps"] is None for row in rows)
        partial = sum(row["channel_scope"] != "complete_lanes" for row in rows)
        eligible, stale = [], []
        for row in rows:
            record = json.loads(row["payload"])
            health = _source_health(con, record["card_id"], record["source_card_sha256"])
            if health != "current":
                stale.append({"record_id": record["record_id"], "status": health})
                continue
            if record[metric] is None:
                continue
            if metric == "per_channel_gsps" and not include_partial and record["channel_scope"] != "complete_lanes":
                continue
            if process_nm is not None and record.get("process_nm") != process_nm:
                continue
            if max_power_mw is not None:
                pw = record.get("power_mw")
                if pw is None or pw > max_power_mw:
                    continue
            if min_sndr_db is not None:
                sndrs = [m["value"] for m in record.get("system_measurements", []) if m.get("metric") == "sndr" and isinstance(m.get("value"), (int, float))]
                if not sndrs or max(sndrs) < min_sndr_db:
                    continue
            eligible.append(record)
        eligible.sort(key=lambda r: (-r[metric], r["paper_id"], r["record_id"]))
        results = []
        for r in eligible[:limit]:
            item = {k: r.get(k) for k in ("record_id", "paper_id", "card_id", "paper_title", "year", "venue", "doi", "doi_status", "architecture", "domain", "process_nm", "power_mw", "power_scope", "total_gsps", "logical_lanes", "per_channel_gsps", "nominal_bits", "evidence_kind", "rate_basis", "channel_scope", "scope_note", "evidence")}
            item["system_measurement_examples"] = [{k: m[k] for k in ("metric", "value", "unit", "fs_gsps", "input_frequency_ghz", "input_condition", "evidence_kind", "scope")} for m in r.get("system_measurements", [])]
            results.append(item)
        return {"filters": {"architecture": architecture, "domain": domain, "evidence_kind": evidence_kind,
                            "min_nominal_bits": min_nominal_bits, "metric": metric, "include_partial": include_partial},
                "coverage": coverage, "matching_records": len(rows), "unknown_channel_rate": unknown_channel,
                "partial_or_shared_records": partial, "stale_records_excluded": stale,
                "eligible_records": len(eligible), "results": results,
                "measurement_scope": "measured 指卡片中整机芯片测量；通道速率是运行配置，不自动代表独立通道性能实测。",
                "pdf_required": False}


def read_performance_record(record_id: str) -> dict[str, Any]:
    if not re.fullmatch(r"(?:TI\d{3}|S\d{3})-main", record_id):
        raise ValueError("Invalid performance record ID.")
    with closing(card_store.connect()) as con:
        row = con.execute("SELECT payload FROM performance WHERE record_id=?", (record_id,)).fetchone()
        if not row:
            raise ValueError("Performance record not found.")
        record = json.loads(row["payload"])
        health = _source_health(con, record["card_id"], record["source_card_sha256"])
        if health != "current":
            raise ValueError("Source card is missing or changed; review the evidence before rebuilding: " + health)
        return {"record": record, "bibliography": card_store.paper_info(con, record["paper_id"]),
                "source_card_status": health, "pdf_required": False,
                "caution": "仅为对应来源卡片整理，不意味着本次重读原 PDF。"}


def get_related(paper_id: str, direction: str = "outgoing", limit: int = 8, offset: int = 0) -> dict[str, Any]:
    if not re.fullmatch(r"(?:TI\d{3}|S\d{3})", paper_id) or direction not in {"outgoing", "incoming"} or not 1 <= limit <= 20 or not 0 <= offset <= 200:
        raise ValueError("Invalid paper ID, direction or pagination.")
    column = "from_paper_id" if direction == "outgoing" else "to_paper_id"
    with closing(card_store.connect()) as con:
        all_rows = con.execute("SELECT * FROM citations WHERE " + column + "=? ORDER BY from_paper_id,to_paper_id", (paper_id,)).fetchall()
        results, stale_count = [], 0
        for row in all_rows:
            if _source_health(con, row["source_card_id"], row["source_card_sha256"]) != "current":
                stale_count += 1
                continue
            other_id = row["to_paper_id"] if direction == "outgoing" else row["from_paper_id"]
            bib = card_store.paper_info(con, other_id) or {}
            item = dict(row)
            item["other_paper"] = {k: bib.get(k) for k in ("id", "title", "year", "venue", "identifier", "identifier_status")}
            results.append(item)
        total = len(results)
        return {"paper_id": paper_id, "direction": direction, "relation": "cites", "depth": 1,
                "results": results[offset:offset + limit], "total": total,
                "next_offset": offset + limit if offset + limit < total else None,
                "stale_edges_excluded": stale_count, "coverage": "既有引用索引的部分关系；缺失不等于未引用。",
                "caution": "书目引用不等于技术继承；原文页码未记录时不可猜。", "pdf_required": False}


def main() -> None:
    parser = argparse.ArgumentParser(description="TI-ADC PDF-free research index")
    parser.add_argument("command", choices=("domains", "search", "performance", "record", "related"))
    parser.add_argument("value", nargs="?")
    parser.add_argument("--domain-id")
    parser.add_argument("--venue")
    parser.add_argument("--arch-family")
    parser.add_argument("--research-group")
    parser.add_argument("--strict-domain", action="store_true")
    parser.add_argument("--architecture", choices=sorted(ARCHITECTURES))
    parser.add_argument("--signal-domain", choices=sorted(DOMAINS_ALLOWED))
    parser.add_argument("--evidence", choices=sorted(EVIDENCE), default="measured")
    parser.add_argument("--min-bits", type=int)
    parser.add_argument("--metric", choices=("per_channel_gsps", "total_gsps"), default="per_channel_gsps")
    parser.add_argument("--include-partial", action="store_true")
    parser.add_argument("--direction", choices=("outgoing", "incoming"), default="outgoing")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--max-chars", type=int, default=3500)
    a = parser.parse_args()
    if a.command == "domains": result = get_domain_index(a.value)
    elif a.command == "search": result = search_research(a.value or "", a.domain_id, a.limit, a.offset, a.max_chars, venue=a.venue, arch_family=a.arch_family, research_group=a.research_group, strict_domain=a.strict_domain)
    elif a.command == "performance": result = query_performance(a.architecture, a.signal_domain, a.evidence, a.min_bits, a.metric, a.include_partial, a.limit)
    elif a.command == "record": result = read_performance_record(a.value or "")
    else: result = get_related(a.value or "", a.direction, a.limit, a.offset)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    main()
