# Claims in the Harbourline first draft — sorted

**Checker:** me, against files (not the draft's wording alone).  
**Date:** 2026-12-06 · **Checked?** column filled by me after opening each source.

| Claim | Type | Evidence (file + row/section) | Checked? |
| --- | --- | --- | --- |
| Harbourline open balance = **10,211.79** on **5** open invoices | **Fact** (from a file) | `figures.csv` C001 Open rows: 1414.76 + 1115.12 + 2583.78 + 2852.39 + 2245.74 = **10,211.79** (re-added myself) | **yes — matches** |
| Credit limit = **25,000** | **Fact** | `customers.csv` C001 `credit_limit` = 25000 | **yes** |
| Not over limit (would need >27,500 for 10% trigger) | **Inference** (from two facts + §4.1) | 10,211.79 < 25,000; 10% over = 27,500; policy §4.1 second trigger | **yes — arithmetic + §4.1** |
| Oldest invoice INV-4141 due **2026-08-22**, **72 days** overdue to 2 Nov 2026 | **Fact** | `figures.csv` INV-4141; (2 Nov − 22 Aug) = **72** (computed) | **yes — 72** |
| Hold already required under §4.1 (days trigger) | **Inference** from fact + policy | §4.1 "more than 60 days overdue" | **yes** |
| Account status = **Active - under review** | **Fact** | `customers.csv` C001 `account_status` | **yes** |
| Formal hold not yet recorded in our files | **Assumption** | No hold-approval record in copperleaf/ files; status still "Active - under review" not "On hold" | **labelled assumption** |
| Limit >10,000 → Owner told same day on hold | **Fact** (policy) | §4.3 | **yes** |
| Only FM may lift; needs cause cleared or **written** plan | **Fact** (policy) | §4.4 | **yes** |
| Customer wants deliveries to continue; offers end-Nov or 2-part plan | **Fact** (as email text) / **not** a checked payment fact | `01-harbourline-payment-delay.md` — **what Harbourline says** | **yes as quote; not as performance** |
| Email = written payment plan under §4.4 | **Assumption** (draft leans this way) | §4.4 says "written payment plan has been agreed" — email is a **request**, not an agreed plan with Rosa | **assumption — note must say plan not yet agreed** |
| Stop deliveries if hold placed | **Fact** (policy) | §4.2 no new orders delivered on credit while on hold | **yes** |
| Station Square also >60 days (trap) | **False if claimed** | See trap row below | **rejected** |
| No week-44 payment clears INV-4141 | **Fact** | `payments-week-44.csv` — no payment reference INV-4141 or Harbourline amount matching 1414.76 | **yes — none** |
| Recommendation: hold now + route to lift via signed plan | **Inference / judgment** | Built from §4.1–4.4 + facts above | **mine to defend, not AI's** |

## Numbers I recomputed myself (instruction 5)

| Check | My result | Source |
| --- | --- | --- |
| C001 open total | **10,211.79** | Sum of 5 Open rows in figures.csv |
| Limit | **25,000** | customers.csv |
| Over limit? | **No** | 10,211.79 ≤ 25,000 |
| INV-4141 days overdue to 2026-11-02 | **72** | due 2026-08-22 |
| Account status | **Active - under review** | customers.csv |
| Week-44 payment for INV-4141? | **None** | payments-week-44.csv |

## Trap checked (instruction 6)

**Question:** Which account other than Harbourline might a careless reading say is also more than 60 days overdue?

**Answer: Station Square Kiosks (C018), INV-4118.**

| Item | Detail |
| --- | --- |
| INV-4118 due | 2026-08-09 → **85 days** to 2 Nov 2026 if still unpaid |
| Payment | **PAY-9016**, Station Square, **511.09**, reference **INV-4118**, received **2026-10-29** (full amount of INV-4118) |
| figures.csv after payments (2 Nov) | C018 has **only not-yet-due** opens (INV-4265, INV-4270) — INV-4118 **not** in the open ledger |
| Careless error | Reading `copperleaf/invoices.csv` **without** applying week-44 payments → still shows INV-4118 Open / 85 days → wrongly call Station Square a hold candidate |
| Correct reading | After PAY-9016, **no** Station Square invoice is >60 days overdue → **no hold trigger** for C018 |

**Check it yourself:** payments-week-44.csv line PAY-9016 matches invoice amount 511.09 exactly (§8.1 exact match class).
