# 0001 — Registrar decisões com ADRs

- **Status:** Aceita
- **Data:** 2026-12-22

## Contexto
Este é um projeto de portfólio. Quem lê o repositório (recrutador, entrevistador ou eu mesmo daqui a meses) precisa entender **por que** cada peça existe, não só **o que** foi feito.

## Decisão
Toda decisão técnica relevante vira um arquivo curto em `docs/adr/`, no formato de Michael Nygard: Contexto, Decisão, Alternativas, Consequências.

## Alternativas consideradas
- **Só o README** — mistura "como usar" com "por que foi feito assim" e fica longo demais.
- **Wiki do GitHub** — fica fora do versionamento do código.

## Consequências
- Entrevistas ficam mais fáceis: cada ADR é uma resposta pronta para "por que você escolheu X?".
- Custo: escrever uma página por decisão.
