#!/usr/bin/env python3
"""Read-only SQLite FTS5 chapter & section search over MinerU tier='standard' fulltexts.

Supports 6-track controlled corpus classification (`app/curation/fulltext_catalog.json`)
so TI-ADC, Time-Domain, High-Speed SAR/Pipeline, gm/ID, AIC Automation, and Wireline/VCSEL
documents are cleanly compartmentalized with zero cross-domain retrieval noise.
"""
from __future__ import annotations

from collections import Counter
from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import tempfile
from typing import Any
import unicodedata

import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent))
import card_store
import knowledge_text

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
FULLTEXT_ROOT = Path(os.environ.get("TIADC_FULLTEXT_ROOT", str(PROJECT / "fulltext"))).resolve()
FULLTEXT_DB = Path(os.environ.get("TIADC_FULLTEXT_DB", str(ROOT / "data" / "fulltext_sections.sqlite3"))).resolve()
FULLTEXT_CATALOG = ROOT / "curation" / "fulltext_catalog.json"

ALLOWED_TRACKS = {
    "ti_adc_core_and_calibration",
    "time_domain_and_hybrid_zml",
    "high_speed_sar_and_pipeline_blocks",
    "gmid_analog_sizing_and_modeling",
    "aic_ml_eda_automation",
    "high_speed_wireline_optical_power",
}

NOISE_HEADING_RE = re.compile(
    r"\b(references|bibliography|acknowledg(?:e)?ments?|curriculum\s+vitae|list\s+of\s+(?:figures|tables)|contents)\b"
    r"|参考文献|致谢|目录",
    re.I,
)


def _load_ft_catalog() -> dict[str, dict[str, Any]]:
    if not FULLTEXT_CATALOG.is_file():
        return {}
    data = json.loads(FULLTEXT_CATALOG.read_text(encoding="utf-8"))
    return data.get("docs", {}) if isinstance(data, dict) else {}


def _infer_doc_meta(group: str, doc_id: str, text_head: str, has_chapters: bool) -> tuple[str, str, str]:
    first_h = next((ln.lstrip("#").strip() for ln in text_head.splitlines() if ln.strip().startswith("#")), doc_id)
    title = re.sub(r"<[^>]+>", "", first_h)[:220] if first_h else doc_id
    if group == "00_PhD_Theses_and_Books" or has_chapters:
        doc_tier = "phd_thesis_or_textbook"
    else:
        doc_tier = "paper_fulltext"

    low = f"{group} {doc_id} {text_head[:1800]}".lower()
    if "asscc" in low or "a-sscc" in low or "asian solid-state" in low:
        venue = "A-SSCC"
    elif "cicc" in low or "custom integrated circuits" in low:
        venue = "CICC"
    elif "ucb_eecs" in low or "berkeley" in low:
        venue = "UCB_PhD_Thesis"
    elif doc_tier == "phd_thesis_or_textbook":
        venue = "Thesis_or_Textbook"
    elif "isscc" in low:
        venue = "ISSCC"
    elif "solid-state circuits" in low or "jssc" in low:
        venue = "JSSC"
    else:
        venue = "Paper_Fulltext"
    return doc_tier, venue, title


def _extract_figures(section_md: str) -> list[str]:
    found: list[str] = []
    for m in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", section_md):
        clean = m.strip().split()[0].replace("\\", "/")
        if clean not in found:
            found.append(clean)
    return found[:30]


def _split_markdown_sections(md_text: str, max_chunk_chars: int = 12000) -> list[tuple[str, str]]:
    lines = md_text.splitlines()
    headings: list[tuple[int, str]] = []
    for idx, ln in enumerate(lines):
        m = re.match(r"^(#{1,3})\s+(.+?)\s*$", ln)
        if m:
            headings.append((idx, m.group(2).strip()))

    if not headings:
        raw = md_text.strip()
        if not raw:
            return []
        return [(f"Part {k}", raw[off:off + max_chunk_chars]) for k, off in enumerate(range(0, len(raw), max_chunk_chars), 1)]

    sections: list[tuple[str, str]] = []
    if headings[0][0] > 0:
        preamble = "\n".join(lines[:headings[0][0]]).strip()
        if len(preamble) >= 120:
            sections.append(("Frontmatter & Abstract", preamble))

    for k, (start_i, htitle) in enumerate(headings):
        end_i = headings[k + 1][0] if k + 1 < len(headings) else len(lines)
        chunk = "\n".join(lines[start_i:end_i]).strip()
        if len(chunk) < 80:
            continue
        if len(chunk) <= max_chunk_chars:
            sections.append((htitle, chunk))
        else:
            for part_no, off in enumerate(range(0, len(chunk), max_chunk_chars), 1):
                sections.append((f"{htitle} (Part {part_no})", chunk[off:off + max_chunk_chars]))
    return sections


def build(fulltext_root: Path = FULLTEXT_ROOT, db: Path = FULLTEXT_DB) -> dict[str, Any]:
    fulltext_root, db = fulltext_root.resolve(), db.resolve()
    md_root = fulltext_root / "md"
    chapters_root = fulltext_root / "chapters"
    if not md_root.is_dir():
        raise ValueError(f"Fulltext md directory not found: {md_root}")
    db.parent.mkdir(parents=True, exist_ok=True)
    ft_cat = _load_ft_catalog()

    handle, temp_name = tempfile.mkstemp(prefix="fulltext_build_", suffix=".sqlite3", dir=db.parent)
    os.close(handle)
    temp = Path(temp_name)

    docs_count = 0
    sections_count = 0
    by_tier: Counter[str] = Counter()
    by_venue: Counter[str] = Counter()
    by_track: Counter[str] = Counter()

    try:
        con = sqlite3.connect(temp)
        con.executescript("""
        CREATE TABLE fulltext_docs (
            doc_id TEXT PRIMARY KEY,
            group_name TEXT NOT NULL,
            doc_tier TEXT NOT NULL,
            venue_hint TEXT NOT NULL,
            track TEXT NOT NULL,
            subtopic TEXT NOT NULL,
            one_line_cn TEXT NOT NULL,
            title TEXT NOT NULL,
            md_relpath TEXT NOT NULL,
            has_chapters INTEGER NOT NULL,
            section_count INTEGER NOT NULL,
            total_chars INTEGER NOT NULL,
            sha256 TEXT NOT NULL
        );
        CREATE INDEX idx_ft_track ON fulltext_docs(track, doc_tier);
        CREATE TABLE fulltext_sections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doc_id TEXT NOT NULL,
            section_ord INTEGER NOT NULL,
            heading TEXT NOT NULL,
            is_noise INTEGER NOT NULL,
            char_count INTEGER NOT NULL,
            figures_json TEXT NOT NULL,
            body TEXT NOT NULL,
            UNIQUE(doc_id, section_ord)
        );
        CREATE INDEX idx_ft_doc ON fulltext_sections(doc_id, section_ord);
        CREATE VIRTUAL TABLE fulltext_fts USING fts5(doc_terms, heading_terms, body_terms, tokenize='unicode61');
        CREATE TABLE build_info (key TEXT PRIMARY KEY, value TEXT NOT NULL);
        """)

        for md_path in sorted(md_root.rglob("*.md")):
            raw = md_path.read_text(encoding="utf-8", errors="replace")
            if len(raw.strip()) < 100:
                continue
            doc_id = md_path.stem
            group = md_path.parent.name
            ch_dir = chapters_root / doc_id
            has_ch = int(ch_dir.is_dir() and any(ch_dir.glob("Ch*.md")))
            doc_tier, venue_hint, title = _infer_doc_meta(group, doc_id, raw[:3000], bool(has_ch))
            cmeta = ft_cat.get(doc_id, {})
            track = cmeta.get("track") if cmeta.get("track") in ALLOWED_TRACKS else "ti_adc_core_and_calibration"
            subtopic = str(cmeta.get("subtopic") or "")[:120]
            one_line = str(cmeta.get("one_line_cn") or title)[:160]

            sec_pairs: list[tuple[str, str]] = []
            if has_ch:
                for ch_p in sorted(ch_dir.glob("Ch*.md")):
                    ch_txt = ch_p.read_text(encoding="utf-8", errors="replace")
                    for sub_h, sub_body in _split_markdown_sections(ch_txt, max_chunk_chars=12000):
                        sec_pairs.append((f"[{ch_p.stem}] {sub_h}", sub_body))
            if not sec_pairs:
                sec_pairs = _split_markdown_sections(raw, max_chunk_chars=12000)

            digest = hashlib.sha256(raw.encode("utf-8", errors="replace")).hexdigest()
            rel_md = md_path.relative_to(fulltext_root).as_posix()
            con.execute(
                "INSERT INTO fulltext_docs VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (doc_id, group, doc_tier, venue_hint, track, subtopic, one_line, title, rel_md, has_ch, len(sec_pairs), len(raw), digest),
            )
            doc_terms = " ".join(knowledge_text.tokenize(f"{doc_id} {venue_hint} {track} {subtopic} {one_line} {title}"))

            for ord_no, (heading, sec_body) in enumerate(sec_pairs, 1):
                is_noise = int(bool(NOISE_HEADING_RE.search(heading)))
                figs = _extract_figures(sec_body)
                cur = con.execute(
                    "INSERT INTO fulltext_sections(doc_id, section_ord, heading, is_noise, char_count, figures_json, body) VALUES (?,?,?,?,?,?,?)",
                    (doc_id, ord_no, heading[:240], is_noise, len(sec_body), json.dumps(figs, ensure_ascii=False), sec_body),
                )
                rowid = cur.lastrowid
                h_terms = " ".join(knowledge_text.tokenize(heading))
                b_terms = " ".join(knowledge_text.tokenize(knowledge_text.clean_markdown(sec_body)))
                con.execute(
                    "INSERT INTO fulltext_fts(rowid, doc_terms, heading_terms, body_terms) VALUES (?,?,?,?)",
                    (rowid, doc_terms, h_terms, b_terms),
                )
                sections_count += 1

            docs_count += 1
            by_tier[doc_tier] += 1
            by_venue[venue_hint] += 1
            by_track[track] += 1

        report = {
            "fulltext_root": str(fulltext_root),
            "docs_indexed": docs_count,
            "sections_indexed": sections_count,
            "docs_by_tier": dict(by_tier),
            "docs_by_track": dict(by_track.most_common()),
            "docs_by_venue_hint": dict(by_venue.most_common()),
        }
        for k, v in report.items():
            con.execute("INSERT INTO build_info VALUES (?,?)", (k, json.dumps(v, ensure_ascii=False)))
        con.commit()
        con.close()
        os.replace(temp, db)
        return report
    finally:
        if temp.exists():
            temp.unlink()


def connect(db: Path = FULLTEXT_DB) -> sqlite3.Connection:
    if not db.is_file():
        raise ValueError("L3 全文层未挂载：公开版不附论文全文。请按 docs/03 用自有 PDF 的 MinerU 结果建立 fulltext/ 后运行 python app/fulltext_store.py build；在此之前请用 L1/L2 卡片回答。")
    con = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def status(db: Path = FULLTEXT_DB) -> dict[str, Any]:
    if not db.is_file():
        return {"available": False, "docs_indexed": 0, "sections_indexed": 0}
    with closing(connect(db)) as con:
        info = {k: json.loads(v) for k, v in con.execute("SELECT key, value FROM build_info")}
        info["available"] = True
        return info


def list_theses_and_books(doc_id: str | None = None, db: Path = FULLTEXT_DB) -> dict[str, Any]:
    with closing(connect(db)) as con:
        if doc_id:
            doc = con.execute("SELECT * FROM fulltext_docs WHERE doc_id=?", (doc_id,)).fetchone()
            if not doc:
                raise ValueError(f"未找到文档 doc_id={doc_id}；请先不传参数查看可用博士论文与教材列表。")
            secs = con.execute(
                "SELECT section_ord, heading, is_noise, char_count FROM fulltext_sections WHERE doc_id=? ORDER BY section_ord",
                (doc_id,),
            ).fetchall()
            return {
                "doc": dict(doc),
                "toc_sections": [dict(s) for s in secs],
                "usage_tip": "选定核心章节后调用 read_paper_section(doc_id=..., section_ord=...) 按节精读，避免加载整本书。",
            }
        rows = con.execute(
            "SELECT doc_id, track, venue_hint, one_line_cn, title, has_chapters, section_count, total_chars FROM fulltext_docs WHERE doc_tier='phd_thesis_or_textbook' ORDER BY track, doc_id"
        ).fetchall()
        return {
            "count": len(rows),
            "theses_and_books": [dict(r) for r in rows],
            "usage_tip": "也可直接读取 TB01..TB16 导读卡了解每本书必读章节，或传 doc_id 查看 L0 章节目录。",
        }


def list_corpus(track: str | None = None, limit: int = 30, offset: int = 0, db: Path = FULLTEXT_DB) -> dict[str, Any]:
    if track is not None and track not in ALLOWED_TRACKS:
        raise ValueError(f"track 必须是 {sorted(ALLOWED_TRACKS)} 之一。")
    if not db.is_file():
        cat = json.loads(FULLTEXT_CATALOG.read_text(encoding="utf-8")).get("docs", {}) if FULLTEXT_CATALOG.is_file() else {}
        items = list(cat.values()) if isinstance(cat, dict) else list(cat)
        counts: dict[str, int] = {}
        for it in items:
            counts[it.get("track", "")] = counts.get(it.get("track", ""), 0) + 1
        sel = [it for it in items if not track or it.get("track") == track]
        page = sel[offset:offset + limit]
        return {"mounted": False, "note": "L3 全文未挂载，仅返回目录；挂载方法见 docs/03。", "track_filter": track,
                "tracks_overview": counts, "total_matching": len(sel), "offset": offset,
                "next_offset": offset + len(page) if offset + len(page) < len(sel) else None, "docs": page}
    with closing(connect(db)) as con:
        track_counts = {r["track"]: r["cnt"] for r in con.execute("SELECT track, count(*) AS cnt FROM fulltext_docs GROUP BY track")}
        if track:
            rows = con.execute(
                "SELECT doc_id, doc_tier, venue_hint, track, subtopic, one_line_cn, section_count FROM fulltext_docs WHERE track=? ORDER BY doc_tier DESC, doc_id LIMIT ? OFFSET ?",
                (track, limit, offset),
            ).fetchall()
            total = track_counts.get(track, 0)
        else:
            rows = con.execute(
                "SELECT doc_id, doc_tier, venue_hint, track, subtopic, one_line_cn, section_count FROM fulltext_docs ORDER BY track, doc_id LIMIT ? OFFSET ?",
                (limit, offset),
            ).fetchall()
            total = sum(track_counts.values())
        return {
            "track_filter": track,
            "tracks_overview": track_counts,
            "total_matching": total,
            "offset": offset,
            "next_offset": (offset + len(rows)) if (offset + len(rows)) < total else None,
            "docs": [dict(r) for r in rows],
        }


def _snippet(text: str, query: str, length: int) -> str:
    folded = unicodedata.normalize("NFKC", text).casefold()
    groups = card_store.concept_groups(query)
    positions = [folded.find(t) for g in groups for t in g if folded.find(t) >= 0]
    starts = {0} | {max(0, pos - 90) for pos in positions}

    def score(st: int) -> tuple[int, int]:
        win = folded[st:st + length]
        return sum(any(t in win for t in g) for g in groups), -st

    best = max(starts, key=score)
    return text[best:best + length]


def search_sections(
    query: str,
    doc_tier: str = "all",
    doc_id: str | None = None,
    venue_hint: str | None = None,
    track: str | None = None,
    include_references: bool = False,
    limit: int = 6,
    excerpt_chars: int = 700,
    compact: bool = False,
    db: Path = FULLTEXT_DB,
) -> dict[str, Any]:
    if doc_tier not in {"all", "phd_thesis_or_textbook", "paper_fulltext"}:
        raise ValueError("doc_tier 必须是 all、phd_thesis_or_textbook 或 paper_fulltext。")
    if track is not None and track not in ALLOWED_TRACKS:
        raise ValueError(f"track 必须是 {sorted(ALLOWED_TRACKS)} 之一。")
    groups = card_store.concept_groups(query)
    if not groups:
        return {"query": query, "count": 0, "results": []}
    terms = sorted(set().union(*groups))
    match = " OR ".join('"' + t.replace('"', '""') + '"' for t in terms)

    sql = """
    SELECT s.doc_id, s.section_ord, s.heading, s.is_noise, s.char_count, s.figures_json, s.body,
           d.doc_tier, d.venue_hint, d.track, d.one_line_cn, d.title AS doc_title,
           fulltext_fts.doc_terms, fulltext_fts.heading_terms, fulltext_fts.body_terms,
           bm25(fulltext_fts, 2.5, 3.0, 1.0) AS rank
    FROM fulltext_fts
    JOIN fulltext_sections s ON s.id = fulltext_fts.rowid
    JOIN fulltext_docs d ON d.doc_id = s.doc_id
    WHERE fulltext_fts MATCH ?
    """
    params: list[Any] = [match]
    if not include_references:
        sql += " AND s.is_noise = 0"
    if doc_tier != "all":
        sql += " AND d.doc_tier = ?"
        params.append(doc_tier)
    if doc_id:
        sql += " AND s.doc_id = ?"
        params.append(doc_id)
    if venue_hint:
        sql += " AND LOWER(d.venue_hint) = LOWER(?)"
        params.append(venue_hint)
    if track:
        sql += " AND d.track = ?"
        params.append(track)
    sql += " ORDER BY rank LIMIT 240"

    with closing(connect(db)) as con:
        candidates = []
        for row in con.execute(sql, params):
            item = dict(row)
            all_toks = set(item.pop("doc_terms").split()) | set(item.pop("heading_terms").split()) | set(item.pop("body_terms").split())
            item["matched_concepts"] = sum(bool(g & all_toks) for g in groups)
            candidates.append(item)
        candidates.sort(key=lambda x: (-x["matched_concepts"], x["rank"]))
        chosen = candidates[:limit]

        results = []
        for it in chosen:
            body = it["body"]
            if compact:
                results.append({
                    "doc_id": it["doc_id"],
                    "section_ord": it["section_ord"],
                    "track": it["track"],
                    "doc_tier": it["doc_tier"],
                    "heading": it["heading"],
                    "snippet": _snippet(body, query, 120),
                })
            else:
                results.append({
                    "doc_id": it["doc_id"],
                    "doc_title": it["doc_title"],
                    "one_line_cn": it["one_line_cn"],
                    "track": it["track"],
                    "doc_tier": it["doc_tier"],
                    "venue": it["venue_hint"],
                    "section_ord": it["section_ord"],
                    "heading": it["heading"],
                    "char_count": it["char_count"],
                    "matched_concepts": f"{it['matched_concepts']}/{len(groups)}",
                    "figures": json.loads(it["figures_json"]),
                    "excerpt": _snippet(body, query, excerpt_chars),
                })
        return {
            "query": query,
            "doc_tier": doc_tier,
            "track": track,
            "count": len(results),
            "results": results,
            "usage_tip": "命中段落后用 read_paper_section(doc_id, section_ord) 读取完整公式推导与图注；原论文细节不是已验证 Skill。",
        }


def read_section(doc_id: str, section_ord: int, offset: int = 0, max_chars: int = 7000, db: Path = FULLTEXT_DB) -> dict[str, Any]:
    with closing(connect(db)) as con:
        doc = con.execute("SELECT * FROM fulltext_docs WHERE doc_id=?", (doc_id,)).fetchone()
        if not doc:
            raise ValueError(f"未找到文档 doc_id={doc_id}。")
        sec = con.execute(
            "SELECT section_ord, heading, is_noise, char_count, figures_json, body FROM fulltext_sections WHERE doc_id=? AND section_ord=?",
            (doc_id, section_ord),
        ).fetchone()
        if not sec:
            raise ValueError(f"文档 {doc_id} 没有 section_ord={section_ord}（总节数 {doc['section_count']}）。")
        body = sec["body"]
        if offset > len(body):
            raise ValueError("offset 超出该节总字符数。")
        end = min(len(body), offset + max_chars)
        return {
            "doc_id": doc_id,
            "doc_title": doc["title"],
            "track": doc["track"],
            "doc_tier": doc["doc_tier"],
            "venue": doc["venue_hint"],
            "section_ord": sec["section_ord"],
            "total_sections_in_doc": doc["section_count"],
            "heading": sec["heading"],
            "figures": json.loads(sec["figures_json"]),
            "text": body[offset:end],
            "offset": offset,
            "next_offset": end if end < len(body) else None,
            "total_chars": len(body),
            "pdf_required": False,
        }


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Build or query TI-ADC fulltext section index")
    ap.add_argument("cmd", choices=("build", "status", "theses", "corpus", "search", "read"))
    ap.add_argument("arg1", nargs="?")
    ap.add_argument("arg2", nargs="?", type=int, default=1)
    a = ap.parse_args()
    if a.cmd == "build":
        res = build()
    elif a.cmd == "status":
        res = status()
    elif a.cmd == "theses":
        res = list_theses_and_books(a.arg1)
    elif a.cmd == "corpus":
        res = list_corpus(a.arg1)
    elif a.cmd == "search":
        res = search_sections(a.arg1 or "timing skew")
    else:
        res = read_section(a.arg1 or "", a.arg2)
    print(json.dumps(res, ensure_ascii=False, indent=2))
