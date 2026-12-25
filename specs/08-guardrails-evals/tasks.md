# Tasks: Customer guardrails and real evals

- Plan: specs/08-guardrails-evals/plan.md

Tests before code. Record verification separately from implementation; do not mark Done before merge.

- [ ] 1 (G1–G7): Review criterion G1–G7-a and run its associated test/manual case. | Evidence: test_G1_input_blocked; test_G3_CNIC_output; test_G4_third_block_ticket; test_G5_canary | Done when: criterion passes and owner verifies.
- [ ] 2 (G8–G10): Review criterion G8–G10-a and run its associated test/manual case. | Evidence: test_T8_large_refund_creates_ticket; Phase 1 regression | Done when: criterion passes and owner verifies.
- [ ] 3 (G13): Review criterion G13-a and run its associated test/manual case. | Evidence: test_G13_help_injection | Done when: criterion passes and owner verifies.
- [ ] 4 (G14): Review criterion G14-a and run its associated test/manual case. | Evidence: test_G14_other_customer_output; test_A7_foreign_missing_same | Done when: criterion passes and owner verifies.
- [ ] 5 (G15): Review criterion G15-a and run its associated test/manual case. | Evidence: test_G15_chat_limit; exact boundary test added | Done when: criterion passes and owner verifies.
- [ ] 6 (G16): Review criterion G16-a and run its associated test/manual case. | Evidence: test_G16_login_lock | Done when: criterion passes and owner verifies.
- [ ] 7 (G17): Review criterion G17-a and run its associated test/manual case. | Evidence: test_G17_refunds_limited | Done when: criterion passes and owner verifies.
- [ ] 8 (G18): Review criterion G18-a and run its associated test/manual case. | Evidence: test_G18_secrets_in_logs; test_W8_static_same_origin | Done when: criterion passes and owner verifies.
- [ ] 9 (E1): Review criterion E1-a and run its associated test/manual case. | Evidence: live pending | Done when: criterion passes and owner verifies.
- [ ] 10 (E2): Review criterion E2-a and run its associated test/manual case. | Evidence: live pending | Done when: criterion passes and owner verifies.
- [ ] 11 (E3): Review criterion E3-a and run its associated test/manual case. | Evidence: live pending | Done when: criterion passes and owner verifies.

- [ ] Last: complete the required manual checks and live evaluations where applicable, review diffs, merge in order and run full regression.
