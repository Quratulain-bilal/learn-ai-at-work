# Goal and Grading Guide — Bank Summary

**Written before the first draft:** 2 November 2026 (as-of date) · Bootcamp date: 2026-12-06
**Deliverable:** `work/bank-summary.md` — one-page summary of what Copperleaf's customers owe, for the bank, as of Monday 2 November 2026.

---

## Goal

The summary must, in one page a bank officer can read in under a minute:

1. **Give the total owed and how much is overdue, by age band** — the numbers the bank needs to judge the overdraft.
2. **Name the largest single exposure** — which customer owes the most, and how that sits against their credit limit.
3. **Say what the credit policy does about late accounts** — the reminder schedule and hold rule, cited correctly.
4. **Be true to the figures** in `step-02-three-deliverables/work/claude/figures.csv` and the policy in `copperleaf/policies/credit-and-collections-policy.md`.
5. **Contain nothing a bank would need explained** — no jargon without a word of definition, no gaps a loan officer would have to phone about.

---

## Grading guide (five criteria)

Each criterion is graded **1 (not yet)**, **2 (meets)** or **3 (exceeds)**. The reviewer quotes the line that earns or loses each grade.

| # | Criterion | 1 — Not yet | 2 — Meets | 3 — Exceeds |
| --- | --- | --- | --- | --- |
| **C1** | **Totals and bands** | Total or overdue figure missing, or bands don't add to the total | Total owed, overdue total, and all five age bands present and internally consistent | As C2, plus disputed amount shown separately and the arithmetic obvious at a glance |
| **C2** | **Largest exposure** | Not named, or wrong customer | Correct customer named with balance and credit limit compared | As C2, plus one sentence of context the bank would want (trend, concentration risk) |
| **C3** | **Policy accuracy** | Policy claim wrong, or no citation | Reminder schedule (§5) and hold rule (§4) stated correctly with section numbers | As C2, plus the action due *now* for the worst account, tied to days overdue |
| **C4** | **Figure fidelity** | Any figure that doesn't match figures.csv | Every figure traces to figures.csv or a band/customer total from it | As C2, plus a Sources line naming exact files |
| **C5** | **Bank-ready clarity** | Needs explanation: undefined terms, gaps, or more than one page | One page, plain English, no term a bank officer would have to ask about | As C2, plus a clear headline number in the first two lines |

---

## Stop rule

Stop when **every criterion is at least 2**, or after **three rounds**, whichever comes first. More rounds polish wording; they do not verify facts. A failed fact check always outweighs a grade.

---

## Non-negotiables (fail the summary regardless of grade)

- No figure that cannot be traced to `figures.csv`.
- No policy claim that the cited section does not support.
- No invented context ("improving", "stable") unless figures.csv shows it.
- Draft only — nothing sent to the bank; Rosa signs after the human check.
