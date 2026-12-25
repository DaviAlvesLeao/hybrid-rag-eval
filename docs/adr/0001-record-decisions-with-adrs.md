# 0001 — Record decisions with ADRs

- **Status:** Accepted
- **Date:** 2026-12-22

## Context
This is a portfolio project. Anyone reading the repository (a recruiter, an interviewer, or me a few months from now) needs to understand **why** each piece exists, not just **what** was built.

## Decision
Every relevant technical decision becomes a short file in `docs/adr/`, following Michael Nygard's format: Context, Decision, Alternatives, Consequences.

## Alternatives considered
- **README only** — mixes "how to use it" with "why it was built this way" and grows too long.
- **GitHub Wiki** — lives outside the code's version control.

## Consequences
- Interviews get easier: each ADR is a ready answer to "why did you choose X?".
- Cost: one page of writing per decision.
