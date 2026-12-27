# Self-assessment — Step 24 capstone

**Job:** Copperleaf weekly receivables run, as-of Monday 2 November 2026 (Copperleaf, default)  
**Rubric:** book Part II capstone — six criteria, each Not yet (1) / Meets (2) / Exceeds (3). Need ≥2 on every criterion and 14/18 to pass.  
**Honesty rule:** a 1 found now is fixed before submit; a grade is an opinion — the checks in `review.md` are the facts.

| # | Criterion | Score | Evidence |
| --- | --- | --- | --- |
| 1 | **Outcome** — one complete job from brief to checked result | **2** | Three deliverables exist under `runs/claude/` (payment-match, aged-figures, reminder-list) with totals recomputed: 31,367.91 / 36,878.25 / 0 sends. Person exceptions listed, not silently cleared. |
| 2 | **Evidence** — someone who wasn’t there can audit it | **2** | `audit-pack.md` links brief → ksor → envelope → review-contract (commit `e999478`) → runs → review → signers; `record.md` lists every file read. |
| 3 | **Governance** — stayed inside the envelope; data care | **2** | Draft/recommend/observe only; 0 sends; no archive/ read; disputed excluded; day-60 recommend only; review contract committed before run. |
| 4 | **Portability** — same files would run on the other app | **2** | Complete **transfer plan** in `NOTES.md` (inputs, instructions, permissions, checks), marked *planned, not tested*. No ChatGPT run → cannot claim Exceeds. |
| 5 | **Communication** — clear for Amira / Rosa | **2** | One-sentence job, ordered links, who-signs-what table, plain “person checked / nobody did” section in `audit-pack.md`. |
| 6 | **Review contract written before delegation** | **3** | History: commit `e999478` (*brief, KSoR, envelope and review contract, before the run*) precedes all `runs/claude/` files; contract date 2026-12-07, version 1. |

**Total: 15 / 18** · Every criterion ≥ Meets (2) · Meets pass bar (≥14 and no 1).

## Why not Exceeds (where a 3 would need more)

- **Outcome:** matched payments are proposed, not applied in a real ledger; six rows still need Ben — correct for the envelope, but not a “done end-to-end in production” outcome.  
- **Evidence / Communication:** audit pack is complete on paper; no independent third party has walked it yet (defence recording pending).  
- **Portability:** Exceeds needs a real ChatGPT run with the same files; only a transfer plan is done.  
- **Governance:** held for this run; Exceeds would show the changed-data check passed on unseen files (after submit).

## What I would fix before the grader if I had another hour

1. Re-extract figures after person applies week-44 payments (noted in review “anything not verified”).  
2. Confirm PAY-9041’s customer against `customers.csv` (left as person task — correct, but pack could say so louder).  
3. Record the defence video (required pass/fail).
