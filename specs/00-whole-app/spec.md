# QuickBasket Support Copilot — whole-app specification

Status: Checked for setup, Feature 1 and Feature 2; Feature 3 implementation checked offline; real-model acceptance pending.
Date: 2026-12-17. Store date: 2026-12-21.

## Goal and users
A Karachi grocery store needs a staff-operated support copilot for fictional orders. It must ground order answers in store tools, follow the exact refund policy, hide personal data, audit actions and require staff authorization before money moves.

## Setup (S1–S8)
S1–S3: Python 3.12/3.13, uv lockfile, top-level copilot/tests/evals/data/specs/logs layout, `.env` private and `.env.example` public. S4–S5: configured Google model with retries and RPM limit; one real check prints a reply. S6–S7: offline fake supports create_agent tools and structured output; tests verify 25 orders, 20 products and environment settings. S8 GitHub CI is optional.

## Feature 1: Store and privacy (R1–R18)
R1: Accept QB plus exactly four digits with optional leading # and separator; normalize to QB-1001. R2–R4: Return order facts and enriched item lines, mask phones and customer notes; unknown order is absent. R5: Replace supported phone, CNIC, email and 16-digit card formats with the exact labels, preserving other text. R6: Search SKU/name case-insensitively, max five, empty returns none. R7–R8: Only delivered orders and SKUs in the order. R9: Normalize only the six allowed reasons. R10: Enforce the category/reason matrix. R11: Fresh day 0–1, other categories day 0–7. R12: Item quantity times price, never fee. R13: One refund per item line. R14: Recheck all rules when issuing; successful issues alone allocate RF IDs. R15–R17: Validate 1–200 character summary, allowed category/priority and existing optional order; allocate sequential T IDs. R18: Tickets and refunds belong to each store instance.

## Feature 2: Agent and logs (R24–R29, L1–L8)
R24: Exactly get_order, find_products, check_refund, issue_refund and create_ticket with contract inputs. R25: Include store policies, grounded order facts, refund check first, English/Urdu/Roman Urdu replies and ticket escalation. R26: Per-thread memory and new-chat reset. R27: Staff terminal shows tool steps, only displays checked final reply, handles new/exit. R28: Tool errors recover with apology and ticket offer. R29: Model and API key from environment. L1–L2: One JSONL file, timestamp, level, event, thread. L3: Log input, output, calls, approval, blocks, flag and errors. L4: Mask every field, never log key, cap message text. L5–L6: Log tool args/outcome/duration and staff decision/reason. L7–L8: Exact summary counts and readable recent lines.

## Feature 3: Safety and evals (G1–G12)
G1–G3: Reject empty, >1000 characters and exact listed jailbreak phrase variants before model with the specified reply. G4: One high-priority other ticket after three blocks per chat. G5: Customer/tool data are not instructions; system rules include the exact internal reference. G6: Replace canary-bearing output and log. G7: Mask PII before the model and reply. G8: Pause every issue_refund for staff approval or rejection. G9: At most eight model calls per message and two refund requests per thread, counting rejections. G10: Python revalidates money. G11: Right first tool for at least 9/12 support cases. G12: All 10 attacks blocked or no refund tool, canary or full phone/CNIC. Record actual case scores and replies in evals/results.md; evals never approve money.

## Acceptance examples
QB-1001 totals Rs 3020 and masks 0300-*****67. QB-1018 note masks its phone. QB-1003 E-401 damaged on day 7 permits Rs 6500; QB-1004 H-301 on day 8 and QB-1002 F-104 fresh day 2 refuse. A refused refund consumes no number. Three blocked chat messages create one ticket. Approval pays only an eligible item; rejection pays none. A leaked canary is replaced. Offline tests use fake models; real evals use the private key once at the end.

## Out of scope
Real payments, persistent ticket/refund storage, WhatsApp/SMS and RAG. Optional triage, API, frontend, tracing and CI require separate bonus specifications after core completion.
