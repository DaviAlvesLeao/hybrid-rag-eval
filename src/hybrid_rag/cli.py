from pathlib import Path

import typer

app = typer.Typer(help="hybrid-rag-eval CLI")


@app.command()
def ingest(folder: Path = typer.Argument(Path("data/raw"))):
    """Index every PDF/DOCX/TXT/MD file in the folder into Solr and Qdrant."""
    from hybrid_rag.ingestion.pipeline import ingest_dir
    from hybrid_rag.tracing import setup_tracing

    setup_tracing("hybrid-rag-cli")
    for name, n in ingest_dir(folder).items():
        typer.echo(f"{name}: {n} chunks")


@app.command()
def reset():
    """Delete the indexes (Solr and Qdrant)."""
    from hybrid_rag.retrieval import bm25_solr, vector_qdrant

    bm25_solr.clear()
    vector_qdrant.clear()
    typer.echo("Indexes deleted.")


@app.command()
def ask(question: str, mode: str = "hybrid_rerank"):
    from hybrid_rag.generation.llm import answer
    from hybrid_rag.retrieval.hybrid import Mode, retrieve

    r = answer(question, retrieve(question, Mode(mode)))
    typer.echo(r["answer"])


@app.command("eval")
def run_eval(dataset: Path = Path("eval/dataset.jsonl"), judge: bool = False, k: int = 5):
    """Compare the 4 search modes and generate results/eval_results.md."""
    from hybrid_rag.evaluation.run_eval import main

    main(dataset, judge=judge, k=k)


if __name__ == "__main__":
    app()
