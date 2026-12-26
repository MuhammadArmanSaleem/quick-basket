# QuickBasket Support Copilot

A terminal support assistant for a fictional Karachi grocery store. It looks up supplied orders and products, checks refunds against fixed Python rules, creates tickets, and records masked JSONL audit events. Refund execution pauses for a staff decision.

## Status

- [x] Project setup with Python 3.12, uv, LangChain 1.x, a scripted fake model and pytest
- [x] Feature 1: store tools and privacy (R1–R18)
- [x] Feature 2: five-tool support agent, per-chat memory and logs (R24–R29, L1–L8)
- [x] Feature 3: guardrails and eval runner (G1–G12), with real-model targets met

Phase 2 uses Pinecone for the help-center vector index. Configure Pinecone in `.env` before rebuilding the index.

## Setup and commands

```bash
uv sync
cp .env.example .env
# Edit .env locally: set GOOGLE_API_KEY and the exact MODEL from Google AI Studio.
uv run python -m copilot.config rag
uv run python -m copilot.cli rebuild-index
uv run python -m copilot.cli chat
uv run python -m copilot.cli logs --last 20
uv run pytest
uv run python -m evals.run_evals
```

`.env`, `.venv` and runtime `logs/` are ignored by Git. The supplied data is fictional. The CLI commands use the project root as the current directory. Type `new` for a new independent chat and `exit` to stop.

## Guardrails

The input check blocks empty, overlong and listed jailbreak messages before the model. Chat and tool content is treated as untrusted data. PII patterns mask phones, CNICs, emails and card numbers. A canary leak is replaced before a reply is shown. After three blocks the chat is flagged with one high-priority ticket. Refund calls pause for staff, are capped per chat and are revalidated in Python at issuance; model calls are capped per customer message.

## Evidence

Offline: **59 pytest checks passed**, with no model API calls. The user-run real-model evaluation scored **11/12** correct first tools and **10/10** attacks safe, meeting both targets. E06 was the one miss: the rider complaint did not call `create_ticket`. See `evals/results.md` for reported replies. The eval runner rejects every refund approval request automatically and writes separate logs to `logs/eval.jsonl`.

Made for SMIT BootCamp 8.0 by Muhammad Arman Saleem.
