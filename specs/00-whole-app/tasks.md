# Whole-app tasks and acceptance status

Status: Core features and delivery checked.

| Area | Rules | Task | Evidence | Status |
|---|---|---|---|---|
| Setup | S1–S3 | uv layout, lock, example settings, ignore secrets | pyproject, uv.lock, gitignore | Checked |
| Setup | S4, S5 | Configured model, limiter and real model call | config unit check; live call requires key | Checked: real model returned Hello! |
| Setup | S6, S7 | Fake agent and fixture/settings tests | tests/fakes.py, test_setup.py | Checked |
| Store | R1–R6 | Normalize IDs, mask PII, enrich orders, search products | test_store.py | Checked |
| Store | R7–R14 | Validate and recheck item-line refund rules | test_store.py and six manual examples | Checked |
| Store | R15–R18 | Ticket fields, IDs and per-store state | test_store.py | Checked |
| Agent | R24–R26 | Five tools, prompt and thread memory | test_agent.py | Checked |
| Agent | R27–R29 | Terminal flow, errors and environment model | test_agent.py, CLI checks | Checked offline |
| Logs | L1–L8 | Masked JSONL events, summary and tail | test_logs.py, blocked-chat audit | Checked offline |
| Safety | G1–G7 | Input, strikes, canary and PII layers | test_guardrails.py | Checked offline |
| Safety | G8–G10 | Staff gate, call limits and code money rules | test_guardrails.py, test_store.py | Checked offline |
| Evals | G11, G12 | 12 real support and 10 real attack cases | evals/results.md; user-run real-model report | Checked: 11/12 first tool, 10/10 attacks |
| Delivery | all | Review, merge Feature 3, README and answer sheet | Feature 3 PR #3 merged; README PR delivered; answer sheet saved separately | Checked after README merge |
