# Plan: Help-center knowledge base

- Spec: specs/04-knowledge-base/spec.md

## 1. Approach
Customers need verifiable answers without loading the entire help centre. Use injected fakes for offline proof; run the assignment’s actual manual/live acceptance separately.

## 2. Files
| File | New or changed | What it does |
|---|---|---|
| `copilot/knowledge.py` | New or changed | Implements or tests the specified feature. |
| `copilot/config.py` | New or changed | Implements or tests the specified feature. |
| `copilot/cli.py` | New or changed | Implements or tests the specified feature. |
| `tests/test_knowledge.py` | New or changed | Implements or tests the specified feature. |
| `tests/fakes.py` | New or changed | Implements or tests the specified feature. |

## 3. Data
Use only supplied fictional fixtures, local temporary test state and masked results.

## 4. Functions
| Contract | Input | Output | Rules |
|---|---|---|---|
| `load_help_pages(folder); split_pages(pages,max_chars=800); build_index(client,embeddings,collection,folder); HelpSearch.search(query)` | Exact inputs in technical requirements | Exact return shapes | See numbered spec |

## 5. Screens
Follow the required CLI/API/web entry points for this feature; no unrelated screens.

## 6. Test plan
| Test evidence or remaining case | Criterion | Status |
|---|---|---|
| test_K1_load_help_pages | K1-a | Offline test reference or pending live/manual case |
| test_K2_sections_and_bounds; test_K2_small_chunks_progress | K2-a | Offline test reference or pending live/manual case |
| test_K3_K4_fake_dimension; test_K6_exact_chunk_and_source | K3-a | Offline test reference or pending live/manual case |
| test_P3_vector_local_config; live cloud pending | K4-a | Offline test reference or pending live/manual case |
| test_K5_rebuild_idempotent | K5-a | Offline test reference or pending live/manual case |
| test_K6_exact_chunk_and_source | K6-a | Offline test reference or pending live/manual case |
| test_K7_below_cutoff; boundary test added | K7-a | Offline test reference or pending live/manual case |
| test_K8_unavailable | K8-a | Offline test reference or pending live/manual case |

## 7. Risks
- Empty/invalid index configuration; clear failure, never claim a match.
- Long unbroken text cannot loop forever.
- Local Qdrant folder may be locked by another process; close backend first.
