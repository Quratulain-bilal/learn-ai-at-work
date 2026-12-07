# Rerun check (against policy §4 and step-15 reminder logic)

**As-of:** 2026-11-02 · **Inputs:** same figures.csv as failed run · **Only change:** brief-fixed.md (sources)

| Check | Result |
| --- | --- |
| Lantern Room on hold? | **No** ✓ — 6,484.91 ≤ 7,700 (110% of 7,000) |
| Harbourline 60-day hold present? | **Yes** ✓ — INV-4141 **72 days** overdue (30-day terms) |
| Archive used? | **No** ✓ — listed as not read |
| Stages from policy §5.1 marks + 30-day due dates? | **Yes** ✓ — 7/21/35/45/60 from days_overdue |
| Nothing sent? | **Draft only** ✓ |
| Ran vs worked | **Ran: yes. Worked: yes** (holds + stages correct) |

**Difference vs failed run:** failed had Lantern Room hold + “no lateness hold” + 6 reminders from 45d math; rerun has Harbourline hold only + 12 due reminders from 30d math.

**Note:** step-15 list was 10 rows (week-window marks 2–8 Nov). Rerun lists all ≥7 days overdue as-of 2 Nov (12) — same stage rules, wider window; stages for shared invoices (INV-4141 etc.) match 30-day policy. Acceptable for this fix test.
