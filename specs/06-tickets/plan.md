# Plan: Tickets, handover and staff desk

- Spec: specs/06-tickets/spec.md

## 1. Approach
Staff need persistent support issues and transparent refund checks. Use injected fakes for offline proof; run the assignment’s actual manual/live acceptance separately.

## 2. Files
| File | New or changed | What it does |
|---|---|---|
| `copilot/tickets.py` | New or changed | Implements or tests the specified feature. |
| `copilot/store.py` | New or changed | Implements or tests the specified feature. |
| `copilot/triage.py` | New or changed | Implements or tests the specified feature. |
| `copilot/cli.py` | New or changed | Implements or tests the specified feature. |
| `tests/test_tickets.py` | New or changed | Implements or tests the specified feature. |

## 3. Data
Use only supplied fictional fixtures, local temporary test state and masked results.

## 4. Functions
| Contract | Input | Output | Rules |
|---|---|---|---|
| `TicketDesk(db_path); create/get/for_customer/open_tickets/set_status/reply/add_note; detect_handover(text); approve_refund_ticket(desk,store,ticket_id); reject_refund_ticket(desk,ticket_id,reason)` | Exact inputs in technical requirements | Exact return shapes | See numbered spec |

## 5. Screens
Follow the required CLI/API/web entry points for this feature; no unrelated screens.

## 6. Test plan
| Test evidence or remaining case | Criterion | Status |
|---|---|---|
| test_T1_restart; test_R13_refunds_persist | T1-a | Offline test reference or pending live/manual case |
| test_T2_fields; test_T2_invalid_summary | T2-a | Offline test reference or pending live/manual case |
| test_T3_moves | T3-a | Offline test reference or pending live/manual case |
| test_T4_priority; test_T4_direct_handover; test_R21_R22_priority | T4-a | Offline test reference or pending live/manual case |
| test_T5_human_words | T5-a | Offline test reference or pending live/manual case |
| test_T4_direct_handover; additional triage test | T6-a | Offline test reference or pending live/manual case |
| test_T7_same_order_dedup; test_T7_closed_new | T7-a | Offline test reference or pending live/manual case |
| test_T8_large_refund_creates_ticket; test_G17_refunds_limited; boundary test added | T8-a | Offline test reference or pending live/manual case |
| test_T4_direct_handover | T9-a | Offline test reference or pending live/manual case |
| test_T10_customer_public_fields | T10-a | Offline test reference or pending live/manual case |
| test_T11_sort_and_reply; test_T8_approve_checks_again; test_T11_reject_refund | T11-a | Offline test reference or pending live/manual case |
| test_T4_direct_handover; event assertions | T12-a | Offline test reference or pending live/manual case |
| test_A4_exact_tools; test_T13_no_staff_endpoint | T13-a | Offline test reference or pending live/manual case |

## 7. Risks
- Duplicate refund after restart.
- Repeated handover for same order; one open record.
- Triage service failure still creates ticket.
