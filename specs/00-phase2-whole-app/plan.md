# Phase 2 implementation plan

Commit this plan before follow-up work. Prior foundation commits exist on the original implementation branch; do not misrepresent that history. Work through features 4–8 in order, with bonus only after core acceptance. Keep offline and real-provider verification distinct.

## 04-knowledge-base
Validate setup offline with fake embeddings and in-memory Qdrant. Record live cloud indexing separately.

## 05-customer-agent
Use dependency injection for model, store, desk, search and customers; inspect tool results for current-turn sources and ticket.

## 06-tickets
SQLite transactional writes; revalidate each refund at approval; mask notes; never expose staff internals.

## 07-web-chat
Serve same-origin static UI from FastAPI; no keys, safe text rendering and fetch errors.

## 08-guardrails-evals
Reuse guardrails, enforce policy in code, isolate fixtures/logs, evaluate real providers only with credentials.

