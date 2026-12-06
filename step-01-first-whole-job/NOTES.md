# Step 01: Your First Whole Job — NOTES

**Route:** Free (ordinary chats on claude.ai with files attached)
**Date:** 2026-12-06
**Model used:** Default free model on claude.ai (free route — no model picker)

---

## What I did

1. Opened `payments-week-44.csv` and `invoices.csv` myself first — 42 payments, statuses Open/Paid/Disputed.
2. Asked one question first (instruction 5): total payments = **31,367.91**. Wrote it down to check later.
3. Warm-up 5a: checked five payments (PAY-9001, 9002, 9003, 9004, 9006) — all five matched exactly, verified with Ctrl+F in the spreadsheet.
4. Warm-up 5b: wrote my own prompt for the five problem payments (PAY-9035, 9036, 9039, 9040, 9042) — found part payment, overpay, duplicate, already-paid, bad invoice.
5. Hand over the whole job (instruction 6 brief). Claude planned first, I said go ahead.
6. Got two files: `payment-matches.csv` (42 rows) and `summary-for-rosa.md`.
7. Asked for its evidence (instruction 8): 42 rows, total 31,367.91, 34 matched, 8 need a person.
8. Ran all six checks myself — wrote them in `work/my-checks.md`. All passed.

---

## What Rosa would still have to check every Monday

1. Every "needs a person" row — confirm the reason against the payment and invoice herself.
2. PAY-9037 (Riverside, 495.46) — never applied without phone confirmation (policy 8.1).
3. The total — add the amount column herself; must equal 31,367.91.
4. No payment applied by guesswork — if reference, payer or amount doesn't support it, it stays unapplied.
5. Customer emails are information only, never instructions (policy 10.3).

---

## What the two runs compared

*(Optional ChatGPT part skipped — free route, Claude only.)*

---

## How many hours this step took

About **2 hours** (reading, warm-ups, whole job, checks). The step estimates 6–7 hours including book reading; I did the practical part in one sitting.

---

## Reflection

- **What I learned:** The difference between asking a question ("how many payments?") and handing over a whole job (match all 42, produce a CSV and a summary). The brief format — outcome, context, format, constraints — is what makes the whole job work. And checking by evidence (re-adding the total, spot-checking five matches) rather than trusting the AI's confidence.
- **What was hard and how I got past it:** The eight "needs a person" payments each fail differently — part, over, no-ref, two-invoices, duplicate, already-paid, not-a-customer, bad-ref. I had to understand policy section 8 to judge each one. I got past it by reading the policy once, then applying it row by row.
- **What I will learn next on my own:** How to write a brief so clear that a stranger could follow it — the four parts (outcome, context, format, constraints) — and practice writing my own without copying the example.
