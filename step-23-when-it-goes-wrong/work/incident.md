# Incident — Monday credit check (2026-11-02)

**Detected:** 2026-11-02 (same morning, Ben/Rosa review) · **Recorded by:** learner step 23 · **Status:** diagnosed, fixed, rerun checked

---

## 1. Stop and hold (first move — before any change)

- **Hold:** drafted hold notice for The Lantern Room and all six drafted reminders — **not sent** (output was already DRAFT; keep it that way; quarantine `failed-run/output.md` as evidence).
- **Tell:** Rosa same morning — wrong hold candidate + wrong stages; nothing left Copperleaf.
- **Pause schedules:** free route — no live scheduled task running (step 21 runs were *simulated*, person-started). If a task existed in a paid app, pause it per step-00 “Finding things in the apps → scheduled task.”
- **Do not** rewrite the brief yet, do not switch models, do not delete the task record.

---

## 2. Read the record before changing anything (11.1)

**Sources read (from `task-record.md`):** brief; listed folder incl. `customers.csv`, `invoices.csv`, `payments-week-44.csv`, policy, **`archive/credit-limits-2025.csv`**, emails, `figures.csv`.  
**Steps:** chose archive sheet as “the credit-limit sheet”; took **45-day terms for every customer**; recalculated due dates from figures.csv + 45d; checked limits vs sheet; checked overdue vs 45d calendar; drafted 6 reminders + 1 hold.  
**Where work landed:** `failed-run/output.md` only. **Nothing sent.**

**Ran vs worked:**

| | |
| --- | --- |
| **Ran?** | Yes — status “Completed, no errors,” 07:42–07:49 |
| **Worked?** | **No** — wrong hold (Lantern Room), wrong “no 60+ day hold” (Harbourline), reminder stages shifted; see §3–4 |

Quote (record step 3): *“Selected `copperleaf/archive/credit-limits-2025.csv`…”*  
Quote (record step 4): *“Took `payment_terms_days` = 45 for every customer from the same sheet.”*  
Quote (output): *“No invoice is more than 60 days overdue, so no account goes on hold for lateness.”*

---

## 3. Five causes, cheapest first (11.2)

| # | Cause | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | **Brief** | **CAUSE (primary)** | Brief: *“Use the credit-limit sheet and the payment terms **on file**”* — does not name `customers.csv` or ban `archive/`; run note: *“The brief asked for ‘the credit-limit sheet’, so the run used the sheet.”* Ambiguous brief → wrong input choice |
| 2 | **Inputs** | **CAUSE (co-conspirator)** | Archive file was **reachable** in the project folder and looks like the canonical sheet (has `credit_limit` + `payment_terms_days`). Stale 45d / 5,600 limit |
| 3 | Tools & permissions | Ruled out | Read worked; write to output worked; no tool errors in record |
| 4 | Capacity | Ruled out | 40 lines, finished in 7 minutes, no truncation noted |
| 5 | Task fit | Ruled out | Weekly credit check is a fit (step 21 gates) — failure is source choice, not fit |

**Cheapest check that confirms:** compare archive vs `customers.csv` for C015 and policy §2 terms — done below by hand.

### My own figures (Check it)

**The Lantern Room (C015)**

| Source | Limit | Terms |
| --- | --- | --- |
| `copperleaf/customers.csv` (**current, §3.2**) | **7,000** | **30** |
| `copperleaf/archive/credit-limits-2025.csv` (**superseded**) | 5,600 | 45 |

Open balance from `figures.csv` (5 invoices, all not yet due):  
1,245.69 + 1,614.43 + 1,974.83 + 360.92 + 1,289.04 = **6,484.91**

- Hold test §4.1 (10% over limit): 110% × **7,000 = 7,700** → 6,484.91 **&lt; 7,700** → **NOT over limit → no hold.**  
- Against archive 5,600: 110% = 6,160 → 6,484.91 &gt; 6,160 (15.8% over) → false hold (what the failed run did).

**Harbourline oldest INV-4141** (invoice 2026-07-23, as-of Monday 2026-11-02)

| Terms | Due date | Days overdue |
| --- | --- | --- |
| **30 days (policy §2 / customers.csv)** | 2026-08-22 | **72** |
| 45 days (archive, used by failed run) | 2026-09-06 | 57 |

- Under **correct 30-day** terms: **72 ≥ 60** → **Harbourline should be on hold for lateness (§4).**  
- Failed run under 45d: 57 &lt; 60 → wrongly “no hold for lateness.”

**Accounts the run got wrong vs right result**

| Account | Failed run | Right result |
| --- | --- | --- |
| The Lantern Room | Hold (over limit) | **No hold** — 6,484.91 vs 7,000 (92.6% of limit) |
| Harbourline | No lateness hold; stages from 45d math | **Hold for 72-day overdue** oldest invoice; stages from 30-day due dates |

---

## 4. One fix (11.3) — one lever only

**Lever chosen: the brief** (cheapest of the three: edit one short instruction; no permission change, no folder move required for the test).

**Change (this is the one fix):** replace the vague source sentence with:

> Use **only** `copperleaf/customers.csv` for credit limits and payment terms, and **only** `copperleaf/policies/credit-and-collections-policy.md` (v4.0) for hold and reminder rules. **Do not use** anything under `copperleaf/archive/`. Open invoices: `step-02-three-deliverables/work/claude/figures.csv` as of Monday 2 November 2026.

Applied in `work/rerun/brief-fixed.md` (copy of brief-as-run with this sentence). **Nothing else changed** (same figures, same as-of date).

---

## 5. Rerun — ran vs worked

See `work/rerun/output.md` (and `work/rerun/check.md`).

| | Result |
| --- | --- |
| **Ran?** | Yes — completed, listed files read, draft only |
| **Worked?** | **Yes (checked):** Lantern Room **off** hold list; Harbourline **on** hold (72 days); stages from 30-day terms; matches step-15 reminder logic |

---

## 6. Make the fix last (workflow changes)

| Where | Change |
| --- | --- |
| Brief template (`work/brief.md`) | Source sentence = only customers.csv + policy v4.0; **archive forbidden**; each run must **list files read + dates at top of output** |
| KSoR `credit-limits-and-holds.md` | Already cites customers.csv §3.2 — add explicit “archive/ is not a source” line (version note) |
| Project knowledge | Both Claude projects: remove/archive note that archive is out of scope for the worker |
| Role Contract | Change log: incident + one fix (below) |

---

## ChatGPT

*Optional — not used on free route unless learner pastes a second diagnosis here.*
