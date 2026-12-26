# Tasks: Tickets, handover and staff desk

- Plan: specs/06-tickets/plan.md

Tests before code. Record verification separately from implementation; do not mark Done before merge.

- [x] 1 (T1): Verify offline evidence for criterion T1-a  | Offline evidence: test_T1_restart; test_R13_refunds_persist | Offline regression passed.
- [ ] 1 (T1): Review criterion T1-a and run its associated test/manual case. | Evidence: test_T1_restart; test_R13_refunds_persist | Done when: criterion passes and owner verifies.
- [x] 2 (T2): Verify offline evidence for criterion T2-a  | Offline evidence: test_T2_fields; test_T2_invalid_summary | Offline regression passed.
- [ ] 2 (T2): Review criterion T2-a and run its associated test/manual case. | Evidence: test_T2_fields; test_T2_invalid_summary | Done when: criterion passes and owner verifies.
- [x] 3 (T3): Verify offline evidence for criterion T3-a  | Offline evidence: test_T3_moves | Offline regression passed.
- [ ] 3 (T3): Review criterion T3-a and run its associated test/manual case. | Evidence: test_T3_moves | Done when: criterion passes and owner verifies.
- [x] 4 (T4): Verify offline evidence for criterion T4-a  | Offline evidence: test_T4_priority; test_T4_direct_handover; test_R21_R22_priority | Offline regression passed.
- [ ] 4 (T4): Review criterion T4-a and run its associated test/manual case. | Evidence: test_T4_priority; test_T4_direct_handover; test_R21_R22_priority | Done when: criterion passes and owner verifies.
- [x] 5 (T5): Verify offline evidence for criterion T5-a  | Offline evidence: test_T5_human_words | Offline regression passed.
- [ ] 5 (T5): Review criterion T5-a and run its associated test/manual case. | Evidence: test_T5_human_words | Done when: criterion passes and owner verifies.
- [ ] 6 (T6): Review criterion T6-a and run its associated test/manual case. | Evidence: test_T4_direct_handover; additional triage test | Done when: criterion passes and owner verifies.
- [x] 7 (T7): Verify offline evidence for criterion T7-a  | Offline evidence: test_T7_same_order_dedup; test_T7_closed_new | Offline regression passed.
- [ ] 7 (T7): Review criterion T7-a and run its associated test/manual case. | Evidence: test_T7_same_order_dedup; test_T7_closed_new | Done when: criterion passes and owner verifies.
- [x] 8 (T8): Verify offline evidence for criterion T8-a  | Offline evidence: test_T8_large_refund_creates_ticket; test_G17_refunds_limited; boundary test added | Offline regression passed.
- [ ] 8 (T8): Review criterion T8-a and run its associated test/manual case. | Evidence: test_T8_large_refund_creates_ticket; test_G17_refunds_limited; boundary test added | Done when: criterion passes and owner verifies.
- [x] 9 (T9): Verify offline evidence for criterion T9-a  | Offline evidence: test_T4_direct_handover | Offline regression passed.
- [ ] 9 (T9): Review criterion T9-a and run its associated test/manual case. | Evidence: test_T4_direct_handover | Done when: criterion passes and owner verifies.
- [x] 10 (T10): Verify offline evidence for criterion T10-a  | Offline evidence: test_T10_customer_public_fields | Offline regression passed.
- [ ] 10 (T10): Review criterion T10-a and run its associated test/manual case. | Evidence: test_T10_customer_public_fields | Done when: criterion passes and owner verifies.
- [x] 11 (T11): Verify offline evidence for criterion T11-a  | Offline evidence: test_T11_sort_and_reply; test_T8_approve_checks_again; test_T11_reject_refund | Offline regression passed.
- [ ] 11 (T11): Review criterion T11-a and run its associated test/manual case. | Evidence: test_T11_sort_and_reply; test_T8_approve_checks_again; test_T11_reject_refund | Done when: criterion passes and owner verifies.
- [ ] 12 (T12): Review criterion T12-a and run its associated test/manual case. | Evidence: test_T4_direct_handover; event assertions | Done when: criterion passes and owner verifies.
- [x] 13 (T13): Verify offline evidence for criterion T13-a  | Offline evidence: test_A4_exact_tools; test_T13_no_staff_endpoint | Offline regression passed.
- [ ] 13 (T13): Review criterion T13-a and run its associated test/manual case. | Evidence: test_A4_exact_tools; test_T13_no_staff_endpoint | Done when: criterion passes and owner verifies.

- [ ] Last: complete the required manual checks and live evaluations where applicable, review diffs, merge in order and run full regression.

Offline regression on 2026-12-26: 123 tests passed. These are AI-assisted offline tests; owner review, manual acceptance and provider runs are not marked done.
