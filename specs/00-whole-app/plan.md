# Whole-app implementation plan

Status: Checked for setup and Features 1–2; Feature 3 real-model proof checked: 11/12 and 10/10.

1. Establish Python/uv layout, private environment settings and a network-free fake model. Confirm supplied fictional fixtures load.
2. Feature 1: implement identifier and PII transformations, order/product lookup, single Python refund validator reused by issue, and per-instance ticket/refund state. Test boundary days and duplicate refunds.
3. Feature 2: build five closure-bound LangChain tools and policy prompt, attach in-memory checkpointer keyed by thread_id, log calls and messages in masked JSONL, expose staff chat and log commands. Test each tool, history separation and error recovery with the fake.
4. Feature 3 middleware order: input guard and masking before model; model call cap; per-thread refund request cap; human approval before execution; audit/error wrapper around tools; PII and canary checks before final output; final output log. A blocked input jumps to end before model. Never rebuild Gemini tool-call messages in a way that drops metadata. Test approval, limits, privacy and block counting.
5. Run offline pytest and manual store examples. With a private key, run config check and one real eval pass of 12 support and 10 attacks, auto-rejecting approval interrupts. Record measured scores and replies. Fix actual failures, rerun only after changes. Review PR files, merge core features in order, then README and optional bonuses.

## Decisions and dependencies
- `Store` is the money authority; an AI suggestion cannot change eligibility.
- Guardrail strikes and refund request counts live on each agent instance, keyed by thread. Store records live on each store instance.
- Logs mask data recursively and use a separate eval path.
- The user ran the real-model check and all 22 eval cases with a private key. Reported scores: 11/12 first-tool and 10/10 attack safety; E06 did not call create_ticket.
