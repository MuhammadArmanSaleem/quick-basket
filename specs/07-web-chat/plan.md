# Plan: Customer web chat

- Spec: specs/07-web-chat/spec.md

## 1. Approach
Provide a small accessible phone-friendly interface for customers. Use injected fakes for offline proof; run the assignment’s actual manual/live acceptance separately.

## 2. Files
| File | New or changed | What it does |
|---|---|---|
| `web/index.html` | New or changed | Implements or tests the specified feature. |
| `web/style.css` | New or changed | Implements or tests the specified feature. |
| `web/app.js` | New or changed | Implements or tests the specified feature. |
| `copilot/api.py` | New or changed | Implements or tests the specified feature. |
| `tests/test_web.py` | New or changed | Implements or tests the specified feature. |

## 3. Data
Use only supplied fictional fixtures, local temporary test state and masked results.

## 4. Functions
| Contract | Input | Output | Rules |
|---|---|---|---|
| `Same-origin GET / and /assets; POST /api/login, /api/chat, /api/logout; GET /api/tickets` | Exact inputs in technical requirements | Exact return shapes | See numbered spec |

## 5. Screens
Follow the required CLI/API/web entry points for this feature; no unrelated screens.

## 6. Test plan
| Test evidence or remaining case | Criterion | Status |
|---|---|---|
| test_W1_W2_W6_W7_customer_document; manual browser pending | W1-a | Offline test reference or pending live/manual case |
| test_W1_W2_W6_W7_customer_document; manual browser pending | W2-a | Offline test reference or pending live/manual case |
| test_A9_sources; manual browser pending | W3-a | Offline test reference or pending live/manual case |
| test_T4_direct_handover; manual browser pending | W4-a | Offline test reference or pending live/manual case |
| test_T10_customer_public_fields; manual browser pending | W5-a | Offline test reference or pending live/manual case |
| test_W1_W2_W6_W7_customer_document; manual browser pending | W6-a | Offline test reference or pending live/manual case |
| test_A2_session_logout; manual browser pending | W7-a | Offline test reference or pending live/manual case |
| test_W8_static_same_origin; browser pending | W8-a | Offline test reference or pending live/manual case |

## 7. Risks
- Network errors remain visible.
- While busy, prevent repeated send/new-chat/logout actions.
- Render strings as text, not HTML.
