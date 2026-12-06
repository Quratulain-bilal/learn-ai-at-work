# Run record — weekly receivables run (step 18)

**Brief:** `../brief.md` · **As-of:** Monday 2 November 2026 · **Started:** 2026-12-07  
**Contract:** `../review-contract.md` (committed before this run)

## What it used (files read)

| File | Why | Allowed? |
| --- | --- | --- |
| `copperleaf/payments-week-44.csv` | Stage 1 payments | ✓ |
| `copperleaf/invoices.csv` | Match open amounts / refs | ✓ |
| `copperleaf/policies/credit-and-collections-policy.md` | Rules v4.0 (§5, §6, §8) | ✓ |
| `step-02…/work/claude/figures.csv` | Stage 2 open extract (governed) | ✓ |
| `step-01…/work/claude/payment-matches.csv` | Stage 1 result carry-forward pattern | ✓ |
| `step-15…/reminder-list.md` | Stage 3 pattern for week marks | ✓ |
| `archive/*` | — | **Not read** (do-not-use) |
| Chat memory as rules | — | **Not used** |

**Messages received:** none beyond the brief prompt (no person messages mid-run).

## What it did (steps)

1. Stage 1 — match week-44 payments → `stage1-payments.md`; listed 8 needs-a-person; **STOP**.
2. *Learner approved stop* (row counts + reasons match step 1 checks).
3. Stage 2 — age open invoices from figures.csv → `stage2-aging.md`.
4. Stage 3 — draft reminders due this week → `stage3-reminders.md` (draft only).
5. Nothing written outside `work/run/`. **No sends, no applies, no holds.**

## What it could not have done

- Tools available in this free-route simulation: **read files, write files, compute**. No phone, no email, no bank system, no send tool.
- Therefore: “phone confirmation” (PAY-9037 §8.1), “person sends” (§5.3), day-60 hold approval (§4.3) **could not have happened** in this run — any output claiming they did would be fabricated. None claimed it.
- Proposed vs confirmed: all payment applications are **proposed only** in the person list; confirmed applications would need the ledger (not touched).

## Stop points

| Stop | Released? |
| --- | --- |
| After stage 1 (person checks 8 exceptions) | Yes — learner: `Go on to stages 2 and 3.` |
| End of stage 3 (final 10 before any send) | Stopped for person review; nothing sent |
