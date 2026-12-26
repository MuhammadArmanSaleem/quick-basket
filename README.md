# QuickBasket Support Copilot

A terminal support assistant for a fictional Karachi grocery store. It looks up supplied orders and products, checks refunds against fixed Python rules, creates tickets, and records masked JSONL audit events. Refund execution pauses for a staff decision.

## Status

- [x] Project setup with Python 3.12, uv, LangChain 1.x, a scripted fake model and pytest
- [x] Feature 1: store tools and privacy (R1–R18)
- [x] Feature 2: five-tool support agent, per-chat memory and logs (R24–R29, L1–L8)
- [x] Feature 3: guardrails and eval runner (G1–G12), with real-model targets met

The Phase 2 uses Pinecone for the help-center vector index; configure Pinecone in `.env` before rebuilding.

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

## Phase 2 — Customer Assistant

The customer app uses the same fictional store fixtures and adds a help centre index, session-scoped customer chat, durable SQLite refund/ticket handling, and staff actions. Phase 1 staff chat remains available. This is a training prototype; it does not transfer real money or handle real customer information.

### Setup and run

```bash
uv sync --locked
cp .env.example .env
# Set your own GOOGLE_API_KEY, MODEL, EMBEDDING_MODEL and optional QDRANT_URL / QDRANT_API_KEY in .env.
uv run python -m copilot.config
uv run python -m copilot.config rag
uv run python -m copilot.cli rebuild-index
uv run uvicorn copilot.api:create_app --factory --reload
```

Open `http://localhost:8000` for the customer website or `http://localhost:8000/docs` for the API. Use fictional customer C-101 and the final four digits in the supplied `data/customers.json` (never use a real phone number). Qdrant defaults to the local persistent folder; set the URL and key for the required cloud index. Keep the backend running for the chat. The SQLite file is local and ignored by Git; do not commit secrets, logs or database files.

For staff, in a separate terminal with the same `.env`:

```bash
uv run python -m copilot.cli staff tickets
uv run python -m copilot.cli staff ticket T-0001
uv run python -m copilot.cli staff reply T-0001 'We are reviewing your request.'
uv run python -m copilot.cli staff status T-0001 resolved
uv run python -m copilot.cli staff approve T-0001
uv run python -m copilot.cli staff reject T-0001 'Reason for rejection'
```

Only use approve/reject on an actual **open refund-review ticket** in the fictional test database. The backend rechecks refund rules before recording a simulated refund. Customer chat cannot approve tickets or alter ticket status.

### Phase 2 verification

- `uv run pytest -q` — 123 offline tests passed in the continuation workspace, including the 61 Phase 1 regression tests.
- `uv run python -m compileall -q copilot evals` and `node --check web/app.js` passed.
- Static UI and local health HTTP check passed. Interactive mobile/browser test remains pending: the available Chromium executable was missing its binary and a Playwright download was blocked.
- Live embedding/Qdrant and model results remain pending, requiring your private configured providers. Run `uv run python -m evals.run_phase2` after rebuilding the index, then inspect `evals/results_phase2.md`. Interrupted runs preserve completed cases; resume with unchanged inputs or use `--fresh` after rebuilding/changing the index. Do not report a score until the complete run is measured and reviewed. The runner uses isolated temporary SQLite records and a separate audit file.
- Bonus follows verified and merged Features 4–8; it is not claimed complete here.

See `specs/00-phase2-whole-app/tasks.md` and per-feature requirements for status.
