# Plan: Customer agent and backend

- Spec: specs/05-customer-agent/spec.md

## 1. Approach
Customers need direct account-limited help and safe replies. Use injected fakes for offline proof; run the assignment’s actual manual/live acceptance separately.

## 2. Files
| File | New or changed | What it does |
|---|---|---|
| `copilot/customer_agent.py` | New or changed | Implements or tests the specified feature. |
| `copilot/api.py` | New or changed | Implements or tests the specified feature. |
| `copilot/logs.py` | New or changed | Implements or tests the specified feature. |
| `tests/test_customer_api.py` | New or changed | Implements or tests the specified feature. |

## 3. Data
Use only supplied fictional fixtures, local temporary test state and masked results.

## 4. Functions
| Contract | Input | Output | Rules |
|---|---|---|---|
| `load_customers(path); check_login(customers,customer_id,last4); CustomerContext(customer_id); build_customer_agent(model,store,desk,search,customers,checkpointer,log_path); chat_once(agent,customer_id,chat_id,message); create_app(...)` | Exact inputs in technical requirements | Exact return shapes | See numbered spec |

## 5. Screens
Follow the required CLI/API/web entry points for this feature; no unrelated screens.

## 6. Test plan
| Test evidence or remaining case | Criterion | Status |
|---|---|---|
| test_A1_login; test_A1_login_error_same | A1-a | Offline test reference or pending live/manual case |
| test_A2_session_logout | A2-a | Offline test reference or pending live/manual case |
| test_A4_get_my_orders; test_A6_customer_isolation | A3-a | Offline test reference or pending live/manual case |
| test_A4_exact_tools | A4-a | Offline test reference or pending live/manual case |
| test_A9_sources; test_A5_ungrounded_policy | A5-a | Offline test reference or pending live/manual case |
| test_A6_customer_isolation | A6-a | Offline test reference or pending live/manual case |
| test_A7_foreign_missing_same | A7-a | Offline test reference or pending live/manual case |
| test_A8_health; test_A9_api_chat; test_A2_session_logout | A8-a | Offline test reference or pending live/manual case |
| test_A9_sources; test_A9_api_chat; test_T4_direct_handover | A9-a | Offline test reference or pending live/manual case |
| test_A10_no_token; test_A10_cors | A10-a | Offline test reference or pending live/manual case |
| test_A11_chat_failure | A11-a | Offline test reference or pending live/manual case |
| test_A12_no_session_token_in_logs; test_G18_secrets_in_logs | A12-a | Offline test reference or pending live/manual case |

## 7. Risks
- Missing/invalid customer data.
- Two customers reuse a chat ID.
- Provider or retrieval failure; never reveal exception details.
