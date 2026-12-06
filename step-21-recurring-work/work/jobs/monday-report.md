# Job sheet — Monday aged-debt report (scheduled)

**Kind:** Scheduled run  
**Trigger:** Every Monday at 7:00 (free route: run by hand at trigger — **simulated**)  
**Standing spec:** this file (`work/jobs/monday-report.md`)  
**Owner of the job:** Rosa Alvarez (finance lead)

## What starts it

The clock. Free route: learner starts the run at Monday 7:00 by hand and marks it **simulated: not run unattended**.

## What it reads first (in order)

1. **`work/case-file.md`** — what is still open from earlier runs (latest known + date; not the truth now).
2. **`work/brief.md`** — four-part weekly brief (stages 1–3).
3. **KSoR concepts** in `work/ksor/` — `payment-terms`, `credit-limits-and-holds`, `reminder-schedule`, `disputes-and-credit-notes`, `write-off-approval`.
4. **`copperleaf/data` / step-2 figures source** — `figures.csv` (or the payments week export named in the brief), as-of date stated in the output.
5. **`work/role-contract.md`** (Draft 8) and `work/authority-envelope.md` — limits.

**Missing input rule (9.2):** if `figures.csv` (or the named as-of file) is absent or stale beyond the brief's as-of, **stop with a clear message** in `work/runs/monday-report/` — never guess numbers.

## What it may do (Authority Envelope)

| Rung | Allowed? |
| --- | --- |
| Observe / report | Yes — this job's whole output |
| Recommend | Yes — who-needs-a-person list |
| Draft | Yes — draft reminder wording only |
| Execute | **No** — no sends, no allocations, no holds, no ledger writes |

## What it writes back

- Output folder: `work/runs/monday-report/` (report + review).
- **Proposed** case-file entries at the end (person adds them by hand): new unallocated items, hold candidates, stage-mark changes.
- Never edits `figures.csv` or the ledger.

## Output format

1. As-of date and source file name.
2. Totals: open, not yet due, overdue (excl. disputed), disputed.
3. Aged bands: current / 1–30 / 31–60 / 61–90 / 90+ / disputed (step-2 style).
4. Top customers by overdue amount.
5. **Needs a person** list: with policy section + named person (Rosa or Ben).
6. What was checked this run (so silence ≠ success).

## Who checks, by when

**Rosa Alvarez — Monday 10:00.** Checks totals against the last checked step-2 figures, reads the person-list, corrects or approves.

## How a failure shows (never silent)

- Output missing from `work/runs/monday-report/` by Monday 8:00 → **Rosa** does the report by hand (check outside the run).
- Run stops on missing input → clear STOP message in the runs folder; Rosa notified same morning.
- Totals ≠ known checked totals → treat as failure until re-derived; do not send reminders from it.

---

## Review contract (checks first — written before any run)

**What is checked**

1. Source file present and as-of date stated.
2. Every band total recomputed from `figures.csv` rows (sum of `open_amount`).
3. Person-list rows cite a policy section and a §11 name.
4. No execute-rung action in the output.

**Evidence:** the runs folder report + this sheet; recompute one band by hand from the CSV.

**Success:** totals match the checked step-2 figures for the same file (open **36,878.25**, not yet due **18,028.55**, overdue excl. disputed **17,765.64** for `figures.csv`); person-list non-empty only when evidence exists; STOP instead of guessed numbers.

**What stops it:** missing/stale input file; request to allocate, send, approve or change bank details (hand to a person); any mismatch with case-file facts that cannot be resolved from current systems.
