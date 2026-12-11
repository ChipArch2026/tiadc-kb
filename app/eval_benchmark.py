#!/usr/bin/env python3
"""Frozen 40-question retrieval benchmark (Recall@6), stdlib only.

    python app/eval_benchmark.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import research_store  # noqa: E402

QA = HERE.parent / "review" / "frozen_qa_40.json"


def main() -> None:
    qa = json.loads(QA.read_text(encoding="utf-8"))
    hits, total, misses = 0, 0, []
    for item in qa:
        exp_c = set(item.get("expected_card_ids") or [])
        exp_p = set(item.get("expected_paper_ids") or [])
        if not exp_c and not exp_p:
            continue
        total += 1
        q = item.get("search_hint") or item["question"]
        res = research_store.search_research(q, None, 6, 0, 3500, True, None, None, None, False)
        got_c = {r["card_id"] for r in res.get("results", [])}
        got_p = {r.get("paper_id") for r in res.get("results", []) if r.get("paper_id")}
        if (exp_c & got_c) or (exp_p & got_p):
            hits += 1
        else:
            misses.append(item["qid"])
    print(json.dumps({"benchmark": "frozen_qa_40", "evaluable": total, "hits": hits,
                      "recall_at_6": round(hits / total, 3) if total else None, "misses": misses}, ensure_ascii=False))


if __name__ == "__main__":
    main()
