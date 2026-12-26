# Spec: Tickets, handover and staff desk

- Feature: 06 Tickets, handover and staff desk
- Status: Draft (prepared for owner review, not merged)

## 1. Goal
Staff need persistent support issues and transparent refund checks.

## 2. User stories
- As a staff, I want to review persistent tickets and approve eligible large refunds, so that I can avoid duplicate or invalid payment.

## 3. Rules
- T1: Keep tickets/refunds in SQLite.
- T2: Record ticket metadata, bounded summary, masked chat summary and refund fields.
- T3: Allow only specified status transitions.
- T4: Create handover for known reasons with correct priority.
- T5: Recognize human request in both supported phrasing families.
- T6: Structured triage with safe fallback and higher priority.
- T7: One open ticket per customer/order or reason without order.
- T8: Revalidate refund rules; up to Rs1,000 paid, over becomes ticket.
- T9: Ticket number and status plus 24h message.
- T10: Only own public ticket fields.
- T11: Staff list by priority, reply, change status, approve/reject after recheck.
- T12: Audit customer ticket and refund events.
- T13: No customer permission to approve/change ticket.

## 4. Acceptance criteria
- T1-a: Given one ticket and a fictional paid refund, when restart, then both records persist.
- T2-a: Given empty summary or 200-character summary, when create, then empty refused; valid ticket includes number/status/customer.
- T3-a: Given open ticket, when try closed then in_progress/resolved/closed, then invalid first move refused, allowed moves accepted.
- T4-a: Given smoke; legal; request human, when detect then create, then safety urgent, legal high, human normal.
- T5-a: Given Talk   to a person, when detect, then asked_for_human.
- T6-a: Given smoke or triage failure, when ticket created, then urgent retained and failure never loses ticket.
- T7-a: Given same order twice, when create second, then same ticket number, appended note, elevated priority when needed.
- T8-a: Given C-101 milk Rs520 and grocery Rs2350; boundary 1000, when request_refund, then small recorded once; large review ticket only.
- T9-a: Given ticket created in chat, when reply rendered, then ticket number/status and 24h statement.
- T10-a: Given two customer tickets, when list one customer, then exact five public fields, no foreign row.
- T11-a: Given urgent and normal; open refund review, when staff acts, then urgent first, allowed statuses, eligible refund only.
- T12-a: Given customer handover, when read log, then escalated/ticket events with customer ID.
- T13-a: Given customer session, when tool list/endpoint checked, then no staff approval/status action exposed.

## 5. Edge cases
- Duplicate refund after restart.
- Repeated handover for same order; one open record.
- Triage service failure still creates ticket.

## 6. Not included
- No real payments or customer data.

## 7. Questions and client answers
| Question | Client answer |
|---|---|
| Final verification? | Pending required live checks and owner review. |

## 8. Change log
- v1: Draft planning committed before continuation implementation.
- v2 (2026-12-26): Match assignment folder names and expand numbered acceptance criteria; no change to earlier commit history.
