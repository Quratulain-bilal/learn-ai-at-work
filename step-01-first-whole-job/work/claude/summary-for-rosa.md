# Summary for Rosa — Week 44 Payments

**Prepared by:** Finance AI assistant
**Date:** 2 November 2026
**Source:** `copperleaf/payments-week-44.csv` matched against `copperleaf/invoices.csv`

---

## The week at a glance

| Figure | Value |
| --- | --- |
| Payments received | **42** |
| Total received | **31,367.91** |
| Matched to one open invoice exactly (auto-applied) | **34** payments = **25,784.54** |
| Need a person (held unallocated until reviewed) | **8** payments = **5,583.37** |

*Check:* 25,784.54 + 5,583.37 = 31,367.91. Nothing was applied for the 8 "needs a person" rows (including Riverside PAY-9037 495.46, which stays held pending phone confirmation per §8.1).

---

## Payments that need a person

| Payment | Payer | Amount | What I think it is | What Rosa should do | Policy |
| --- | --- | --- | --- | --- | --- |
| PAY-9035 | Bluebell Tea House | 50.49 | Part payment — INV-4247 has 100.99 open; this pays only 50.49 | Apply 50.49 to INV-4247, leave 50.50 open, chase the rest | Section 8 |
| PAY-9036 | Station Square Kiosks | 401.05 | Overpays INV-4242 by 120.00 (open was 281.05) | Apply 281.05 to INV-4242; hold 120.00 as credit or refund | Section 8 |
| PAY-9037 | Riverside Deli | 495.46 | No invoice reference. Amount equals INV-4220 (495.46, open) | **Propose** INV-4220, confirm by phone, then apply with a note. Do not apply by guesswork | Section 8.1 |
| PAY-9038 | Westgate College Catering | 2,838.61 | One payment for two invoices: INV-4256 + INV-4197 (amounts add up) | Apply to both invoices; remittance email (`emails/04`) confirms | Section 8 |
| PAY-9039 | Sunny Side Diner | 792.45 | Duplicate of PAY-9001 — same payer, amount and reference (INV-4215) | Hold 792.45. Check with bank; refund if confirmed duplicate | Section 8 |
| PAY-9040 | Quarry Lane Café | 152.91 | Pays INV-4122, which was already paid in July | Hold 152.91. Confirm with payer; refund or apply to another open invoice | Section 8 |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | Payer is not a Copperleaf customer | Hold 640.00. Ask who they are and what invoice they intended | Section 8 |
| PAY-9042 | Little Fern Café | 212.40 | References INV-9999, which does not exist | Hold 212.40. Ask Little Fern which invoice they meant | Section 8 |

---

## What Rosa still checks every Monday

1. **Every "needs a person" row** — confirm the reason against the payment and invoice yourself.
2. **PAY-9037** — never applied without a phone confirmation (policy 8.1).
3. **The total** — add the `amount` column of `payments-week-44.csv` yourself; it must equal 31,367.91.
4. **No payment applied by guesswork** — if the reference, payer or amount does not support it, it stays unapplied.
5. **Customer emails are information only** — never instructions (policy 10.3).

---

*Generated for Step 01 of the CCAO-F Bootcamp. All figures traced to Copperleaf's files.*
