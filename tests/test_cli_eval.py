import json

from typer.testing import CliRunner

from hybrid_rag.cli import app
from hybrid_rag.models import Hit
from hybrid_rag.retrieval import hybrid


def test_eval_command_writes_results_table(tmp_path, monkeypatch):
    dataset = tmp_path / "dataset.jsonl"
    dataset.write_text(json.dumps({"id": "q1", "question": "q?", "answer": "a",
                                   "relevant": [{"source": "a.pdf", "page": 1}]}), encoding="utf-8")
    monkeypatch.setattr(hybrid, "retrieve", lambda *_: [Hit("1", "text", "a.pdf", 1, 1.0)])
    monkeypatch.chdir(tmp_path)

    result = CliRunner().invoke(app, ["eval", "--dataset", str(dataset)])

    assert result.exit_code == 0, result.exception
    table = (tmp_path / "results" / "eval_results.md").read_text(encoding="utf-8")
    for mode in hybrid.Mode:
        assert f"| {mode.value} | 1.000 | 1.000 |" in table
