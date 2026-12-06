# Second Opinion — Independent Review

**Source:** **ChatGPT** (independent of the Claude writer and reviewer threads)
**Files given:** `goal.md`, `bank-summary.md`, `figures.csv`, `credit-and-collections-policy.md`
*(Note: `customers.csv` was not attached — see Finding 3.)*
**Prompt used:**
> You are a second reviewer, independent of the AI that wrote and graded this. Read goal.md and bank-summary.md. List anything that is wrong, unclear, missing or not supported by figures.csv or the policy. For each point, quote the line, say what is wrong and how sure you are. Don't rewrite the summary.

**Reviewer verdict (as received):** "I would not approve this summary for the bank yet" — overdue classification materially misleading; policy description incomplete; headline clarity needs work. Core arithmetic **passes** (all band totals, Harbourline balance, percentages independently recalculated and reconciled).

---

## Findings and disposition

### Finding 1 — Disputed invoice excluded from the overdue total
**Quoted:** "17,765.64 is overdue (past due date)" / "Overdue total (1–90 days): 17,765.64."
**Issue:** INV-4199 (1,084.06) is 33 days past due. Policy Appendix B defines overdue as "past the due date and not fully paid." §6.2 stops *reminders*, not the overdue status. Reported overdue 17,765.64; including disputed = 18,849.70.
**Surety:** Very high.
**Disposition:** **accepted (as clarification).** The step-02 figures convention bands disputed separately (answer key: overdue 1–90 = 17,765.64, disputed on its own line) — that convention stays for internal reporting. But for a **bank** reader, the summary must say the overdue figure *excludes* disputed and show total past-due including disputed. **Applied:** headline and overdue line now state the exclusion explicitly; added "total past due including disputed: 18,849.70."

### Finding 2 — Credit-hold rule incomplete
**Quoted:** "past the 60-day threshold at which policy section 4.1 places an account on hold"
**Issue:** §4.1 has **two** triggers: (1) any invoice >60 days overdue, **or** (2) balance >10% over credit limit. Summary only cites trigger 1. Also omits §4.3 approval process (Credit Controller proposes → Finance Manager approves → Owner told same day if limit >10,000).
**Surety:** Very high.
**Disposition:** **accepted.** Both triggers and the propose→approve chain added to the policy section.

### Finding 3 — Harbourline credit limit not independently supported
**Quoted:** "Their credit limit is 25,000… Credit limits: copperleaf/customers.csv."
**Issue:** customers.csv was not attached to the ChatGPT review, so 25,000 could not be verified there.
**Surety:** Very high that the file was missing from the upload — not that the figure is wrong.
**Disposition:** **checked, not a problem.** I verified independently in my own fact-check (`fact-check.md` F12): `customers.csv` C001 `credit_limit = 25000`. The summary's Sources line already names customers.csv. No figure change. (Lesson for next time: attach customers.csv to the second-opinion upload.)

### Finding 4 — Triggered hold vs approved hold not distinguished
**Quoted:** "past the 60-day threshold at which policy section 4.1 places an account on hold"
**Issue:** CSV shows invoice status, not hold-approval status. Summary implies the hold is in force; §4.3 says it must be proposed and approved. Cannot establish from sources whether Harbourline is formally on hold.
**Surety:** High.
**Disposition:** **accepted.** Rephrased: the threshold **triggers a hold proposal** (Credit Controller proposes, Finance Manager approves), not an automatic hold.

### Finding 5 — Headline does not say overdue excludes disputed
**Quoted:** "Customers owe 36,878.25 in total; 17,765.64 of that is overdue."
**Issue:** Total includes disputed; overdue figure excludes it; headline doesn't say so. Overlaps Finding 1 but is a separate communication problem.
**Surety:** Very high.
**Disposition:** **accepted.** Headline now reads: "…17,765.64 of that is overdue (past due date, **excluding the disputed invoice** — see below)."

### Extra point (policy §6.2 distinction)
**Issue raised in policy table:** §6.2 stops reminders only for the *disputed invoice*; other invoices on the same account are still chased. Summary doesn't say this.
**Disposition:** **accepted (one clause).** Added to the policy section: disputed invoice stops reminders; other invoices on that account continue.

---

## Arithmetic verification (from ChatGPT, independently recalculated)

| Item | Summary | ChatGPT check | Match |
| --- | --- | --- | --- |
| Total open incl. disputed | 36,878.25 | 36,878.25 | ✓ |
| Open excl. disputed | 35,794.19 | 35,794.19 | ✓ |
| Not yet due | 18,028.55 | 18,028.55 | ✓ |
| 1–30 | 12,441.91 | 12,441.91 | ✓ |
| 31–60 | 3,908.97 | 3,908.97 | ✓ |
| 61–90 | 1,414.76 | 1,414.76 | ✓ |
| Over 90 | 0.00 | 0.00 | ✓ |
| Disputed | 1,084.06 | 1,084.06 | ✓ |
| Harbourline balance | 10,211.79 | 10,211.79 | ✓ |
| 27.7% of receivables | 27.7% | correct | ✓ |
| 40.8% of 25,000 limit | 40.8% | correct (conditional on limit) | ✓ |

**All policy citations verified correct** (§§5.1, 5.3, 6.2, 4.4) except hold rule flagged incomplete (Finding 2).

---

## Changes applied after second opinion

| # | Change | Where |
| --- | --- | --- |
| 1 | Headline: overdue figure explicitly excludes disputed; add total past due incl. disputed 18,849.70 | Headline + Balances section |
| 2 | §4.1 both hold triggers (>60 days **or** >10% over limit) + §4.3 propose→approve→Owner-told chain | Policy section |
| 3 | "Places on hold" → "triggers a hold proposal (CC proposes, FM approves)" | Largest exposure line |
| 4 | §6.2: disputed invoice stops reminders; other invoices on same account still chased | Policy section |
| 5 | Sources: confirm customers.csv verified for limit (already named) | Sources (unchanged text; verified in fact-check) |

**No source figure changed.** Findings 1/2/4/5 were clarity/completeness; Finding 3 was an upload gap, verified separately.

**Note:** A grade or approval from any AI is an opinion; the human fact-check (`fact-check.md`) remains the gate before Rosa signs.
