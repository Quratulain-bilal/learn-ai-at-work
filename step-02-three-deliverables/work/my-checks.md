# My Checks — Step 02

**Date:** 2026-12-06
**Checked by:** Learner (Quratulain-bilal)
**Report date:** Monday 2 November 2026

---

## Check 1: The grand total, by hand

**What I did:** Opened `figures.csv` in a spreadsheet, selected the `open_amount` column, read the sum.

**What I found:**
- My hand sum of `open_amount`: **36,878.25**
- Total Claude reported in instruction 3: **36,878.25**
- Grand total in the sheet (`Summary!B10`, formula `=SUM(B4:B9)`): **36,878.25**

**Result: PASS** — all three agree.

---

## Check 2: Three ages, by hand

**What I did:** Picked one not-yet-due, one in 1–30 days, and one of the oldest. Computed days overdue myself: (2 Nov 2026 − due date), and checked the band.

| Invoice | Due date | My days overdue | My band | CSV says | Verdict |
| --- | --- | --- | --- | --- | --- |
| INV-4285 | 2026-11-29 | 2 Nov − 29 Nov = **−27** (not yet due) | Not yet due | days=−27, band=Not yet due | ✓ |
| INV-4245 | 2026-10-31 | 2 Nov − 31 Oct = **2** | 1–30 | days=2, band=1-30 | ✓ |
| INV-4141 | 2026-08-22 | 2 Nov − 22 Aug = **72** | 61–90 | days=72, band=61-90 | ✓ |

**Result: PASS** — 3 out of 3 agree.

---

## Check 3: The payments really were applied

**What I did:** Picked two invoices that a matched payment paid last week (PAY-9001 → INV-4215, PAY-9004 → INV-4255). Neither should appear as open in `figures.csv`.

**What I found:**
- INV-4215: **not open** (absent from figures.csv) ✓
- INV-4255: **not open** (absent from figures.csv) ✓

**Result: PASS**

---

## Check 4: The disputed invoice is on its own line

**What I did:** Looked for INV-4199 in `figures.csv` and in the band summary.

**What I found:**
- INV-4199 appears with `status=Disputed`, `age_band=Disputed`, open **1,084.06**
- It is **not** counted in 1–30 / 31–60 / 61–90 / Over 90
- Summary sheet shows it as its own "Disputed" row

**Result: PASS**

---

## Check 5: The sheet uses formulas

**What I did:** Opened `aged-receivables.xlsx`, clicked band totals on the Summary sheet, read the formula bar (via openpyxl cell values).

**What I found:**
- `Summary!B4` = `=SUMIF(Invoices!J:J,A4,Invoices!H:H)` — formula, not typed
- `Summary!B10` = `=SUM(B4:B9)` — formula, not typed
- All six band rows use SUMIF against the Invoices sheet

**Result: PASS**

---

## Check 6: All three agree

**What I did:** Compared the total owed and overdue total across sheet, memo and slides.

| Figure | Sheet (formula) | Memo | Slides |
| --- | --- | --- | --- |
| Total still open | 36,878.25 (`Summary!B10`) | 36,878.25 | 36,878.25 (slide 2) |
| Overdue (1–90) | 17,765.64 (`Summary!B11`) | 17,765.64 | 17,765.64 (slide 2) |
| Disputed | 1,084.06 | 1,084.06 | 1,084.06 (slide 2) |

**Result: PASS** — all three deliverables show the same figures.

---

## Check 7: Every policy claim in the memo is right

**What I did:** Opened `copperleaf/policies/credit-and-collections-policy.md` at each section the memo cites, and checked it says that.

| Memo claim | Policy says | Verdict |
| --- | --- | --- |
| §4.1: any invoice >60 days overdue triggers hold | "any invoice is more than **60 days overdue**" → on hold | ✓ |
| §4.3: Credit Controller proposes, Finance Manager approves; owner told same day if limit >10,000 | Matches 4.3 exactly | ✓ |
| §5 schedule: 7/21/35/45/60 day actions | Table in 5.1 matches (email → statement → phone → final notice → hold) | ✓ |
| §5.2: never chase paid/credited/disputed | "never sent for an invoice that has been paid, credited or disputed" | ✓ |
| §8.1 (Riverside): no guesswork, confirm before applying | Memo holds 495.46 pending phone confirmation | ✓ |

**Result: PASS** — no policy claim is wrong or overreaching.

---

## Summary

| Check | Result |
| --- | --- |
| 1. Grand total by hand | PASS |
| 2. Three ages by hand | PASS |
| 3. Payments really applied | PASS |
| 4. Disputed on its own line | PASS |
| 5. Sheet uses formulas | PASS |
| 6. All three agree | PASS |
| 7. Policy claims correct | PASS |

**All seven checks passed. Work accepted for keeping.**
