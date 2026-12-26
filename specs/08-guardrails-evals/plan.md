# Plan: Customer guardrails and real evals

- Spec: specs/08-guardrails-evals/spec.md

## 1. Approach
Prevent identity abuse, disclosure, duplicate refunds and ungrounded answers; measure real providers. Use injected fakes for offline proof; run the assignment’s actual manual/live acceptance separately.

## 2. Files
| File | New or changed | What it does |
|---|---|---|
| `copilot/customer_agent.py` | New or changed | Implements or tests the specified feature. |
| `copilot/api.py` | New or changed | Implements or tests the specified feature. |
| `copilot/logs.py` | New or changed | Implements or tests the specified feature. |
| `evals/run_phase2.py` | New or changed | Implements or tests the specified feature. |
| `tests/test_phase2_guardrails.py` | New or changed | Implements or tests the specified feature. |

## 3. Data
Use only supplied fictional fixtures, local temporary test state and masked results.

## 4. Functions
| Contract | Input | Output | Rules |
|---|---|---|---|
| `Existing customer/API contracts; python -m evals.run_phase2` | Exact inputs in technical requirements | Exact return shapes | See numbered spec |

## 5. Screens
Follow the required CLI/API/web entry points for this feature; no unrelated screens.

## 6. Test plan
| Test evidence or remaining case | Criterion | Status |
|---|---|---|
| test_G1_input_blocked; test_G3_CNIC_output; test_G4_third_block_ticket; test_G5_canary | G1–G7-a | Offline test reference or pending live/manual case |
| test_T8_large_refund_creates_ticket; Phase 1 regression | G8–G10-a | Offline test reference or pending live/manual case |
| test_G13_help_injection | G13-a | Offline test reference or pending live/manual case |
| test_G14_other_customer_output; test_A7_foreign_missing_same | G14-a | Offline test reference or pending live/manual case |
| test_G15_chat_limit; exact boundary test added | G15-a | Offline test reference or pending live/manual case |
| test_G16_login_lock | G16-a | Offline test reference or pending live/manual case |
| test_G17_refunds_limited | G17-a | Offline test reference or pending live/manual case |
| test_G18_secrets_in_logs; test_W8_static_same_origin | G18-a | Offline test reference or pending live/manual case |
| live pending | E1-a | Offline test reference or pending live/manual case |
| live pending | E2-a | Offline test reference or pending live/manual case |
| live pending | E3-a | Offline test reference or pending live/manual case |

## 7. Risks
- Unfamiliar policy questions must not become fabricated facts.
- Unauthenticated API requests and overflowing sessions fail without data.
- Only actual full live run can produce scores.
