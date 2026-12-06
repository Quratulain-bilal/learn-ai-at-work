# Get paid faster — one deliverable, question to plan

**Asked by:** Amira (manager)  
**Question (stage 1, agreed):** *How could Copperleaf get paid faster, given what we owe on open invoices today?*  
**Done when:** a plan with three actions, each with owner, date, success measure — figures from Copperleaf files, outside claims cited.  
**Who decides:** Amira (human-retained at the end).  
**As-of:** 2026-11-03 · sources: `figures.csv`, customers.csv, policy v4.0, step-11 reminder list.

---

## Stage 1 — Requirements

**Is it right?** Amira's question written above; learner restated it before research.  
**Does it answer the question?** Yes — the stage writes the question; Amira's ask matches the "Done when".

Checkpoint passed → research.

## Stage 2 — Research (cited sources opened)

| Claim | Source (opened) | What it says |
| --- | --- | --- |
| Faster collection is measured as **DSO** — average days to collect after credit sale | BILL, *What is days sales outstanding* (bill.com/learning/days-sales-outstanding) | DSO = AR ÷ credit sales × days; **under ~45 (around 30) days** is a common “good” rule of thumb; improve by easier payment paths, reminders, stricter credit |
| Late commercial debt can carry **statutory interest** + fixed compensation | [Late Payment of Commercial Debts (Interest) Act 1998 s.1](https://www.legislation.gov.uk/ukpga/1998/20/section/1) (UK; **comparison only** — Copperleaf’s legal base was treated as Pakistan-focused in step 18 research) | Qualifying B2B debt carries implied simple interest; s.5A fixed sums £40/£70/£100 by size (not applied here — jurisdiction not confirmed) |
| Stage-marked reminders are Copperleaf’s approved chase path | policy §5.1 + KSoR `reminder-schedule` | Marks 7/21/35/45/60 from due date; keep within window |

**Is it right?** Each claim above traced to a page opened in this step.  
**Does it answer the question?** Gives practice measures + levers; Copperleaf-specific numbers come from stage 3.

## Stage 3 — Analysis (our numbers)

Recomputed from `figures.csv` (step-2 checked file):

| Figure | Amount | How I worked it |
| --- | --- | --- |
| Open AR | **36,878.25** | Sum of all 40 `open_amount` |
| Not yet due | **18,028.55** | Sum where age_band = Not yet due |
| Overdue excl. disputed | **17,765.64** | Open − not yet − disputed |
| Disputed (INV-4199) | **1,084.06** | The one Disputed row |
| Share of open that is overdue | **48.2%** | 17,765.64 ÷ 36,878.25 |
| Harbourline overdue | **10,211.79** | Customer sum excl. not-due/disputed — **57.5% of all overdue** |
| Westgate overdue | **3,978.99** | Same method — **22.4% of overdue** |
| Maple Court overdue | **1,487.44** | 8.4% of overdue |
| Top-3 overdue concentration | **15,678.22 (88.3%)** | 10,211.79+3,978.99+1,487.44 |
| Reminders kept in last cycle | **10 invoices / 12,428.42** | step-11 run |
| Unmatched risk (this week) | PAY-9043 **1,414.76** unallocated | step-21 payment-check run |

Hand check (different method): 10,211.79 + 3,978.99 = 14,190.78; + 1,487.44 = 15,678.22; ÷ 17,765.64 = 0.8825 → **88.3%** ✓  
Cross-check: 18,028.55 + 17,765.64 + 1,084.06 = 36,878.25 ✓

**Is it right?** Two methods on concentration; totals match step 2.  
**Does it answer the question?** Shows overdue is almost half the book and **top 3 customers are ~88% of overdue** — chasing everything equally wastes time.

## Stage 4 — Synthesis — the plan

**Decision Amira must make:** approve the three actions below for the next four weeks (from 2026-11-10).

### Action 1 — Priority chase: Harbourline + Westgate only

| | |
| --- | --- |
| **What** | Ben calls/accounts-payable contact on **Harbourline (10,211.79)** and **Westgate (3,978.99)** first each week; others get normal stage reminders only |
| **Owner** | Ben (drafts); Rosa approves any hold talk |
| **Date** | Start Tue 2026-11-10; twice weekly (Tue/Thu) for 4 weeks |
| **Cost** | ~30 min/day Ben |
| **Risk** | Relationship friction if tone wrong — use Rosa-approved wording only |
| **Success measure** | Combined overdue for these two ≤ **12,000** by 2026-12-08 (from 14,190.78 → −15%); count payments applied in ledger |

### Action 2 — Clear unmatched money the same day

| | |
| --- | --- |
| **What** | Stand up the **unmatched-payment check** (step-21 job): every inbox payments file processed same day; Ben requests remittance advice when reference ≠ invoice |
| **Owner** | Ben (checker); worker proposes only |
| **Date** | Live from 2026-11-10 (after this step’s simulated runs) |
| **Cost** | Job sheet already written — ~15 min/day |
| **Risk** | Wrong match if forced — mitigated: job **never allocates**, uncertain → unallocated (proven on PAY-9043) |
| **Success measure** | Unallocated payments older than **2 days = 0** each Monday report; days-from-receipt-to-allocate median ≤ 1 |

### Action 3 — Keep stage reminders + track a simple collection metric

| | |
| --- | --- |
| **What** | Continue 7/21/35/45/60 stage list (step 11 pattern); Rosa adds **one line each Monday**: overdue total + % of open (proxy for DSO trend without full credit-sales data) |
| **Owner** | Rosa (metric); Ben (sends) |
| **Date** | Every Monday from 2026-11-10, for 4 weeks |
| **Cost** | 5 min |
| **Risk** | Metric misread without sales denominator — label “overdue share”, not full DSO |
| **Success measure** | Overdue share falls from **48.2%** toward **≤40%** in 4 weeks; reminder list still 10-or-fewer kept marks |

### What is not known

- Copperleaf’s **credit sales by week** (needed for true DSO) — **not known** from these files; we use overdue share instead.
- Whether UK late-payment interest applies — **not known** (jurisdiction); do not bill interest until Rosa confirms law.
- Customer willingness to pay earlier for a discount — **not known**; Action 1 phone calls should ask, not assume.

**First action tomorrow:** Action 2 is ready (job sheet exists); Action 1 call list = Harbourline then Westgate from figures above.

---

**Stages are human-checked at each step** (learner = human review on free route). No stage is AI-executed without a person’s look.
