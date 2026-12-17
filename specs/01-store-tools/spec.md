# Store tools and privacy
Status: Done

Staff can read fictional orders and products, evaluate refunds and create tickets without exposing personal data.

R1 accepts only canonicalizable QB plus four digits. R2-R4 return enriched orders and masked phones and notes; unknown IDs return nothing. R5 replaces phone, CNIC, email and card tokens while preserving other text. R6 finds up to five products by partial name or SKU. R7-R13 require delivered status, SKU in order, allowed normalized reason and category, delivery age within one fresh or seven other days, item-line amount without delivery fee and no duplicate item refund. R14 rechecks on issue and numbers only successful refunds. R15-R17 validate tickets and issue sequential IDs. R18 isolates state per store.

Acceptance: QB 1001 resolves; QB-1018 hides its note phone; QB-1003 E-401 damaged on day 7 allows Rs 6500; QB-1004 H-301 on day 8 and QB-1002 F-104 on fresh day 2 refuse; failed issue consumes no ID; a second store starts empty.
