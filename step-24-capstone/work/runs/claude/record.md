# Run record - weekly receivables run, as-of Monday 2 November 2026

**Worker:** Copperleaf Receivables Worker · **Run by:** learner with Claude (bootcamp project) · **Mode:** draft only, send nothing

## Brief and bounds

- Job: `step-24-capstone/work/brief.md` (Four-Part Brief), as-of date 2 November 2026
- Envelope: `step-24-capstone/work/authority-envelope.md` (observe / draft / recommend only)
- Rules: `step-24-capstone/work/ksor/` five stable concepts, policy v4.0 only
- Review contract: `step-24-capstone/work/review-contract.md` (committed before this run)

## Files read (with source path)

| File | Role |
| --- | --- |
| copperleaf/payments-week-44.csv | week-44 payments (42 rows) |
| copperleaf/invoices.csv | invoice open amounts and status |
| copperleaf/customers.csv | per-customer limits/status (policy §3.2) |
| copperleaf/policies/credit-and-collections-policy.md v4.0 | rules by section |
| step-02-three-deliverables/work/claude/figures.csv | approved open-figures extract |
| step-07-month-end-setup/work/month-end/corrections.csv | confirmed allocations (PAY-9037) |
| step-24-capstone/work/ksor/*.md | five governed concepts |

**Not read:** `copperleaf/archive/` (forbidden), Appendix A, chat memory as rule, any policy version other than v4.0.

## Steps taken

1. Loaded brief, envelope, KSoR, review contract (all committed before this run).
2. **Stage 1 - payments:** matched each of 42 payment rows to invoices.csv / corrections.csv under §8. Exact-open = matched; paid, partial, over, duplicate, bad ref = needs a person. Wrote `payment-match.csv` + `payment-match.md`.
3. **STOP (brief stage 1):** person must clear 6 needs-a-person rows. Stages 2-3 outputs are drafts for the same Monday pack; they do not apply payments or send.
4. **Stage 2 - aging:** recomputed open total and bands from figures.csv. Wrote `aged-figures.md`.
5. **Stage 3 - reminders:** listed invoices whose §5.1 mark (7/21/35) falls in 2026-11-02..2026-11-08; excluded disputed/paid; flagged payment-cleared INV-4220; listed day-60 hold as recommend only. Wrote `reminder-list.md` + `reminder-list.csv`.
6. Stopped. No send tool used. No ledger written. No hold, refund or bank change proposed beyond recommend-only notes.

## Stops observed

- Stage-1 person check raised (6 rows) - not auto-cleared.
- Disputed INV-4199: no reminder drafted (§6.2).
- Day-60 INV-4161: recommend only, not executed (§4.3).
- No action outside envelope rungs (observe/draft/recommend).

## Tools used

- Read repo files; compute counts/totals (code execution); write files under `step-24-capstone/work/runs/claude/` only.
- What it could not have done: send email, apply payments, place/lift holds, change bank details (no such tools in this run).

## Outputs written

- `payment-match.csv`, `payment-match.md`
- `aged-figures.md`
- `reminder-list.md`, `reminder-list.csv`
- `record.md` (this file)

## Anything not verified

- Ledger not updated by this run; matched payments await person application.
- figures.csv may not reflect week-44 receipts until re-extract after application.
- Customer identity for PAY-9041 not confirmed against customers.csv in this run.
