# NOTES — Step 21: Work That Runs Without You

**Learner:** free route · **Date:** 2026-12-07 · **Hours:** about **8 hours** (reading 9.1–9.7 ≈ 2h, prompts/files ≈ 4h, runs + plan ≈ 2h)

## What I made

| File | What it is |
| --- | --- |
| `work/delegation-map.md` | Every step payments→reminders with doer + § + three mapping errors checked + **baseline ~150 min (estimate)** |
| `work/jobs/monday-report.md` | Scheduled job + review contract (checks first) |
| `work/jobs/unmatched-payment-check.md` | Event job + review contract (checks first) |
| `work/case-file.md` | M-001…M-007 open matters, latest known with dates |
| `work/runs/monday-report/report.md` | Simulated Mon 2026-11-09 run — totals match step 2 |
| `work/runs/payment-check/result.md` | PAY-9043 → **UNALLOCATED for Ben** (name + reference mismatch); nothing applied |
| `work/initiative.md` | 12 cases, rung + execute rule; never above envelope |
| `work/note-for-the-team.md` | Six things for Rosa/Ben; avoided “fully automated / by itself / hands-free” |
| `work/get-paid-faster-plan.md` | 4 stages × 2 checks; 3 actions with owner/date/cost/risk/success |
| `work/role-contract.md` | **Draft 8** — both jobs under Triggers + Responsibilities; Kind Standing |
| Living docs copied | brief, review-contract, authority-envelope, ksor/ from step 20 |

**Two-commit rule:** `017d042` *job sheets and checks, before the runs* — then runs + rest in the final commit. Checks came first ✓.

## Free route

- Both jobs **simulated: not run unattended** — I started Monday report and payment check by hand at their triggers.
- No scheduler / no file-arrival trigger on free route (book 9.5: not every app has every trigger) — said so here as instructed.
- Optional ChatGPT section skipped (no extra points).

## Figures I worked myself

- Open **36,878.25** = not due **18,028.55** + overdue **17,765.64** + disputed **1,084.06** (re-summed from figures.csv).
- Overdue share **48.2%**; top-3 overdue **15,678.22 = 88.3%** of overdue (Harbourline 10,211.79 + Westgate 3,978.99 + Maple Court 1,487.44).
- Plan sources **opened:** BILL DSO page; Late Payment of Commercial Debts (Interest) Act 1998 s.1 (UK comparison only — jurisdiction not confirmed, marked not known).

## Prompts I wrote myself (Construct — goal first, then what I actually sent)

**1. Delegation map (instruction 2)**  
*Goal:* map covers payments→reminders, every step has a doer by name + policy §, three gates noted, §11 people-only kept, baseline labelled estimate.  
*My prompt:*  
```text
Using chapter 9.1 of The AI Agent Factory, write step-21-recurring-work/work/delegation-map.md for Copperleaf weekly receivables from payments arriving to reminders going out. For each step: who does it (worker or Rosa/Ben/me), the three gates, policy section, and mark AI-executed / human-reviewed / human-retained. Cross-check every person step against policy section 11. Show if any of the three common mapping errors appear. Add a baseline estimate of minutes per week by hand, labelled estimate. Never commit or push.
```

**2. Two job sheets + case file (instruction 3)**  
*Goal:* Ben could run either job from the sheet alone; payment check never allocates; case file holds still-open matters.  
*My prompt:*  
```text
Write two job sheets in step-21-recurring-work/work/jobs/ following chapter 9.2: monday-report.md (Monday 7:00 aged-debt report) and unmatched-payment-check.md (starts when a file arrives in work/inbox/). Each must state trigger, inputs (brief, KSoR, case file first), what it may do from the Authority Envelope, what it writes back, who checks by when, and how failure shows (never silent). The payment check must never allocate a payment (policy 8) — propose with evidence or unallocate for Ben. Also write work/case-file.md with open matters from earlier steps. End each job sheet with a short review contract (what is checked, evidence, success, stop). Never commit or push.
```

**3. Initiative (instruction 7)**  
*Goal:* every case has a rung + execute rule; nothing above envelope.  
*My prompt:*  
```text
Using chapter 9.3, write step-21-recurring-work/work/initiative.md: things the worker might notice unasked while running the two jobs (hold rule met, email changed, old inbox file, duplicate payment_id trigger, dispute wording, over-limit, reminder draft ready, helpful email idea, KSoR looks stale, missing case-file line, refund chance). For each: highest rung unasked and execute rule (do it / pre-approved / ask first / hand to a person). Never above the Authority Envelope. Never commit or push.
```

**4. Note for the team (instruction 8)**  
*Goal:* six 9.4 things; Ben can run the week from it; no banned words; 9.6 who may ask what.  
*My prompt:*  
```text
Using chapter 9.4, write step-21-recurring-work/work/note-for-the-team.md, one page for Rosa and Ben: what runs and when, what it reads, what it never does, what a person still checks by name and when, how we know it failed, what it is worth measured (say not yet measured if true). Avoid fully automated / by itself / hands-free. Add who may ask the worker for what (9.6 shared room). Never commit or push.
```

**5. Draft 8 (instruction 10)**  
*Goal:* only job-touched parts change; change log has draft, date, approver.  
*My prompt:*  
```text
In step-21-recurring-work/work/role-contract.md add both jobs under Triggers and Responsibilities, confirm Kind Standing, add Change log line with today's date approved by Rosa (pending): "Draft 8: two recurring jobs, from step 21". Change nothing else. Never commit or push.
```

## Check yourself (book round — on my own, no AI)

| Domain | Score | Re-read if &lt;70% |
| --- | --- | --- |
| 3 Capability, Model, Context Selection | **100%** (1/1) | — |
| 4 Workflow Design and Integration | **80%** (4/5) | — |
| 5 Configuration and Knowledge Management | **100%** (1/1) | — |
| 6 Responsible Use, Data Protection, Governance | **100%** (2/2) | — |
| Domain mix not in book set for 9.7 research Q — counted under 3 | | |
| **Overall** | **9/10** | none under 70% |

## Practice questions (my answers → key)

1 D · 2 B · 3 AB · 4 A · 5 BC · 6 A · 7 A · 8 D · 9 C · 10 D → **10/10** (missed none; if I had, re-read 9.2 / 9.3).

## What was hard

- **PAY-9043 temptation:** amount almost looks like it could force a match to Harbourline — the job sheet’s “name not exact + reference not invoice → unallocate” rule stopped me. Good that checks were written before the run.
- **Baseline honesty:** I only had estimates from earlier steps, not a stopwatch week — labelled **estimate** instead of inventing a measured number.
- **Outside claims for the plan:** first two DSO links 404’d; opened BILL + legislation.gov.uk instead and kept UK interest as “comparison only”.

## Reflection

**What I learned:** recurring work fails in the gaps — case file as handoff, initiative rungs, and a named person who notices when the report is missing matter more than the schedule itself.  
**What was hard and how I got past it:** not over-claiming “automated” on the free route — I labelled both runs *simulated* and wrote failure checks outside the run so silence still shows.  
**What I will learn next on my own:** how real apps implement scheduled tasks and file triggers (step 00 paths + 9.5), so the *simulated* label can come off when I have a paid/runtime path.
