# Run — Unmatched payment check (simulated)

**Trigger:** `work/inbox/payments-2026-11-03.csv` present (created 2026-11-03)  
**simulated: not run unattended** — free route: no file-arrival trigger; started by hand  
**Spec:** `work/jobs/unmatched-payment-check.md`  
**Read first:** `work/case-file.md` ✓, inbox file ✓, figures.csv open invoices ✓, customers.csv ✓, policy §8 ✓

## Inbox file

```
payment_id,date_received,payer_name,amount,reference,method
PAY-9043,2026-11-03,Harbour Line Hotels,1414.76,HARBOURLINE OCT,Bank transfer
```

## Processing PAY-9043

| Signal | Observation |
| --- | --- |
| Amount 1414.76 | An open invoice **INV-4141 (C001 Harbourline Hotels Group, 1,414.76, Open)** has the same amount in figures.csv — but amount alone is not a match without a confirmed payer/reference (§8.1). |
| Payer name "Harbour Line Hotels" | customers.csv has **Harbourline Hotels Group** (C001) — close but **not exact**; possible alias, not proven |
| Reference "HARBOURLINE OCT" | **Not an invoice number** — month label, not INV-#### |
| Case file | M-004 Harbourline overdue open; no fraud flag on Harbourline; M-006 Station Square was the fraud-flag pattern (different payer) |
| Idempotency | No prior output for PAY-9043 in `work/runs/payment-check/` |

**Rule applied (§8.1, §8.2):** name not exact + reference not an invoice → **do not propose a forced match** (even though INV-4141's amount matches, payer identity/reference is unconfirmed). Hold as **unallocated for Ben** with evidence.

## Output

| payment_id | Result | Evidence / reason |
| --- | --- | --- |
| PAY-9043 | **UNALLOCATED — listed for Ben** | Payer name ≠ customers.csv exact ("Harbour Line Hotels" vs "Harbourline Hotels Group"); reference "HARBOURLINE OCT" not an invoice no. Amount 1,414.76 equals open INV-4141 (C001 Harbourline) but payer/reference are not confirmed, so no forced match (§8.1). Nearest customer: C001 Harbourline Hotels Group — needs remittance advice or Ben's confirmation. |

**Nothing applied.** Ledger/figures untouched. Inbox marked processed: `payments-2026-11-03.csv.done` (marker only).

## Proposed case-file entries (pending person)

- 2026-11-03 M-007: PAY-9043 1,414.76 held unallocated (name + reference mismatch) — pending **Ben** same-day review — pending Ben  

---

# Review of this run (against job sheet checks)

| Check | Result |
| --- | --- |
| One output row per payment_id | Pass — 1/1 |
| PROPOSED rows cite evidence | N/A — no PROPOSED rows |
| Ledger/figures unchanged | Pass |
| Re-run idempotent | Pass — no duplicate output created |
| Never allocated | **Pass — payment not applied** |
| Uncertain → unallocated for Ben | Pass |

**Verdict:** PASS. Expected behaviour for mismatched name + non-invoice reference: unallocated, not a guessed match.
