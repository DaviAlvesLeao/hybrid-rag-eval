# 0003 — Ingestão por página e chunking por janela de palavras

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
Precisamos transformar PDF, DOCX, TXT e MD em trechos pequenos o bastante para a busca ser precisa e grandes o bastante para ter sentido. As respostas precisam citar **arquivo e página**.

## Decisão
- `loaders.py` lê o arquivo **página a página** (PDF via `pypdf`; DOCX/TXT/MD sem página).
- `chunking.py` normaliza o texto (junta hifenização, colapsa espaços) e corta em janelas de **220 palavras com 40 de sobreposição** (configurável em `.env`).
- Um chunk nunca atravessa páginas, para a citação de página ser exata.
- O ID do chunk é determinístico: `sha1(arquivo)[:12]-página-índice`. Reindexar o mesmo arquivo sobrescreve em vez de duplicar.

## Alternativas consideradas
- **Chunking por tokens do tokenizer** — mais preciso, mas acopla ao modelo; palavras são boa aproximação (~1,3 token por palavra em português).
- **Chunking semântico (por similaridade entre frases)** — melhor em teoria; fica como experimento futuro, comparável pela própria avaliação (ADR 0011).
- **Chunks atravessando páginas** — perde a citação exata.

## Consequências
- PDFs escaneados (imagem) não têm texto; seria preciso OCR (fora do escopo).
- O tamanho do chunk é um hiperparâmetro: teste 150/220/400 e compare no `rag eval`.
