# Spec: Help-center knowledge base

- Feature: 04 Help-center knowledge base
- Status: Draft (prepared for owner review, not merged)

## 1. Goal
Customers need verifiable answers without loading the entire help centre.

## 2. User stories
- As a customer, I want to retrieve accurate help with a source, so that I can avoid guessing.

## 3. Rules
- K1: Only the supplied help centre is used for policy answers.
- K2: Split sections with overlap, keeping headings and a maximum 800 characters.
- K3: Index and query use the same embeddings.
- K4: Use the configured Qdrant collection and local or cloud location.
- K5: Rebuild replaces the collection without duplicate rows.
- K6: Return top three results in ranked order with source, text, file and score.
- K7: Reject the search when the best score is below configured cutoff.
- K8: Fail safely when the vector service is unavailable.

## 4. Acceptance criteria
- K1-a: Given 20 supplied Markdown pages, when the loader reads the folder, then 20 documents have the correct file and title.
- K2-a: Given Delivery times and fees plus synthetic section lengths 799, 800 and 801, when the splitter runs, then all chunks stay at or below 800 with file, title, heading and source; long text makes progress.
- K3-a: Given fake vectors sized 64, when index builds and exact text is searched, then vectors match collection size and the exact chunk scores near 1.
- K4-a: Given QDRANT_URL empty, when backend creates client, then local folder is selected; cloud settings select supplied URL when available.
- K5-a: Given 20 pages, 53 chunks with current splitter, when rebuild twice, then both return 20 pages and 53 chunks, 53 points.
- K6-a: Given exact delivery chunk, when search is called, then the matching source is first and at most three results returned.
- K7-a: Given MIN_SCORE 0.6 and a below-cutoff question, when search runs, then found false, empty results; at or above cutoff allowed.
- K8-a: Given no collection exists, when search runs, then found false with a clear error and no crash.

## 5. Edge cases
- Empty/invalid index configuration; clear failure, never claim a match.
- Long unbroken text cannot loop forever.
- Local Qdrant folder may be locked by another process; close backend first.

## 6. Not included
- Live Gemini embedding and Cloud Qdrant validation require Arman’s settings.

## 7. Questions and client answers
| Question | Client answer |
|---|---|
| Final verification? | Pending required live checks and owner review. |

## 8. Change log
- v1: Draft planning committed before continuation implementation.
- v2 (2026-12-26): Match assignment folder names and expand numbered acceptance criteria; no change to earlier commit history.
