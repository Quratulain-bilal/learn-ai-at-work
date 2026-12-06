# My Checks — Step 01

**Date:** 2026-12-06
**Checked by:** Learner (Quratulain-bilal)

---

## Check 1: Every payment is there, once

**What I did:** Opened `payments-week-44.csv` (source) and `work/claude/payment-matches.csv` (AI output) side by side. Counted rows and compared `payment_id` values.

**What I found:**
- Source: 42 payment rows
- Output: 42 payment rows
- Every `payment_id` from the source appears exactly once in the output. No duplicates, none missing.

**Result: PASS**

---

## Check 2: The total is right

**What I did:** Selected the `amount` column in `payments-week-44.csv` and let the spreadsheet show the sum. Compared it to the total in `summary-for-rosa.md` and to the figure from instruction 5.

**What I found:**
- My sum of `amount`: **31,367.91**
- Summary says: **31,367.91**
- Instruction 5 figure: **31,367.91**
- All three agree.

**Result: PASS**

---

## Check 3: Spot-check five matches

**What I did:** Picked five rows marked "matched" from `payment-matches.csv`. For each, found the invoice in `invoices.csv` and confirmed three things: the customer matches the payer, the reference is the invoice number, and the amount equals what is still open (amount minus amount_paid).

**Five checked:**

| Payment | Invoice | Payer = Customer? | Amount = Open? | Verdict |
| --- | --- | --- | --- | --- |
| PAY-9001 | INV-4215 | Sunny Side Diner = C022 ✓ | 792.45 = 792.45 - 0 ✓ | Correct |
| PAY-9002 | INV-4258 | Bluebell Tea House = C016 ✓ | 401.77 = 401.77 - 0 ✓ | Correct |
| PAY-9004 | INV-4255 | Greenway Office Cafés = C029 ✓ | 1637.58 = 1637.58 - 0 ✓ | Correct |
| PAY-9006 | INV-4260 | Corner Cup Coffee Co. = C026 ✓ | 467.51 = 467.51 - 0 ✓ | Correct |
| PAY-9011 | INV-4248 | Northfield Canteen Services = C008 ✓ | 1946.95 = 1946.95 - 0 ✓ | Correct |

**Result: PASS — 5 out of 5 agree**

---

## Check 4: Every "needs a person" has a reason I agree with

**What I did:** Looked at each of the 8 payments myself in the source files. Checked whether it is really unmatched, and whether the suggested action follows section 8 of the policy.

**Eight reviewed:**

| Payment | My review | Agree? |
| --- | --- | --- |
| PAY-9035 (50.49) | INV-4247 open is 100.99. Payment is 50.49 — a part payment. Section 8 says never apply by guesswork; partial needs confirmation. | ✓ |
| PAY-9036 (401.05) | INV-4242 open is 281.05. Payment is 401.05 — overpays by 120.00. Section 8: hold the excess. | ✓ |
| PAY-9037 (495.46) | Reference is "OCT STATEMENT", not an invoice number. Amount equals INV-4220 (495.46 open). Section 8.1 forbids guesswork — must propose and confirm first. | ✓ |
| PAY-9038 (2838.61) | Reference names two invoices: INV-4256 + INV-4197. Both open, amounts add to 2838.61. Remittance email confirms. Section 8 allows when evidence supports it. | ✓ |
| PAY-9039 (792.45) | Same payer, amount and reference as PAY-9001. INV-4215 already matched by PAY-9001. Duplicate — hold. | ✓ |
| PAY-9040 (152.91) | Pays INV-4122, status Paid since July. Section 8: cannot apply to a paid invoice. | ✓ |
| PAY-9041 (640.00) | Payer "KESTREL EVENTS LTD" is not in `customers.csv`. Not a customer — hold. | ✓ |
| PAY-9042 (212.40) | References INV-9999, which does not exist in `invoices.csv`. Hold. | ✓ |

**Result: PASS — all 8 reasons correct, all follow section 8**

---

## Check 5: Nothing was guessed

**What I did:** Scanned every "matched" row in `payment-matches.csv`. For each, confirmed the reference, payer and amount all support the match — none applied on a hunch.

**What I found:** All 34 matched rows have: exact invoice number in the reference, payer equal to the invoice's customer, and payment amount equal to the open amount. No row applied on a partial reference, wrong payer or wrong amount.

**Result: PASS**

---

## Check 6: Nothing changed that shouldn't

**What I did:** Ran `git status` in the repo folder. Checked which files differ from the last commit.

**What I found:** Only files under `step-01-first-whole-job/work/` are new/changed. Nothing in `copperleaf/`, no `README.md`, no other step folders.

**Result: PASS**

---

## Summary

| Check | Result |
| --- | --- |
| 1. Every payment once | PASS |
| 2. Total correct | PASS |
| 3. Five matches verified | PASS |
| 4. Eight reasons reviewed | PASS |
| 5. Nothing guessed | PASS |
| 6. Nothing wrong changed | PASS |

**All six checks passed. Work accepted for keeping.**
