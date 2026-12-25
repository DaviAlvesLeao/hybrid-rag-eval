# 0011 — Metodologia de avaliação

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
Sem medir, não dá para afirmar que o modo híbrido é melhor. É a avaliação que diferencia este projeto de um tutorial.

## Decisão
**Dataset** (`eval/dataset.jsonl`): 50 a 100 perguntas escritas à mão, cada uma com a resposta esperada e os trechos relevantes identificados por **(arquivo, página)**. Assim o gabarito não depende do chunking, e dá para mudar o tamanho do chunk sem refazer o dataset.

**Métricas de busca**, para os 4 modos (`bm25`, `vector`, `hybrid`, `hybrid_rerank`):
- **Recall@k**: fração das páginas relevantes que aparecem no top-k.
- **MRR**: média de 1/posição do primeiro resultado relevante.
- **Latência p50**.

**Métrica de geração** (opcional, `--judge`): **faithfulness** por LLM-as-judge, uma nota de 0 a 1 que diz se as afirmações da resposta estão sustentadas pelo contexto.

A saída vai para `results/eval_results.md` (a tabela do README) e `results/eval_details.jsonl` (por pergunta, para análise de erros).

## Alternativas consideradas
- **RAGAS** — completo, mas pesado e muda de API com frequência; métricas próprias são poucas linhas e fáceis de explicar. Pode ser adicionado depois para comparação.
- **Gerar o dataset por LLM** — rápido, mas enviesado a favor da busca vetorial. Perguntas humanas (inclusive com siglas e números) são mais honestas.

## Consequências
- Escrever o dataset dá trabalho (algumas horas) e é a parte mais valiosa do projeto.
- O LLM-as-judge com modelo pequeno é ruidoso: para números finais, use um modelo maior como juiz.
