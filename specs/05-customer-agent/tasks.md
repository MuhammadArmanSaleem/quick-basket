# Tasks: Customer agent and backend

- Plan: specs/05-customer-agent/plan.md

Tests before code. Record verification separately from implementation; do not mark Done before merge.

- [x] 1 (A1): Verify offline evidence for criterion A1-a  | Offline evidence: test_A1_login; test_A1_login_error_same | Offline regression passed.
- [ ] 1 (A1): Review criterion A1-a and run its associated test/manual case. | Evidence: test_A1_login; test_A1_login_error_same | Done when: criterion passes and owner verifies.
- [x] 2 (A2): Verify offline evidence for criterion A2-a  | Offline evidence: test_A2_session_logout | Offline regression passed.
- [ ] 2 (A2): Review criterion A2-a and run its associated test/manual case. | Evidence: test_A2_session_logout | Done when: criterion passes and owner verifies.
- [x] 3 (A3): Verify offline evidence for criterion A3-a  | Offline evidence: test_A4_get_my_orders; test_A6_customer_isolation | Offline regression passed.
- [ ] 3 (A3): Review criterion A3-a and run its associated test/manual case. | Evidence: test_A4_get_my_orders; test_A6_customer_isolation | Done when: criterion passes and owner verifies.
- [x] 4 (A4): Verify offline evidence for criterion A4-a  | Offline evidence: test_A4_exact_tools | Offline regression passed.
- [ ] 4 (A4): Review criterion A4-a and run its associated test/manual case. | Evidence: test_A4_exact_tools | Done when: criterion passes and owner verifies.
- [x] 5 (A5): Verify offline evidence for criterion A5-a  | Offline evidence: test_A9_sources; test_A5_ungrounded_policy | Offline regression passed.
- [ ] 5 (A5): Review criterion A5-a and run its associated test/manual case. | Evidence: test_A9_sources; test_A5_ungrounded_policy | Done when: criterion passes and owner verifies.
- [x] 6 (A6): Verify offline evidence for criterion A6-a  | Offline evidence: test_A6_customer_isolation | Offline regression passed.
- [ ] 6 (A6): Review criterion A6-a and run its associated test/manual case. | Evidence: test_A6_customer_isolation | Done when: criterion passes and owner verifies.
- [x] 7 (A7): Verify offline evidence for criterion A7-a  | Offline evidence: test_A7_foreign_missing_same | Offline regression passed.
- [ ] 7 (A7): Review criterion A7-a and run its associated test/manual case. | Evidence: test_A7_foreign_missing_same | Done when: criterion passes and owner verifies.
- [x] 8 (A8): Verify offline evidence for criterion A8-a  | Offline evidence: test_A8_health; test_A9_api_chat; test_A2_session_logout | Offline regression passed.
- [ ] 8 (A8): Review criterion A8-a and run its associated test/manual case. | Evidence: test_A8_health; test_A9_api_chat; test_A2_session_logout | Done when: criterion passes and owner verifies.
- [x] 9 (A9): Verify offline evidence for criterion A9-a  | Offline evidence: test_A9_sources; test_A9_api_chat; test_T4_direct_handover | Offline regression passed.
- [ ] 9 (A9): Review criterion A9-a and run its associated test/manual case. | Evidence: test_A9_sources; test_A9_api_chat; test_T4_direct_handover | Done when: criterion passes and owner verifies.
- [x] 10 (A10): Verify offline evidence for criterion A10-a  | Offline evidence: test_A10_no_token; test_A10_cors | Offline regression passed.
- [ ] 10 (A10): Review criterion A10-a and run its associated test/manual case. | Evidence: test_A10_no_token; test_A10_cors | Done when: criterion passes and owner verifies.
- [x] 11 (A11): Verify offline evidence for criterion A11-a  | Offline evidence: test_A11_chat_failure | Offline regression passed.
- [ ] 11 (A11): Review criterion A11-a and run its associated test/manual case. | Evidence: test_A11_chat_failure | Done when: criterion passes and owner verifies.
- [x] 12 (A12): Verify offline evidence for criterion A12-a  | Offline evidence: test_A12_no_session_token_in_logs; test_G18_secrets_in_logs | Offline regression passed.
- [ ] 12 (A12): Review criterion A12-a and run its associated test/manual case. | Evidence: test_A12_no_session_token_in_logs; test_G18_secrets_in_logs | Done when: criterion passes and owner verifies.

- [ ] Last: complete the required manual checks and live evaluations where applicable, review diffs, merge in order and run full regression.

Offline regression on 2026-12-26: 123 tests passed. These are AI-assisted offline tests; owner review, manual acceptance and provider runs are not marked done.
