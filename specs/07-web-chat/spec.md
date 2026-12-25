# Spec: Customer web chat

- Feature: 07 Customer web chat
- Status: Draft (prepared for owner review, not merged)

## 1. Goal
Provide a small accessible phone-friendly interface for customers.

## 2. User stories
- As a customer, I want to open help in my browser, so that I can see answers and ticket status.

## 3. Rules
- W1: Login with customer ID and last four digits; visible error.
- W2: Chat input, send disabled while processing and typing indicator.
- W3: Show sources under answers.
- W4: Show ticket number/status on reply.
- W5: List own tickets and staff replies.
- W6: Talk to a person action.
- W7: New chat and logout.
- W8: Mobile responsive and backend only; no keys.

## 4. Acceptance criteria
- W1-a: Given wrong ID or digits, when login, then clear error.
- W2-a: Given valid chat message, when send clicked, then disabled while request is pending, reply shown.
- W3-a: Given help search returns source, when chat receives result, then source rendered.
- W4-a: Given handover creates T-0001, when render reply, then ticket appears with status.
- W5-a: Given one ticket with reply, when refresh tickets, then public ticket fields rendered.
- W6-a: Given signed-in customer, when click human button, then handover request.
- W7-a: Given signed-in conversation, when new chat then logout, then fresh chat and token revoked.
- W8-a: Given 390px viewport and web files, when render and inspect assets, then no overflow or keys; same-origin API.

## 5. Edge cases
- Network errors remain visible.
- While busy, prevent repeated send/new-chat/logout actions.
- Render strings as text, not HTML.

## 6. Not included
- No live deployment or browser screenshot claimed.

## 7. Questions and client answers
| Question | Client answer |
|---|---|
| Final verification? | Pending required live checks and owner review. |

## 8. Change log
- v1: Draft planning committed before continuation implementation.
- v2 (2026-12-26): Match assignment folder names and expand numbered acceptance criteria; no change to earlier commit history.
