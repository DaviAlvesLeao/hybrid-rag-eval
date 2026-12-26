"""Run the evaluation for the 4 modes and write the comparison table."""
import json
import time
from dataclasses import asdict
from pathlib import Path

from hybrid_rag.evaluation.metrics import mean, recall_at_k, reciprocal_rank


def load_dataset(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()]


def main(dataset: Path, judge: bool = False, k: int = 5, out: Path = Path("results")) -> None:
    from hybrid_rag.retrieval.hybrid import Mode, retrieve

    items = load_dataset(dataset)
    out.mkdir(exist_ok=True)
    rows, details = [], []
    for mode in Mode:
        recalls, rrs, lat, faith = [], [], [], []
        for it in items:
            t0 = time.perf_counter()
            hits = [asdict(h) for h in retrieve(it["question"], mode, k)]
            lat.append((time.perf_counter() - t0) * 1000)
            recalls.append(recall_at_k(hits, it["relevant"], k))
            rrs.append(reciprocal_rank(hits, it["relevant"]))
            rec = {"mode": mode.value, "id": it["id"], "recall": recalls[-1], "rr": rrs[-1]}
            if judge:
                from hybrid_rag.evaluation.judge import faithfulness
                from hybrid_rag.generation.llm import answer
                from hybrid_rag.generation.prompts import format_context
                from hybrid_rag.models import Hit

                objs = [Hit(**h) for h in hits]
                ans = answer(it["question"], objs)["answer"]
                faith.append(faithfulness(it["question"], ans, format_context(objs)))
                rec.update(answer=ans, faithfulness=faith[-1])
            details.append(rec)
        rows.append((mode.value, mean(recalls), mean(rrs), mean(faith) if judge else None,
                     sorted(lat)[len(lat) // 2] if lat else 0))
        print(f"{mode.value:14s} recall@{k}={rows[-1][1]:.3f} MRR={rows[-1][2]:.3f}")

    header = f"| Mode | Recall@{k} | MRR | Faithfulness | p50 latency (ms) |\n|---|---|---|---|---|\n"
    body = "".join(f"| {m} | {r:.3f} | {mrr:.3f} | {'-' if f is None else f'{f:.3f}'} | {lat_ms:.0f} |\n"
                   for m, r, mrr, f, lat_ms in rows)
    (out / "eval_results.md").write_text(
        f"# Results ({len(items)} questions)\n\n" + header + body, encoding="utf-8")
    (out / "eval_details.jsonl").write_text(
        "\n".join(json.dumps(d, ensure_ascii=False) for d in details), encoding="utf-8")
    print(f"Table saved to {out / 'eval_results.md'}")
