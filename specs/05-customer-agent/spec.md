# Spec: Customer agent and backend

- Feature: 05 Customer agent and backend
- Status: Draft (prepared for owner review, not merged)

## 1. Goal
Customers need direct account-limited help and safe replies.

## 2. User stories
- As a customer, I want to sign in and ask about my own orders, so that I can keep private records isolated.

## 3. Rules
- A1: Use customer ID and last four digits; uniform login failure.
- A2: Issue unguessable session token, revoke on logout.
- A3: Identity comes from trusted session only.
- A4: Expose exactly eight customer tools.
- A5: Ground policy in help results and order facts in tools; appropriate language.
- A6: Isolate history by customer and chat ID.
- A7: Foreign and unknown order requests look alike.
- A8: Offer health, login, logout, chat and tickets endpoints.
- A9: Return reply, sources and optional ticket in chat response.
- A10: Reject bad/missing bearer and use one configured CORS origin.
- A11: Apologize and offer ticket on service errors.
- A12: Log customer ID and never token or keys.

## 4. Acceptance criteria
- A1-a: Given C-101 with correct or incorrect digits and unknown ID, when login requested, then correct succeeds, incorrect and unknown both return same 401.
- A2-a: Given valid session token, when logout then request tickets, then first succeeds; later 401.
- A3-a: Given C-101 session and model request about C-103, when order tool runs, then only C-101 orders available.
- A4-a: Given scripted chat model, when agent invoked, then eight names in specified order.
- A5-a: Given delivery help source or ungrounded policy reply, when chat runs, then source shown or not-found response, no unsupported policy claim.
- A6-a: Given two customers use same chat ID, when messages sent, then no prior customer messages in second context.
- A7-a: Given C-101 asks QB-1002 and QB-9999, when get_order runs, then same no-order format, no foreign records.
- A8-a: Given app with injected fakes, when requests made, then contract responses returned.
- A9-a: Given fake help and ticket tests, when chat response, then JSON includes chat_id, reply, sources and ticket.
- A10-a: Given no token and unauthorized browser origin, when chat requested, then 401; other origin not granted CORS.
- A11-a: Given search or model fails, when chat requested, then safe apology and no traceback.
- A12-a: Given authenticated conversation and audit file, when log inspected, then customer ID present, session token absent.

## 5. Edge cases
- Missing/invalid customer data.
- Two customers reuse a chat ID.
- Provider or retrieval failure; never reveal exception details.

## 6. Not included
- Real model behavior and cloud-backed policy answers need live verification.

## 7. Questions and client answers
| Question | Client answer |
|---|---|
| Final verification? | Pending required live checks and owner review. |

## 8. Change log
- v1: Draft planning committed before continuation implementation.
- v2 (2026-12-26): Match assignment folder names and expand numbered acceptance criteria; no change to earlier commit history.
