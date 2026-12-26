# Tasks: Help-center knowledge base

- Plan: specs/04-knowledge-base/plan.md

Tests before code. Record verification separately from implementation; do not mark Done before merge.

- [x] 1 (K1): Verify offline evidence for criterion K1-a  | Offline evidence: test_K1_load_help_pages | Offline regression passed.
- [ ] 1 (K1): Review criterion K1-a and run its associated test/manual case. | Evidence: test_K1_load_help_pages | Done when: criterion passes and owner verifies.
- [x] 2 (K2): Verify offline evidence for criterion K2-a  | Offline evidence: test_K2_sections_and_bounds; test_K2_small_chunks_progress | Offline regression passed.
- [ ] 2 (K2): Review criterion K2-a and run its associated test/manual case. | Evidence: test_K2_sections_and_bounds; test_K2_small_chunks_progress | Done when: criterion passes and owner verifies.
- [x] 3 (K3): Verify offline evidence for criterion K3-a  | Offline evidence: test_K3_K4_fake_dimension; test_K6_exact_chunk_and_source | Offline regression passed.
- [ ] 3 (K3): Review criterion K3-a and run its associated test/manual case. | Evidence: test_K3_K4_fake_dimension; test_K6_exact_chunk_and_source | Done when: criterion passes and owner verifies.
- [x] 4 (K4): Verify offline evidence for criterion K4-a  | Offline evidence: test_P3_vector_local_config | Offline regression passed.
- [ ] 4 (K4): Review criterion K4-a and run its associated test/manual case. | Evidence: test_P3_vector_local_config; live cloud pending | Done when: criterion passes and owner verifies.
- [x] 5 (K5): Verify offline evidence for criterion K5-a  | Offline evidence: test_K5_rebuild_idempotent | Offline regression passed.
- [ ] 5 (K5): Review criterion K5-a and run its associated test/manual case. | Evidence: test_K5_rebuild_idempotent | Done when: criterion passes and owner verifies.
- [x] 6 (K6): Verify offline evidence for criterion K6-a  | Offline evidence: test_K6_exact_chunk_and_source | Offline regression passed.
- [ ] 6 (K6): Review criterion K6-a and run its associated test/manual case. | Evidence: test_K6_exact_chunk_and_source | Done when: criterion passes and owner verifies.
- [x] 7 (K7): Verify offline evidence for criterion K7-a  | Offline evidence: test_K7_below_cutoff; boundary test added | Offline regression passed.
- [ ] 7 (K7): Review criterion K7-a and run its associated test/manual case. | Evidence: test_K7_below_cutoff; boundary test added | Done when: criterion passes and owner verifies.
- [x] 8 (K8): Verify offline evidence for criterion K8-a  | Offline evidence: test_K8_unavailable | Offline regression passed.
- [ ] 8 (K8): Review criterion K8-a and run its associated test/manual case. | Evidence: test_K8_unavailable | Done when: criterion passes and owner verifies.

- [ ] Last: complete the required manual checks and live evaluations where applicable, review diffs, merge in order and run full regression.

Offline regression on 2026-12-26: 123 tests passed. These are AI-assisted offline tests; owner review, manual acceptance and provider runs are not marked done.
