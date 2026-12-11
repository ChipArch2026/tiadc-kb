#!/usr/bin/env python3
"""tiadc — 标准库即可运行的命令行、只读 HTTP JSON 接口与 RAG 导出工具。

无需 GPU、向量模型或外网；只读本地 SQLite FTS5 索引。

    python app/tiadc.py status
    python app/tiadc.py router
    python app/tiadc.py search "时偏 自相关" --arch ti_sar --limit 5
    python app/tiadc.py card TH01
    python app/tiadc.py perf --arch pipeline_sar --min-sndr 50 --metric total_gsps
    python app/tiadc.py related TI007
    python app/tiadc.py serve --host 127.0.0.1 --port 8765
    python app/tiadc.py rebuild
    python app/tiadc.py export
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import sys
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import card_store  # noqa: E402
import fulltext_store  # noqa: E402
import kb_router  # noqa: E402
import research_store  # noqa: E402

ROOT = HERE.parent
EXPORT = ROOT / "export"
VERSION = "0.9.0-preview.1"

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # pragma: no cover
        pass


# ---------------------------------------------------------------- core calls
def do_status() -> dict[str, Any]:
    s = card_store.status()
    return {
        "version": VERSION,
        "cards": s.get("cards"),
        "card_counts": s.get("card_counts"),
        "bibliography_records": s.get("bibliography_records"),
        "performance_records": s.get("performance_records"),
        "citation_edges": s.get("citation_edges"),
        "errors": s.get("errors"),
        "fulltext_layer": fulltext_store.status(),
    }


def do_search(q: str, arch: str | None = None, venue: str | None = None, group: str | None = None,
              limit: int = 5, compact: bool = True) -> dict[str, Any]:
    return research_store.search_research(q, None, limit, 0, 3500, compact, venue, arch, group, False)


def do_card(cid: str, offset: int = 0, max_chars: int = 6000) -> dict[str, Any]:
    card = card_store.get_card(cid)
    body = card.pop("body")
    end = min(len(body), offset + max_chars)
    card.pop("figures", None)
    return {"id": card["id"], "type": card["kind"], "title": card["title"], "paper_id": card.get("paper_id"),
            "bibliography": card.get("bibliography"), "text": body[offset:end], "offset": offset,
            "next_offset": end if end < len(body) else None, "chars_total": len(body)}


def do_perf(arch=None, domain=None, evidence="measured", min_bits=None, metric="per_channel_gsps",
            include_partial=False, limit=10, min_sndr=None, max_power=None, process=None) -> dict[str, Any]:
    return research_store.query_performance(arch, domain, evidence, min_bits, metric, include_partial, limit,
                                            min_sndr, max_power, process)


def do_related(pid: str, direction: str = "outgoing", limit: int = 8) -> dict[str, Any]:
    return research_store.get_related(pid.upper(), direction, limit, 0)


# ---------------------------------------------------------------- printing
def _short(text: str, n: int) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text if len(text) <= n else text[: n - 1] + "…"


def print_search(res: dict[str, Any]) -> None:
    rows = res.get("results", [])
    print(f"命中 {len(rows)} 条（compact 模式，可用 card <ID> 读全文）")
    for r in rows:
        tag = " / ".join(x for x in (r.get("type"), r.get("arch_family"), r.get("venue_group")) if x)
        print(f"  [{r['card_id']}] {r.get('title', '')}  ({tag})")
        snip = r.get("snippet") or r.get("excerpt") or ""
        snip = re.sub(r"\[!\w+\]|[#>*`]|←[^·\n]*·?", " ", snip)
        snip = snip.replace(r.get("title", ""), " ", 1)
        snip = _short(snip, 80)
        if snip:
            print(f"      {snip}")


def print_perf(res: dict[str, Any]) -> None:
    rows = res.get("results", [])
    print(f"符合条件 {res.get('eligible_records', res.get('matching_records'))} 条，显示 {len(rows)} 条（已排除过期记录 {len(res.get('stale_records_excluded', []))} 条）")
    for r in rows:
        sm = r.get("system_measurement_examples") or []
        sndr = next((m for m in sm if m.get("metric") == "sndr"), None)
        sndr_s = f"SNDR {sndr['value']} dB" + (f" @ {sndr['input_frequency_ghz']} GHz" if sndr.get("input_frequency_ghz") else "") if sndr else "SNDR 未单列"
        pw = f"{r['power_mw']} mW" if r.get("power_mw") is not None else "功耗未单列"
        lanes = f"{r['logical_lanes']} 路" if r.get("logical_lanes") else "路数未知"
        vy = r['venue'] if str(r.get('year')) in str(r['venue']) else f"{r['venue']} {r['year']}"
        print(f"  [{r['paper_id']}] {vy}  {r['total_gsps']} GS/s · {lanes} · {r.get('nominal_bits') or '?'} b · {sndr_s} · {pw}")
        print(f"      口径：{_short(r.get('power_scope') or '', 70)}")


def print_card(res: dict[str, Any]) -> None:
    print(f"[{res['id']}] {res['title']}  （{res['type']}，共 {res['chars_total']} 字）")
    print("-" * 60)
    print(res["text"])
    if res.get("next_offset"):
        print(f"\n…… 未完，继续读：card {res['id']} --offset {res['next_offset']}")


# ---------------------------------------------------------------- HTTP
def openapi_spec(server_url: str = "http://127.0.0.1:8765") -> dict[str, Any]:
    def p(name, desc, required=False, typ="string"):
        return {"name": name, "in": "query", "required": required, "description": desc, "schema": {"type": typ}}

    ok = {"200": {"description": "JSON", "content": {"application/json": {"schema": {"type": "object"}}}}}
    return {
        "openapi": "3.0.1",
        "info": {"title": "TI-ADC Knowledge Base (tiadc-kb)", "version": VERSION,
                 "description": "只读本地知识库。先调 getRouter，再 readCard('TH01'..'TH06')，再 searchCards / queryPerformance，最后按编号 readCard。"},
        "servers": [{"url": server_url}],
        "paths": {
            "/router": {"get": {"operationId": "getRouter", "summary": "L0 路由：该读哪张综合卡、可用过滤参数", "responses": ok}},
            "/search": {"get": {"operationId": "searchCards", "summary": "按关键词与分类检索知识卡（compact）", "parameters": [
                p("q", "中英文检索词，如 时偏 自相关", True), p("arch_family", "ti_sar / ti_pipeline_sar / ti_pipeline / time_domain_adc / single_channel_building_block / calibration_theory_review"),
                p("venue", "JSSC / ISSCC / A-SSCC / CICC / VLSI_ESSCIRC / TCAS_TMTT_OJSSCS"), p("research_group", "课题组子串，如 张明磊、孙楠、朱樟明、伯克利"),
                p("limit", "1-10", typ="integer")], "responses": ok}},
            "/card/{card_id}": {"get": {"operationId": "readCard", "summary": "按编号读卡：TH01..TH06 / TB01..TB16 / ST001.. / TI001.. / S001..", "parameters": [
                {"name": "card_id", "in": "path", "required": True, "schema": {"type": "string"}},
                p("offset", "字符偏移", typ="integer"), p("max_chars", "最多返回字符数（默认 6000）", typ="integer")], "responses": ok}},
            "/performance": {"get": {"operationId": "queryPerformance", "summary": "查整机实测性能记录（保留通道与功耗口径）", "parameters": [
                p("architecture", "pipeline / pipeline_sar / pipeline_sar_hybrid / sar / sar_tdc / other_adc"), p("signal_domain", "voltage / time / voltage_time"),
                p("evidence_kind", "measured / simulation_only / unconfirmed / all"), p("min_sndr_db", "最低 SNDR", typ="number"),
                p("max_power_mw", "最高功耗 mW", typ="number"), p("process_nm", "工艺节点 nm", typ="integer"),
                p("metric", "per_channel_gsps / total_gsps"), p("limit", "1-20", typ="integer")], "responses": ok}},
            "/related/{paper_id}": {"get": {"operationId": "relatedPapers", "summary": "一跳引用关系", "parameters": [
                {"name": "paper_id", "in": "path", "required": True, "schema": {"type": "string"}}, p("direction", "outgoing / incoming")], "responses": ok}},
            "/status": {"get": {"operationId": "status", "summary": "索引统计", "responses": ok}},
        },
    }


class Handler(BaseHTTPRequestHandler):
    server_version = "tiadc-kb/" + VERSION

    def _send(self, code: int, payload: Any) -> None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):  # quieter log
        sys.stderr.write("[tiadc] " + (fmt % args) + "\n")

    def do_GET(self):  # noqa: N802
        url = urlparse(self.path)
        q = {k: v[-1] for k, v in parse_qs(url.query).items()}
        path = unquote(url.path).rstrip("/") or "/"

        def num(name, typ=float):
            return typ(q[name]) if q.get(name) not in (None, "") else None

        try:
            if path in ("/", "/router"):
                return self._send(200, kb_router.router())
            if path == "/status":
                return self._send(200, do_status())
            if path == "/openapi.json":
                host = self.headers.get("Host") or "127.0.0.1:8765"
                return self._send(200, openapi_spec(f"http://{host}"))
            if path == "/search":
                return self._send(200, do_search(q.get("q", ""), q.get("arch_family") or None, q.get("venue") or None,
                                                 q.get("research_group") or None, int(q.get("limit") or 5)))
            if path.startswith("/card/"):
                return self._send(200, do_card(path.split("/", 2)[2], int(q.get("offset") or 0), int(q.get("max_chars") or 6000)))
            if path == "/performance":
                return self._send(200, do_perf(q.get("architecture") or None, q.get("signal_domain") or None,
                                               q.get("evidence_kind") or "measured", num("min_nominal_bits", int),
                                               q.get("metric") or "per_channel_gsps", q.get("include_partial") in ("1", "true"),
                                               int(q.get("limit") or 10), num("min_sndr_db"), num("max_power_mw"), num("process_nm", int)))
            if path.startswith("/related/"):
                return self._send(200, do_related(path.split("/", 2)[2], q.get("direction") or "outgoing"))
            return self._send(404, {"error": "unknown endpoint", "see": "/openapi.json"})
        except (ValueError, KeyError) as exc:
            return self._send(400, {"error": str(exc)})


def serve(host: str, port: int) -> None:
    httpd = ThreadingHTTPServer((host, port), Handler)
    print(f"tiadc-kb HTTP 只读接口已启动：http://{host}:{port}/router  （OpenAPI: /openapi.json，Ctrl+C 退出）")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass


# ---------------------------------------------------------------- export
LAYER = {"topic": "L1", "paper_card": "L2", "structure_card": "L2", "thesis_card": "L2", "navigation": "NAV"}
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\\?\|([^\]]*))?\]\]")


def _plain(text: str) -> str:
    return WIKILINK.sub(lambda m: (m.group(2) or m.group(1)).strip(), text)


def _safe(name: str) -> str:
    return re.sub(r'[\\/:*?"<>|\s]+', "_", name).strip("_")[:80]


def _chunks(body: str, max_chars: int = 1500) -> list[tuple[str, str]]:
    sections, head, buf = [], "", []
    for line in body.splitlines():
        if re.match(r"^#{1,3} ", line):
            if buf:
                sections.append((head, "\n".join(buf).strip()))
            head, buf = line.lstrip("# ").strip(), [line]
        else:
            buf.append(line)
    if buf:
        sections.append((head, "\n".join(buf).strip()))
    out = []
    for h, txt in sections:
        if not txt:
            continue
        while len(txt) > max_chars:
            cut = txt.rfind("\n", 0, max_chars)
            cut = cut if cut > max_chars // 2 else max_chars
            out.append((h, txt[:cut].strip()))
            txt = txt[cut:].strip()
        if txt:
            out.append((h, txt))
    return out


def do_export(out: Path = EXPORT) -> dict[str, Any]:
    tax = research_store._load_taxonomy()
    md_dir, tb_dir = out / "markdown", out / "tables"
    for d in (md_dir, tb_dir):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True, exist_ok=True)
    n_md = n_chunks = 0
    l1_titles: list[tuple[str, str]] = []
    with closing(card_store.connect()) as con, (out / "rag_chunks.jsonl").open("w", encoding="utf-8") as jf:
        rows = con.execute("SELECT id, kind, title, paper_id, vault_relpath, body FROM cards ORDER BY kind, id").fetchall()
        for r in rows:
            meta = tax.get(r["id"], {})
            layer = LAYER.get(r["kind"], "L2")
            if r["kind"] in ("topic", "thesis_card") and re.fullmatch(r"T[HB]\d+", r["id"]):
                l1_titles.append((r["id"], r["title"]))
            body = _plain(r["body"])
            fm = {"card_id": r["id"], "layer": layer, "card_type": r["kind"], "title": r["title"],
                  "paper_id": r["paper_id"] or "", "arch_family": meta.get("arch_family", ""),
                  "signal_domain": meta.get("signal_domain", ""), "venue_group": meta.get("venue_group", ""),
                  "research_group": meta.get("research_group", ""), "calib_mode": meta.get("calib_mode", ""),
                  "primary_category": meta.get("primary_category", ""), "source": "tiadc-kb " + VERSION}
            yaml = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items())
            (md_dir / f"{layer}_{_safe(r['id'])}_{_safe(r['title'])}.md").write_text(f"---\n{yaml}\n---\n\n{body}\n", encoding="utf-8")
            n_md += 1
            if layer == "NAV":
                continue
            for i, (head, txt) in enumerate(_chunks(body)):
                rec = {"id": f"{r['id']}#{i:02d}", **{k: fm[k] for k in ("card_id", "layer", "card_type", "title", "paper_id", "arch_family", "signal_domain", "venue_group", "research_group")},
                       "section": head, "text": f"[{r['id']}] {r['title']} > {head}\n{txt}"}
                jf.write(json.dumps(rec, ensure_ascii=False) + "\n")
                n_chunks += 1
    # tables
    shutil.copy2(card_store.CATALOG, tb_dir / "papers.csv")
    with (tb_dir / "card_taxonomy.csv").open("w", encoding="utf-8-sig", newline="") as f:
        cols = ["card_id", "paper_id", "kind", "relpath", "venue_group", "arch_family", "signal_domain", "primary_category", "calib_mode", "research_group", "circuit_modules", "mismatch_focus"]
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for m in tax.values():
            w.writerow({**m, "circuit_modules": ";".join(m.get("circuit_modules") or []), "mismatch_focus": ";".join(m.get("mismatch_focus") or [])})
    perf = json.loads(card_store.CURATED_PERFORMANCE.read_text(encoding="utf-8"))["records"]
    with (tb_dir / "performance_records.csv").open("w", encoding="utf-8-sig", newline="") as f:
        cols = ["record_id", "paper_id", "card_id", "paper_title", "year", "venue", "doi", "architecture", "domain", "process_nm", "total_gsps", "logical_lanes", "per_channel_gsps", "nominal_bits", "sndr_db", "sndr_fin_ghz", "sfdr_db", "power_mw", "power_scope", "channel_scope", "evidence_kind"]
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for rec in perf:
            sm = rec.get("system_measurements") or []
            sndr = next((m for m in sm if m.get("metric") == "sndr"), {})
            sfdr = next((m for m in sm if m.get("metric") == "sfdr"), {})
            w.writerow({**rec, "sndr_db": sndr.get("value"), "sndr_fin_ghz": sndr.get("input_frequency_ghz"), "sfdr_db": sfdr.get("value")})
    (out / "llms.txt").write_text(kb_router.render_llms_txt(sorted(l1_titles)), encoding="utf-8")
    (out / "openapi.json").write_text(json.dumps(openapi_spec(), ensure_ascii=False, indent=2), encoding="utf-8")
    return {"markdown_files": n_md, "rag_chunks": n_chunks, "performance_rows": len(perf), "out": str(out)}


# ---------------------------------------------------------------- main
def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="tiadc", description="TI-ADC 离线知识库命令行（标准库，无需联网）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    sub.add_parser("router")
    s = sub.add_parser("search"); s.add_argument("query"); s.add_argument("--arch"); s.add_argument("--venue"); s.add_argument("--group"); s.add_argument("--limit", type=int, default=5); s.add_argument("--full", action="store_true", help="返回完整片段而不是 compact")
    c = sub.add_parser("card"); c.add_argument("card_id"); c.add_argument("--offset", type=int, default=0); c.add_argument("--max-chars", type=int, default=6000)
    p = sub.add_parser("perf"); p.add_argument("--arch"); p.add_argument("--domain"); p.add_argument("--evidence", default="measured"); p.add_argument("--min-bits", type=int); p.add_argument("--metric", default="per_channel_gsps"); p.add_argument("--include-partial", action="store_true"); p.add_argument("--limit", type=int, default=10); p.add_argument("--min-sndr", type=float); p.add_argument("--max-power", type=float); p.add_argument("--process", type=int)
    r = sub.add_parser("related"); r.add_argument("paper_id"); r.add_argument("--direction", default="outgoing")
    v = sub.add_parser("serve"); v.add_argument("--host", default="127.0.0.1"); v.add_argument("--port", type=int, default=8765)
    sub.add_parser("rebuild")
    sub.add_parser("export")
    for sp in sub.choices.values():
        sp.add_argument("--json", action="store_true", help="输出原始 JSON")
    a = ap.parse_args(argv)
    dump = lambda x: print(json.dumps(x, ensure_ascii=False, indent=2))  # noqa: E731
    try:
        if a.cmd == "status":
            dump(do_status())
        elif a.cmd == "router":
            dump(kb_router.router()) if a.json else print(kb_router.render_llms_txt())
        elif a.cmd == "search":
            res = do_search(a.query, a.arch, a.venue, a.group, a.limit, not a.full)
            dump(res) if a.json else print_search(res)
        elif a.cmd == "card":
            res = do_card(a.card_id, a.offset, a.max_chars)
            dump(res) if a.json else print_card(res)
        elif a.cmd == "perf":
            res = do_perf(a.arch, a.domain, a.evidence, a.min_bits, a.metric, a.include_partial, a.limit, a.min_sndr, a.max_power, a.process)
            dump(res) if a.json else print_perf(res)
        elif a.cmd == "related":
            dump(do_related(a.paper_id, a.direction))
        elif a.cmd == "serve":
            serve(a.host, a.port)
        elif a.cmd == "rebuild":
            rep = card_store.build()
            dump({k: rep[k] for k in ("cards", "card_counts", "bibliography_records", "performance_records", "performance_skipped", "citation_edges", "errors", "link_warnings", "curation_warnings")})
        elif a.cmd == "export":
            dump(do_export())
    except ValueError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
