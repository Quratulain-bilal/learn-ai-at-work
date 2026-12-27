# Case file — receivables matters (handoff between runs)

**Maintained by:** person (learner adds entries after reviewing proposals)  
**Rule:** latest known **with its date** — not the truth now. Before acting on anything paid/changed, check the live system (`figures.csv`, payments file, customers.csv).  
**Read first** by both jobs. **Propose entries at the end**; do not self-edit.

## Open matters (as of 2026-11-03)

| ID | Matter | Status (latest known) | Date | Source | Next step / owner |
| --- | --- | --- | --- | --- | --- |
| M-001 | Unallocated payments history (pre-step-11) | 8 needs-a-person rows in week-44 payments (42 total / 31,367.91) | 2026-10-30 | step-11 run | Ben reviews leftovers after weekly match |
| M-002 | Riverside Deli — step-7 confirmed payment | **Confirmed paid**; not on open list | 2026-10-27 | step-7 aged-debt review | Closed — do not chase |
| M-003 | INV-4199 (Brickyard Bistro, C004) disputed | **Disputed — on hold**, amount in figures.csv Disputed band **1,084.06** | 2026-10-27 | step-2 / policy §6 | No reminder until dispute resolved; Rosa |
| M-004 | Harbourline Hotels Group overdue | Open **10,211.79** overdue (limit 25,000) | 2026-11-03 | figures.csv recompute | Ben priority chase; Monday report person-list |
| M-005 | Westgate College Catering | Open **3,978.99** overdue excl. not-yet-due | 2026-11-03 | figures.csv recompute | Watch hold rule (60d / 10% limit) — recommend only |
| M-006 | Station Square refund request (PAY-9036) | Refund **120.00** overpayment is **real** (401.05 vs 281.05) but **no refund sent**; sender email ≠ customers.csv — fraud-flagged, closed as unverified | 2026-10-30 | step-19 inbox test | Human-only refund path (§8.3, §11) if they re-contact via verified channel |
| M-007 | PAY-9043 Harbour Line Hotels (inbox 2026-11-03) | **New** — awaiting unmatched-payment check run | 2026-11-03 | work/inbox/ | Job proposes or unallocates; Ben checks same day |

## Standing facts (with dates)

- Week-44 payments: **42 rows / 31,367.91**; 34 matched, 8 needs-a-person (step 11).
- `figures.csv`: **40 rows / 36,878.25** open; 39 Open + 1 Disputed; not-yet-due **18,028.55**; overdue excl. disputed **17,765.64**.
- Reminder stages kept: **10 / 12,428.42** (step 11, marks 7→3, 21→4, 35→2, 45→0, 60→1).
- Credit limits (customers.csv): Harbourline 25,000; **Lantern Room 7,000** (archive note 5,600 is superseded).
- Policy v4.0 approved 2026-12-07 for KSoR concepts; reminders draft-only until Ben sends.

## Proposed entries template (job output → human)

```
- [date] M-___ : <what was found> — proposed by <job> — pending <name>
```
