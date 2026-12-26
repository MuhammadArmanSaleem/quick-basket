# Phase 2 whole-app specification

The existing staff copilot stays intact. The customer experience adds a sourced help assistant, authenticated fictional-customer sessions, small deterministic refunds and staff-handled tickets, persistent state, and a responsive web UI. Follow `CLIENT-BRIEF-PHASE-2.md` and `TECH-REQUIREMENTS-PHASE-2.md` as the contract. No real customer records, payments or frontend credentials.

- **04-knowledge-base** (K1–K8; P1–P7): Load supplied help pages, split at headings into bounded overlapping chunks, build a dimension-correct Qdrant index, return ranked sources and safe failures.
- **05-customer-agent** (A1–A12): Customer-specific session token, eight context-scoped tools, sourced policy answers, isolated chat memory, protected API and masked logs.
- **06-tickets** (T1–T13; X2–X4): Persistent tickets/refunds, deterministic deduplication and status rules, staff CLI, triage and threshold refunds.
- **07-web-chat** (W1–W8): Mobile customer web chat, sources, tickets, staff handover, new chat and logout.
- **08-guardrails-evals** (G1–G18; E1–E3): Preserve controls; isolate customer data, rate-limit login and chat, cap refunds, grounded RAG and full phase 2 evals.
