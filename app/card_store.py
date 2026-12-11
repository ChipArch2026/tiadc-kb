#!/usr/bin/env python3
"""Index the existing Markdown knowledge cards and their image attachments.

This module does not open, parse, index or require any PDF.  Public release build:
the vault contains original commentary cards only (no paper fulltext or figures).
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sqlite3
import tempfile
from typing import Any
from urllib.parse import unquote

import sys as _sys; _sys.path.insert(0, str(Path(__file__).resolve().parent))
import knowledge_text


ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
DEFAULT_VAULT = PROJECT / "vault"
DEFAULT_CATALOG = PROJECT / "metadata" / "papers.csv"
PUBLIC_ROOT = (PROJECT / "public-release").resolve()
VAULT = Path(os.environ.get("TIADC_CARD_VAULT", str(DEFAULT_VAULT))).resolve()
DB = Path(os.environ.get("TIADC_CARD_DB", str(ROOT / "data" / "cards_only.sqlite3"))).resolve()
CATALOG = Path(os.environ.get("TIADC_CARD_CATALOG", str(DEFAULT_CATALOG))).resolve()
CURATED_LINKS = ROOT / "curation" / "card_links.json"
CURATED_PERFORMANCE = ROOT / "curation" / "performance_records.json"
CURATED_CITATIONS = ROOT / "curation" / "citation_edges.json"
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}
CARD_ALIASES = [
    (("自举开关", "自举", "bootstrap", "bootstrapped"), {"自举", "bootstrap", "bootstrapped"}),
    (("开关", "switch"), {"开关", "switch", "switches", "switching", "switched"}),
    (("采样前端", "前端", "front end", "frontend"), {"前端", "frontend", "front"}),
    (("宽温", "温度", "temperature"), {"宽温", "温度", "temperature", "temperatures"}),
    (("八通道", "八路", "8路", "8-channel", "8 channel"), {"八通", "八路", "8", "eight"}),
    (("参考缓冲", "参考驱动", "reference buffer"), {"参考", "缓冲", "reference", "buffer"}),
    (("比较器", "comparator"), {"比较", "较器", "comparator"}),
    (("时钟", "clock"), {"时钟", "clock", "clocking"}),
    (("残差", "residue"), {"残差", "residue", "residual"}),
]


def concept_groups(query: str) -> list[set[str]]:
    groups = knowledge_text.concept_groups(query)
    text = query.casefold()
    for triggers, alternatives in CARD_ALIASES:
        if any(trigger in text for trigger in triggers) and not any(alternatives == group for group in groups):
            groups.append(set(alternatives))
    # Very common abbreviations should not outweigh the research question.
    if len(groups) > 2:
        groups = [group for group in groups if group not in ({"ti"}, {"adc"})]
    return groups[:20]


def card_id(path: Path, vault: Path, raw: str) -> str:
    metadata = frontmatter(raw)
    structure_id = metadata.get("structure_id", "")
    if re.fullmatch(r"ST\d+", structure_id, flags=re.I):
        return structure_id.upper()
    topic_id = metadata.get("topic_id", "")
    if re.fullmatch(r"TH\d+", topic_id, flags=re.I):
        return topic_id.upper()
    tb_id = metadata.get("tb_id", "")
    if re.fullmatch(r"TB\d+", tb_id, flags=re.I):
        return tb_id.upper()
    paper_id = metadata.get("paper_id", "").strip('"').upper()
    if re.fullmatch(r"[A-Z]+\d+", paper_id):
        if metadata.get("type", "").strip('"') == "paper":
            return paper_id
        if metadata.get("type", "").strip('"') == "paper-extension":
            return paper_id + "-EXT"
    key = path.relative_to(vault).as_posix().casefold()
    return "CARD" + hashlib.sha256(key.encode("utf-8")).hexdigest()[:12].upper()


def frontmatter(raw: str) -> dict[str, str]:
    parts = raw.split("---", 2)
    if len(parts) < 3 or parts[0].strip():
        return {}
    fields = {}
    for line in parts[1].splitlines():
        m = re.match(r"^([\w-]+):\s*(.*?)\s*$", line)
        if m:
            fields[m.group(1)] = m.group(2).strip().strip("\"'")
    return fields


def title_of(raw: str, path: Path) -> str:
    body = raw.split("---", 2)[-1]
    match = re.search(r"(?m)^#\s+(.+?)\s*$", body)
    return match.group(1).strip() if match else path.stem


def extract_paper_id(raw: str, fields: dict[str, str], path: Path) -> str:
    explicit = fields.get("paper_id", "").upper()
    if re.fullmatch(r"(?:TI\d{3}|S\d{3})", explicit):
        return explicit
    match = re.search(r"(?i)\bTI(?:-SAR)?\s*[- ]?(\d{3})\b", path.stem)
    if match:
        return "TI" + match.group(1)
    source = fields.get("source_pdf", "").replace("\\", "/")
    basename = source.rsplit("/", 1)[-1]
    return knowledge_text.SUPPLEMENT_IDS.get(basename, "")


def figure_names(raw: str) -> list[str]:
    found = []
    for w, m in re.findall(r"!\[\[([^\]]+)\]\]|!\[[^\]]*\]\(([^)]+)\)", raw):
        target = unquote((w or m).split("|", 1)[0].split("#", 1)[0].strip()).replace("\\", "/")
        name = target.rsplit("/", 1)[-1]
        if Path(name).suffix.casefold() in IMAGE_EXTS and name not in found:
            found.append(name)
    return found


def discovered_cards(vault: Path) -> list[tuple[str, Path]]:
    groups = [
        ("paper_card", vault / "03-论文卡", True),
        ("structure_card", vault / "04-电路结构卡" / "结构卡片", True),
        ("thesis_card", vault / "05-博士论文与专著导读", True),
        ("topic", vault / "02-专题综合", False),
        ("navigation", vault / "04-电路结构卡", False),
        ("navigation", vault / "01-导航", False),
    ]
    extra_home = [("navigation", vault / "00-从这里开始.md")] if (vault / "00-从这里开始.md").is_file() else []
    result = []
    for kind, root, recursive in groups:
        if not root.is_dir():
            continue
        candidates = root.rglob("*.md") if recursive else root.glob("*.md")
        for path in sorted(candidates):
            if kind == "navigation" and "模板" in path.stem:
                continue
            result.append((kind, path))
    return extra_home + result


def load_catalog(path: Path) -> dict[str, dict[str, str]]:
    if not path.is_file():
        return {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def load_curated_links(path: Path | None = None) -> dict[str, dict[str, Any]]:
    """Load version-bound card-to-bibliography mappings without changing cards."""
    path = path or CURATED_LINKS
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != 1 or not isinstance(data.get("links"), list):
        raise ValueError("论文卡关联清单格式不正确。")
    result = {}
    for item in data["links"]:
        ident = item.get("card_id", "")
        if not re.fullmatch(r"(?:CARD[A-F0-9]{12}|ST\d+|[A-Z]+\d+(?:-EXT)?)", ident) or ident in result:
            raise ValueError("论文卡关联清单编号无效或重复。")
        result[ident] = item
    return result


def build(vault: Path = VAULT, db: Path = DB, catalog: Path = CATALOG) -> dict[str, Any]:
    vault, db, catalog = vault.resolve(), db.resolve(), catalog.resolve()
    if not vault.is_dir():
        raise ValueError("知识卡目录不存在。")
    db.parent.mkdir(parents=True, exist_ok=True)
    cards = discovered_cards(vault)
    if not cards:
        raise ValueError("未找到知识卡；请检查知识库路径。")
    images: dict[str, list[Path]] = {}
    for path in vault.rglob("*"):
        if path.is_file() and path.suffix.casefold() in IMAGE_EXTS:
            images.setdefault(path.name.casefold(), []).append(path)
    metadata = load_catalog(catalog)
    curated_links = load_curated_links()
    report = {"pdf_required": False, "card_counts": {}, "cards": 0, "figure_references": 0, "resolved_figure_references": 0, "missing_or_ambiguous_figures": [], "paper_links": 0, "curated_paper_links": 0, "link_warnings": [], "bibliography_records": len(metadata), "performance_records": 0, "performance_skipped": 0, "citation_edges": 0, "citation_skipped": 0, "curation_warnings": [], "errors": []}
    handle, temp_name = tempfile.mkstemp(prefix="cards_build_", suffix=".sqlite3", dir=db.parent)
    os.close(handle)
    temp = Path(temp_name)
    image_hashes: dict[Path, str] = {}
    try:
        con = sqlite3.connect(temp)
        con.executescript("""
        CREATE TABLE cards (id TEXT PRIMARY KEY, kind TEXT NOT NULL, title TEXT NOT NULL, vault_relpath TEXT NOT NULL, paper_id TEXT, status TEXT, body TEXT NOT NULL, card_sha256 TEXT NOT NULL, source_mtime_ns INTEGER, source_size INTEGER, paper_link_basis TEXT NOT NULL);
        CREATE TABLE figures (card_id TEXT NOT NULL, image_name TEXT NOT NULL, vault_relpath TEXT, sha256 TEXT, PRIMARY KEY(card_id,image_name));
        CREATE TABLE bibliography (id TEXT PRIMARY KEY, title TEXT, year TEXT, venue TEXT, authors TEXT, identifier TEXT, identifier_status TEXT, url TEXT, review_status TEXT);
        CREATE TABLE performance (record_id TEXT PRIMARY KEY,paper_id TEXT NOT NULL,card_id TEXT NOT NULL,architecture TEXT NOT NULL,domain TEXT NOT NULL,total_gsps REAL NOT NULL,logical_lanes INTEGER,per_channel_gsps REAL,nominal_bits INTEGER,evidence_kind TEXT NOT NULL,channel_scope TEXT NOT NULL,payload TEXT NOT NULL);
        CREATE INDEX performance_filter ON performance(architecture,domain,evidence_kind,per_channel_gsps);
        CREATE TABLE citations (from_paper_id TEXT NOT NULL,to_paper_id TEXT NOT NULL,relation TEXT NOT NULL,reference_number INTEGER NOT NULL,source_card_id TEXT NOT NULL,source_card_sha256 TEXT NOT NULL,source_markdown_line INTEGER NOT NULL,evidence_status TEXT NOT NULL,PRIMARY KEY(from_paper_id,to_paper_id,relation));
        CREATE INDEX citations_target ON citations(to_paper_id,relation);
        CREATE VIRTUAL TABLE fts USING fts5(title_terms,body_terms,tokenize='unicode61');
        CREATE TABLE build_info (key TEXT PRIMARY KEY,value TEXT NOT NULL);
        """)
        for item in metadata.values():
            con.execute("INSERT INTO bibliography VALUES (?,?,?,?,?,?,?,?,?)", tuple(item.get(k, "") for k in ("id", "title", "year", "venue", "authors", "identifier", "identifier_status", "url", "review_status")))
        for kind, path in cards:
            rel = path.relative_to(vault).as_posix()
            try:
                raw = path.read_text(encoding="utf-8")
                fields = frontmatter(raw)
                ident = card_id(path, vault, raw)
                title = title_of(raw, path)
                pid = extract_paper_id(raw, fields, path)
                link_basis = "existing_frontmatter_path_or_source" if pid else "unlinked"
                text = knowledge_text.clean_markdown(raw)
                if not text:
                    report["errors"].append({"card": rel, "error": "empty_text"})
                    continue
                stat = path.stat()
                checksum = hashlib.sha256(raw.encode("utf-8")).hexdigest()
                mapping = curated_links.get(ident)
                if mapping:
                    expected_pid = mapping.get("paper_id", "")
                    bib = metadata.get(expected_pid, {})
                    valid = (mapping.get("card_relpath") == rel and mapping.get("card_sha256") == checksum
                             and bib.get("title") == mapping.get("bibliography_title")
                             and (not pid or pid == expected_pid))
                    if valid:
                        pid = expected_pid
                        link_basis = "curated:" + str(mapping.get("basis", "unknown"))
                        report["curated_paper_links"] += 1
                    else:
                        report["link_warnings"].append({"card": ident, "reason": "card/catalog changed or conflicting paper ID; curated link not applied"})
                con.execute("INSERT INTO cards VALUES (?,?,?,?,?,?,?,?,?,?,?)", (ident, kind, title, rel, pid, fields.get("status", "未标注"), text, checksum, stat.st_mtime_ns, stat.st_size, link_basis))
                bib = metadata.get(pid, {})
                title_terms = " ".join(knowledge_text.tokenize(f"{ident} {pid} {title} {bib.get('title','')} {bib.get('authors','')} {fields.get('category','')} {fields.get('module_types','')}"))
                body_terms = " ".join(knowledge_text.tokenize(text))
                rowid = con.execute("SELECT rowid FROM cards WHERE id=?", (ident,)).fetchone()[0]
                con.execute("INSERT INTO fts(rowid,title_terms,body_terms) VALUES (?,?,?)", (rowid, title_terms, body_terms))
                for name in figure_names(raw):
                    matches = images.get(name.casefold(), [])
                    report["figure_references"] += 1
                    if len(matches) == 1:
                        image = matches[0]
                        image_rel = image.relative_to(vault).as_posix()
                        if image not in image_hashes:
                            image_hashes[image] = hashlib.sha256(image.read_bytes()).hexdigest()
                        con.execute("INSERT INTO figures VALUES (?,?,?,?)", (ident, name, image_rel, image_hashes[image]))
                        report["resolved_figure_references"] += 1
                    else:
                        con.execute("INSERT INTO figures VALUES (?,?,?,?)", (ident, name, None, None))
                        report["missing_or_ambiguous_figures"].append({"card": ident, "image": name, "matches": len(matches)})
                report["cards"] += 1
                report["paper_links"] += bool(pid)
                report["card_counts"][kind] = report["card_counts"].get(kind, 0) + 1
            except (OSError, UnicodeError, sqlite3.IntegrityError) as e:
                report["errors"].append({"card": rel, "error": type(e).__name__})
        def curated_items(path: Path, key: str) -> list[dict[str, Any]]:
            if not path.is_file():
                return []
            data = json.loads(path.read_text(encoding="utf-8"))
            if data.get("schema") != 1 or not isinstance(data.get(key), list):
                raise ValueError(f"Invalid curated data: {path.name}")
            return data[key]

        for record in curated_items(CURATED_PERFORMANCE, "records"):
            ident = record.get("record_id", "")
            card = con.execute("SELECT card_sha256,vault_relpath,body,paper_id FROM cards WHERE id=?", (record.get("card_id"),)).fetchone()
            if card is None:
                report["performance_skipped"] += 1
                continue
            bib = metadata.get(record.get("paper_id", ""), {})
            total, lanes, lane = record.get("total_gsps"), record.get("logical_lanes"), record.get("per_channel_gsps")
            valid = (re.fullmatch(r"(?:TI\d{3}|S\d{3})-main", ident) and bib.get("title") == record.get("paper_title")
                     and bib.get("year") == record.get("year") and bib.get("venue") == record.get("venue")
                     and (bib.get("identifier") or None) == record.get("doi") and bib.get("identifier_status") == record.get("doi_status")
                     and card[3] == record.get("paper_id")
                     and card[0] == record.get("source_card_sha256") and card[1] == record.get("source_card_relpath")
                     and bool(record.get("evidence", {}).get("card_excerpt"))
                     and record.get("evidence", {}).get("card_excerpt", "") in card[2]
                     and isinstance(total, (int, float)) and not isinstance(total, bool) and math.isfinite(total) and total > 0
                     and record.get("evidence_kind") in {"measured", "simulation_only", "unconfirmed"}
                     and record.get("domain") in {"voltage", "time", "voltage_time"}
                     and record.get("channel_scope") in {"complete_lanes", "partial_backend", "shared_stages", "unknown"})
            bits = record.get("nominal_bits")
            valid = valid and (bits is None or (isinstance(bits, int) and not isinstance(bits, bool) and 1 <= bits <= 32))
            valid = valid and record.get("architecture") in {"pipeline", "pipeline_sar", "pipeline_sar_hybrid", "sar", "sar_tdc", "other_adc"}
            if lanes is not None:
                valid = valid and isinstance(lanes, int) and not isinstance(lanes, bool) and lanes > 0
            if lane is not None:
                valid = valid and isinstance(lane, (int, float)) and not isinstance(lane, bool) and math.isfinite(lane) and lane > 0 and lanes is not None and abs(total / lanes - lane) < 1e-8
            measurements = record.get("system_measurements", [])
            if not isinstance(measurements, list):
                valid = False
            else:
                for measurement in measurements:
                    evidence = measurement.get("evidence", {})
                    excerpt = evidence.get("card_excerpt", "")
                    value = measurement.get("value")
                    fin = measurement.get("input_frequency_ghz")
                    valid = (valid and measurement.get("metric") in {"snr", "sndr", "sfdr"}
                             and isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)
                             and measurement.get("unit") == "dB" and measurement.get("scope") == "whole_adc"
                             and measurement.get("evidence_kind") == record.get("evidence_kind")
                             and measurement.get("fs_gsps") == total and bool(excerpt) and excerpt in card[2]
                             and (fin is None or (isinstance(fin, (int, float)) and not isinstance(fin, bool) and math.isfinite(fin) and fin >= 0)))
                    if valid:
                        nums = [float(x) for x in re.findall(r"(?<![\d.])[-+]?\d+(?:\.\d+)?", excerpt.replace("−", "-"))]
                        valid = any(abs(x - value) < 1e-8 for x in nums)
                    if valid and fin is not None:
                        unit_scale = {"ghz": 1.0, "mhz": 0.001, "khz": 0.000001}
                        frequencies = [float(n) * unit_scale[u.casefold()] for n, u in re.findall(r"(?i)(\d+(?:\.\d+)?)\s*(GHz|MHz|kHz)", excerpt)]
                        valid = any(abs(f - fin) < 1e-7 for f in frequencies)
            if not valid:
                report["curation_warnings"].append({"record": ident, "reason": "source, schema, catalog, measurement or channel arithmetic mismatch; excluded"})
                continue
            try:
                con.execute("INSERT INTO performance VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", (ident, record["paper_id"], record["card_id"], record["architecture"], record["domain"], total, lanes, lane, record.get("nominal_bits"), record["evidence_kind"], record["channel_scope"], json.dumps(record, ensure_ascii=False)))
                report["performance_records"] += 1
            except (sqlite3.IntegrityError, KeyError, TypeError) as e:
                report["curation_warnings"].append({"record": ident, "reason": type(e).__name__})

        citation_source_lines: dict[str, list[str]] = {}
        for edge in curated_items(CURATED_CITATIONS, "edges"):
            card = con.execute("SELECT card_sha256,vault_relpath FROM cards WHERE id=?", (edge.get("source_card_id"),)).fetchone()
            if card is None:
                report["citation_skipped"] += 1
                continue
            valid = (card[0] == edge.get("source_card_sha256") and edge.get("from_paper_id") in metadata
                     and edge.get("to_paper_id") in metadata and edge.get("relation") == "cites"
                     and isinstance(edge.get("reference_number"), int) and edge["reference_number"] > 0
                     and isinstance(edge.get("source_markdown_line"), int) and edge["source_markdown_line"] > 0)
            if valid:
                source_id = edge["source_card_id"]
                if source_id not in citation_source_lines:
                    source_path = (vault / card[1]).resolve()
                    if not source_path.is_relative_to(vault):
                        raise ValueError("Citation source outside the vault.")
                    citation_source_lines[source_id] = source_path.read_text(encoding="utf-8").splitlines()
                lines = citation_source_lines[source_id]
                number = edge["source_markdown_line"]
                if number > len(lines):
                    valid = False
                else:
                    cells = re.split(r"(?<!\\)\|", lines[number - 1])
                    anchor = re.search(r"#(TI\d{3})\\?\|", cells[1]) if len(cells) >= 5 else None
                    def has_reference(cell: str, paper: str, ref: int) -> bool:
                        return bool(re.search(r"#" + re.escape(paper) + r"\\?\|" + re.escape(paper) + r"\]\]\s*\[Ref\." + str(ref) + r"\]", cell))
                    valid = bool(anchor and ((anchor.group(1) == edge["from_paper_id"] and has_reference(cells[2],edge["to_paper_id"],edge["reference_number"]))
                                  or (anchor.group(1) == edge["to_paper_id"] and has_reference(cells[3],edge["from_paper_id"],edge["reference_number"]))))
            if not valid:
                report["curation_warnings"].append({"edge": str(edge.get("from_paper_id")) + "→" + str(edge.get("to_paper_id")), "reason": "source line, reference or schema mismatch; excluded"})
                continue
            try:
                con.execute("INSERT INTO citations VALUES (?,?,?,?,?,?,?,?)", (edge["from_paper_id"],edge["to_paper_id"],edge["relation"],edge["reference_number"],edge["source_card_id"],edge["source_card_sha256"],edge["source_markdown_line"],edge["evidence_status"]))
                report["citation_edges"] += 1
            except (sqlite3.IntegrityError, KeyError, TypeError) as e:
                report["curation_warnings"].append({"edge": str(edge.get("from_paper_id")) + "→" + str(edge.get("to_paper_id")), "reason": type(e).__name__})

        for key, value in report.items():
            con.execute("INSERT INTO build_info VALUES (?,?)", (key, json.dumps(value, ensure_ascii=False)))
        con.commit()
        con.close()
        os.replace(temp, db)
    finally:
        if temp.exists():
            temp.unlink()
    return report


def connect(db: Path = DB) -> sqlite3.Connection:
    if not db.is_file():
        raise ValueError("卡片索引不存在，请先运行 card_store.py build。")
    con = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def figure_info(con, ident: str, vault: Path = VAULT) -> list[dict[str, Any]]:
    result = []
    for row in con.execute("SELECT image_name,vault_relpath,sha256 FROM figures WHERE card_id=? ORDER BY image_name", (ident,)):
        path = (vault / row["vault_relpath"]).resolve() if row["vault_relpath"] else None
        available = bool(path and path.is_relative_to(vault) and path.is_file())
        result.append({"name": row["image_name"], "vault_relpath": row["vault_relpath"], "available": available})
    return result


def paper_info(con, paper_id: str) -> dict[str, Any] | None:
    row = con.execute("SELECT * FROM bibliography WHERE id=?", (paper_id,)).fetchone() if paper_id else None
    return dict(row) if row else None


def get_card(ident: str, db: Path = DB, vault: Path = VAULT) -> dict[str, Any]:
    con = connect(db)
    try:
        row = con.execute("SELECT * FROM cards WHERE id=?", (ident.upper(),)).fetchone()
        if not row:
            raise ValueError("没有该知识卡；请先搜索并使用返回的卡片编号。")
        result = dict(row)
        path = (vault / result["vault_relpath"]).resolve()
        try:
            current = hashlib.sha256(path.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
            result["source_card_status"] = "unchanged" if current == result["card_sha256"] else "changed_rebuild_recommended"
        except (OSError, UnicodeError):
            result["source_card_status"] = "missing_but_index_contains_text"
        result["figures"] = figure_info(con, result["id"], vault)
        result["bibliography"] = paper_info(con, result["paper_id"])
        result.pop("source_mtime_ns")
        result.pop("source_size")
        return result
    finally:
        con.close()


def search(query: str, limit: int = 6, card_type: str | None = None, db: Path = DB) -> list[dict[str, Any]]:
    groups = concept_groups(query)
    if not groups:
        return []
    terms = sorted(set().union(*groups))
    match = " OR ".join('"' + t.replace('"', '""') + '"' for t in terms)
    con = connect(db)
    try:
        sql = """SELECT c.id,c.kind,c.title,c.vault_relpath,c.paper_id,c.paper_link_basis,c.status,c.body,b.authors AS bib_authors,
                        fts.title_terms,fts.body_terms,bm25(fts,3.0,1.0) AS rank
                 FROM fts JOIN cards c ON c.rowid=fts.rowid LEFT JOIN bibliography b ON b.id=c.paper_id WHERE fts MATCH ?"""
        params: list[Any] = [match]
        if card_type:
            sql += " AND c.kind=?"
            params.append(card_type)
        sql += " ORDER BY rank LIMIT 300"
        candidates = []
        author_names = re.findall(r"\b[A-Z][a-z]{1,}\b", query)
        for row in con.execute(sql, params):
            item = dict(row)
            title_tokens = set(item.pop("title_terms").split())
            body_tokens = set(item.pop("body_terms").split())
            authors = item.pop("bib_authors") or ""
            anchor_text = " ".join((item["title"], item["vault_relpath"], authors))
            item["author_anchor"] = sum(bool(re.search(r"\b" + re.escape(name) + r"\b", anchor_text, flags=re.I)) for name in author_names)
            item["matched_concepts"] = sum(bool(group & (title_tokens | body_tokens)) for group in groups)
            item["matched_title_concepts"] = sum(bool(group & title_tokens) for group in groups)
            item["query_concepts"] = len(groups)
            candidates.append(item)
        candidates.sort(key=lambda x: (-x["author_anchor"], -x["matched_concepts"], -x["matched_title_concepts"], x["rank"]))
        return candidates[:limit]
    finally:
        con.close()


def status(db: Path = DB) -> dict[str, Any]:
    con = connect(db)
    try:
        return {key: json.loads(value) for key, value in con.execute("SELECT key,value FROM build_info")}
    finally:
        con.close()


def figure_path(ident: str, image_name: str, db: Path = DB, vault: Path = VAULT) -> Path:
    con = connect(db)
    try:
        row = con.execute("SELECT vault_relpath,sha256 FROM figures WHERE card_id=? AND image_name=?", (ident.upper(), image_name)).fetchone()
    finally:
        con.close()
    if not row or not row["vault_relpath"]:
        raise ValueError("该卡片没有可用的此图片引用。")
    path = (vault / row["vault_relpath"]).resolve()
    if not path.is_relative_to(vault) or not path.is_file() or path.suffix.casefold() not in IMAGE_EXTS:
        raise ValueError("图片文件不存在或不在知识库目录。")
    if path.stat().st_size > 15 * 1024 * 1024:
        raise ValueError("图片超过 15 MiB，无法通过工具返回。")
    if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
        raise ValueError("图片已变化，请重建卡片索引后再读取。")
    return path


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    import argparse
    parser = argparse.ArgumentParser(description="Index the existing TI-ADC knowledge cards without reading PDFs")
    parser.add_argument("command", choices=("build", "status", "search", "read"))
    parser.add_argument("value", nargs="?", help="query for search, card ID for read")
    parser.add_argument("--limit", type=int, default=6)
    args = parser.parse_args()
    if args.command == "build":
        result = build()
    elif args.command == "status":
        result = status()
    elif args.command == "read":
        if not args.value:
            parser.error("read requires a card ID")
        result = get_card(args.value)
    else:
        if not args.value or not 1 <= args.limit <= 10:
            parser.error("search requires a query and --limit between 1 and 10")
        result = search(args.value, args.limit)
        for row in result:
            row["excerpt"] = row.pop("body")[:1200]
    print(json.dumps(result, ensure_ascii=False, indent=2))
