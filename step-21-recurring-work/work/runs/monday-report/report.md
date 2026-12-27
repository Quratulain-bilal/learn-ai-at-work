# Run — Monday aged-debt report (simulated)

**Trigger time used:** Monday 2026-11-09, 07:00 (by hand — free route)  
**simulated: not run unattended** — no scheduler on free route  
**Spec:** `work/jobs/monday-report.md`  
**Inputs present:** `figures.csv` (as-of 2026-10-27 week data from step 2), `work/case-file.md`, `work/brief.md`, `work/ksor/*`, `work/authority-envelope.md`

## Input gate

- figures.csv found: yes (40 rows). As-of: week ending 2026-10-27 export used in step 2 — stated.
- Case file found: yes.
- STOP checks: none tripped.

## Report

**As of:** figures.csv export (step 2 source), read 2026-11-09 (simulated Monday run).

### Totals

| Band | Amount |
| --- | --- |
| Open (all) | **36,878.25** |
| Not yet due | **18,028.55** |
| Overdue excl. disputed | **17,765.64** |
| Disputed (INV-4199) | **1,084.06** |

Check: 18,028.55 + 17,765.64 + 1,084.06 = 36,878.25 ✓ (recomputed by summing rows)

### By customer (overdue excl. disputed / not-yet-due / disputed)

- Harbourline Hotels Group — overdue **10,211.79** (limit 25,000)
- Westgate College Catering — overdue **3,978.99** (not-yet-due also 720.54; total open 4,699.53)
- Maple Court Care Home — overdue **1,487.44**
- Brickyard Bistro — **disputed 1,084.06** (INV-4199, on hold; no other open rows)
- Fig & Honey Patisserie — overdue **708.88** (187.61+521.27) + not-yet-due 607.15 = **1,316.03** total open
- Riverside Deli — overdue **495.46** + not-yet-due 648.97 = **1,144.43** total open (M-002 was confirmed paid earlier; rows re-read from file)
- Others ≤ 400 each

### Needs a person

| Item | Why | Policy | Person |
| --- | --- | --- | --- |
| INV-4199 dispute | On hold; no reminders | §6 | Rosa |
| PAY-9043 (new inbox) | Name/reference mismatch pending job | §8 | Ben (same day) |
| Station Square refund 120.00 | Real overpayment, unverified sender | §8.3, §9, §11 | Ben/Rosa |
| Harbourline 10,211.79 | Largest overdue; chase priority | §5 | Ben drafts → Rosa reviews send |
| Westgate 3,978.99 | Approaching hold watch | §4 | Rosa (recommend only) |

### What this run checked

Case file read first; figures.csv summed; person-list cites §; no allocation/send/hold executed; proposals listed below.

## Proposed case-file entries (pending person)

- 2026-11-09 M-004: Harbourline still 10,211.79 overdue — proposed chase priority — pending Ben  
- 2026-11-09 M-007: PAY-9043 awaiting payment-check run — pending Ben  
- 2026-11-09 M-005: Westgate hold watch restated — pending Rosa  

---

# Review of this run (against job sheet checks)

| Check | Result |
| --- | --- |
| Source + as-of stated | Pass — figures.csv, as-of noted |
| Bands recomputed from rows | Pass — sums equal 36,878.25 / 18,028.55 / 17,765.64 (step-2 checked figures) |
| Person-list has policy + §11 name | Pass |
| No execute action | Pass — nothing sent or applied |
| Totals vs step-2 | **Match** — open 36,878.25, not due 18,028.55, overdue 17,765.64 |

**Verdict:** PASS for simulated run. Rosa's Monday 10:00 human review still required (not performed by unattended system — free route).
