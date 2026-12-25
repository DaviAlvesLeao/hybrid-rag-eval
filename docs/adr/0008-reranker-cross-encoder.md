# 0008 — Reranking with a cross-encoder

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
Embeddings (bi-encoders) encode the question and the chunk separately: fast, but imprecise. A cross-encoder reads both together and gives a much better relevance score, but it is too expensive to run over the whole corpus.

## Decision
A two-stage pipeline: hybrid search returns up to 30 candidates, then the `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` cross-encoder (multilingual, trained on mMARCO) reorders them and returns the top-k.

## Alternatives considered
- **No reranking** — this is the evaluation's `hybrid` mode, used to measure the gain.
- **LLM reranking** — slower and more expensive; a possible future experiment.
- **bge-reranker-v2-m3** — better quality, heavier on CPU.

## Consequences
- Adds latency (hundreds of ms on CPU for 30 pairs). The evaluation table shows the latency cost next to the quality gain.
