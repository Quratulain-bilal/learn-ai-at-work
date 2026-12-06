# Brief 03 — What falls due this week (Mon 2 – Fri 6 Nov 2026)

**Prompt:** From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.

## Result

| Invoice | Customer | Open amount | Due date |
| --- | --- | --- | --- |
| INV-4247 | Bluebell Tea House | **50.50** | 2026-11-04 |
| INV-4251 | Corner Cup Coffee Co. | **818.52** | 2026-11-06 |
| **Total** | | **869.02** | |

INV-4247: invoice amount 100.99, part payment already applied in the ledger → **50.50** open (figures.csv `open_amount`).

## Check prompt (abridged)

Only figures.csv for the list; no guesses; no files changed except this note.

## My independent check

Filtered figures.csv due_date 2026-11-02..2026-11-06 and status Open → same two rows; 50.50 + 818.52 = **869.02**. **Matches key.**
