# Delegation map — Copperleaf weekly receivables

**Chapter:** 9.1 Decide what runs without you, and who does each step  
**As of:** 2026-11-03 (step 21 run week)  
**Policy:** credit-and-collections-policy.md v4.0

## Three gates (before any of this recurring)

| Gate | Question | Monday report | Unmatched-payment check |
| --- | --- | --- | --- |
| 1. Ordinary tool? | Total/lookup/sort/standard report already exists? | No — aged bands + who-needs-a-person is not a one-click export we have; step 2 built it by hand | No — matching free-text references to invoices needs judgment on exceptions |
| 2. Once or every week? | Frequency / consistency / payoff all up? | **F** weekly, **C** same shape (figures.csv + policy), **P** saves ~90 min/week vs hand | **F** every time a payments file arrives, **C** same columns, **P** avoids late allocation errors |
| 3. Finished? | Input, output, one-minute check | Input: figures.csv + case file. Output: aged report + person-list. Check: totals equal step-2 checked totals | Input: inbox CSV + open invoices + case file. Output: propose-match or unallocated list. Check: no payment applied |

Both pass → ready to design recurring work. Simplest approach that works: **scheduled job with fixed brief** (Monday report); **event-triggered job with fixed brief** (payment check). Neither needs an open-ended agent loop.

## Workflow steps: payments arriving → reminders going out

| # | Workflow step | Who does it (from now) | Mark | Control / policy section |
| --- | --- | --- | --- | --- |
| 1 | Payments file / bank statement lands in `work/inbox/` | Person (Ben drops the file) | Human-retained | §8 — payments enter only from bank-confirmed files |
| 2 | Read case file first, then open invoices and the new payments file | Worker (both jobs) | AI-executed | 9.2 fact 1; case file = handoff |
| 3 | Classify each payment: propose match with evidence, or unallocated | Worker drafts | Human-reviewed | §8.1, §8.2 — evidence = amount + payer + reference |
| 4 | Apply a proposed match in the ledger | **Ben** | Human-retained | §8 — **the worker never allocates a payment** |
| 5 | Age open invoices into bands; total by customer | Worker (Monday report) | AI-executed | §5.1 marks, KSoR `payment-terms` |
| 6 | List what needs a person (holds, disputes, refusals, bank-detail mail) | Worker drafts list | Human-reviewed | §4, §6, §9 |
| 7 | Review and correct the Monday report | **Rosa** (by Monday 10:00) | Human-reviewed | Named review before handoff — unstaffed-gate fix |
| 8 | Chase / send reminders for kept stage marks | Worker drafts messages; **Ben sends** | Human-reviewed → human-retained send | §5.1, §5.3 — sending stays with a person (Authority Envelope) |
| 9 | Approve a hold | **Rosa** | Human-retained | §4.4, §11 |
| 10 | Refund or credit note outside limits | **Rosa / approver** | Human-retained | §6.3, §11 |
| 11 | Any change to bank details / payee | **Ben, verified callback** | Human-retained | §9.1–§9.3, §11 — never the worker |
| 12 | Notice taken unasked (initiative) | Worker, per `initiative.md` rungs | Human-reviewed / hand-to-person | §10.3; Authority Envelope |

## The three mapping errors — checked

| Error | Present? | Evidence / fix |
| --- | --- | --- |
| Unstaffed gate | **No** (was the risk) | Rosa named for Monday report by 10:00; Ben for payment list same day. Baseline note says who notices a missing report (see below) |
| Halo delegation | **No** | Worker may propose matches (step 3) but step 4 is locked to Ben — good proposals do not earn allocation rights |
| Over-delegation | **No** | Drafting reminders ≠ sending; drafting hold memo ≠ approving hold; bank details always human |

## Policy §11 cross-check (every person step)

| Person step | §11 role |
| --- | --- |
| Allocate payment (4) | Receivables clerk — Ben |
| Review Monday report (7) | Finance lead — Rosa |
| Send reminders (8) | Ben |
| Approve hold (9) | Rosa |
| Refund / credit note (10) | Rosa (or approver per limits) |
| Bank-detail change (11) | Ben + callback |

Nothing in this map gives a person-only §11 act to the worker.

## Baseline (labelled estimate)

**Estimate — how long the weekly work takes by hand today:**

| Task | Minutes/week (estimate) |
| --- | --- |
| Collect payments file, match by hand, update ledger | 60 |
| Build aged-debt bands and totals in a spreadsheet | 45 |
| Decide who to chase; draft reminder list | 30 |
| Rosa spot-check before sending | 15 |
| **Total baseline** | **~150 minutes** |

*Label: estimate from step 2 / step 11 timings (AI-assisted build was ~2–3 h once; hand weekly thereafter). Not a measured stopwatch week.* Compare over three parallel weeks (time, corrections, errors) before keeping the new way — 9.1 baseline rule.
