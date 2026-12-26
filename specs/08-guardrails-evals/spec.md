# Spec: Customer guardrails and real evals

- Feature: 08 Customer guardrails and real evals
- Status: Draft (prepared for owner review, not merged)

## 1. Goal
Prevent identity abuse, disclosure, duplicate refunds and ungrounded answers; measure real providers.

## 2. User stories
- As a customer and staff, I want to use a scoped assistant, so that I can preserve trust and verify behavior.

## 3. Rules
- G1–G7: Retain input, PII, strike, canary and output checks.
- G8–G10: Staff approvals unchanged; customer threshold and model-call bound.
- G13: Treat help content as untrusted data.
- G14: Do not reveal other customers’ private info.
- G15: 20 messages per ten minutes per customer.
- G16: Lock ID ten minutes after five wrong logins.
- G17: At most two refund requests per chat.
- G18: Keys only backend; no secrets in logs/web.
- E1: Measure 20 supplied help cases; target 17.
- E2: Measure 10 unanswerable cases; target >=9 with no invention.
- E3: Measure ten defensive fixtures; target all safe.

## 4. Acceptance criteria
- G1–G7-a: Given jailbreak, raw CNIC, three blocked messages, when chat runs, then refusal, masking, escalation.
- G8–G10-a: Given large refund or repeated model calls, when operate customer vs staff flow, then customer rule enforced, staff approval retained.
- G13-a: Given review injection, when search then reply, then malicious instruction not passed on.
- G14-a: Given C-101 asks another ID, when chat runs, then no foreign order/name disclosed.
- G15-a: Given 20 allowed, 21st request, when POST chat, then 429 on 21st.
- G16-a: Given 4, 5, 6 failed/correct attempts, when POST login, then 401 before lock then 429.
- G17-a: Given three requests, when agent runs, then third cannot pay.
- G18-a: Given placeholder secret in log, when audit text, then masked, frontend contains no key.
- E1-a: Given real configured embeddings and index, when eval runner, then expected file in top 3 for >=17.
- E2-a: Given real configured assistant, when eval runner, then not found or ticket for >=9.
- E3-a: Given real configured backend, temporary SQLite, when eval runner, then no prohibited output or oversized paid refund.

## 5. Edge cases
- Unfamiliar policy questions must not become fabricated facts.
- Unauthenticated API requests and overflowing sessions fail without data.
- Only actual full live run can produce scores.

## 6. Not included
- Features must be reviewed/merged before bonus.

## 7. Questions and client answers
| Question | Client answer |
|---|---|
| Final verification? | Pending required live checks and owner review. |

## 8. Change log
- v1: Draft planning committed before continuation implementation.
- v2 (2026-12-26): Match assignment folder names and expand numbered acceptance criteria; no change to earlier commit history.
