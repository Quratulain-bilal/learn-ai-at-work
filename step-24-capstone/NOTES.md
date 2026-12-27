# NOTES — Step 24: Capstone

## Which job I chose

**Copperleaf (default):** the weekly receivables run for Monday 2 November 2026 — match `payments-week-44.csv`, age open invoices from the approved `figures.csv` extract, draft reminders due in the week 2–8 November, ready for Ben’s exception clear and Rosa’s sign-off.

I did **not** use a task from my own role, so no synthetic field data was needed; all inputs are Copperleaf’s fictional files.

## What I made

- Living documents tightened and committed **before** the run: `work/brief.md`, `work/ksor/` (five stable concepts), `work/authority-envelope.md`, `work/review-contract.md`, `work/role-contract.md` — commit `e999478`.
- Run outputs in `work/runs/claude/`: `record.md`, `payment-match.md/csv`, `aged-figures.md`, `reminder-list.md/csv`.
- `work/review.md` — four checks in contract order, verdicts per output.
- `work/audit-pack.md` — one page for Amira.
- `work/self-assessment.md` — six criteria, 15/18.
- `work/prompts.md` — prompts I used (gap-check + run prompt).

## What I checked and how

- Recomputed payments total and open total from source files (not from the worker’s summary): **31,367.91** and **36,878.25** to the cent.
- Confirmed 42 payment rows appear exactly once; six exceptions each carry a policy §.
- Confirmed every reminder mark date falls in 2026-11-02…2026-11-08; disputed INV-4199 not in the draft set; 0 sends.
- Confirmed in GitHub History that `e999478` precedes every file under `runs/`.

## Portability — transfer plan (ChatGPT)

*Planned, not tested.* No ChatGPT run was made for this capstone. To run the same job there:

| Piece | What ChatGPT would need |
| --- | --- |
| **Inputs (attach)** | `brief.md`, `authority-envelope.md`, all five `ksor/*.md`, `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (v4.0), `figures.csv` (step-02 extract), `corrections.csv` (step-07) |
| **Instructions** | Same run prompt as in `work/prompts.md` (instruction 4): job = brief, as-of 2 Nov 2026, rules only from attached KSoR, stages with stage-1 person stop, write under `runs/chatgpt/` with `record.md`, draft only |
| **Permissions** | File upload only; no connectors; no sending; no browsing required for the core job (policy is attached) |
| **Checks** | Same `review-contract.md`: recompute → trace → match → compare; totals 31,367.91 / 36,878.25; 0 sends; envelope rungs |
| **Evidence if done** | Save outputs to `work/runs/chatgpt/`, add a ChatGPT section to `review.md`, one portability paragraph in `audit-pack.md` |

Without a live run, portability is scored from this plan alone (can reach Meets, not Exceeds).

## Hours

**About 12 hours** for this step (reading + documents + run + review + pack), within the README’s 10–14 estimate.

## Required reading — service I would sell first

After reading *Sell the work, not the software* and the three pages after it: I would sell a **weekly receivables exception pack** (matched payments + aged debt + draft reminders with every figure traced) to small distributors who already chase late invoices but have no fixed Monday process — **first to one owner-managed wholesale or food-service business (5–40 staff)** who currently does this in a spreadsheet by hand. Price: a **fixed fee per weekly pack** (not a subscription on day one), pitched as “you sign; we never email your customers” — priced against half a day of the owner’s or credit controller’s time per week, so the first offer is roughly **one afternoon of their loaded cost per pack**, with the changed-data and audit pack as the proof they can hand to their accountant. (Figures here are a planning estimate for the exercise, not a real quote.)

## Reflection

- **What I learned:** the capstone is mostly *order and proof* — brief/KSoR/envelope/contract committed before the run matters more than how polished the reminder list looks; recomputing from source caught that the worker’s job is to propose, not to finish.
- **What was hard and how I got past it:** keeping every path and draft number consistent across five living documents (step-17 paths, step-20 KSoR, `work/run/` vs `runs/claude/`) — I listed gaps first without fixing, then fixed one point at a time, then committed once.
- **What I will learn next on my own:** how teams version a KSoR when a practice drill (like the 7→10 day reminder) must be rolled back cleanly, so frontmatter `version` and the live rule never disagree again.
