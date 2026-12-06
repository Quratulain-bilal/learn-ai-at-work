---
name: copperleaf-month-end
description: Run Copperleaf's month-end receivables report. Reads standing instructions, runs build_report.py for a run date, checks totals, lists unallocated and hold items, stops. Never sends.
---

# Copperleaf month-end report

**Owner:** Rosa (Finance Manager) · **Scope:** build and check the report only. Never send. Never edit source ledgers.

## Steps

1. **Read** `step-07-month-end-setup/work/month-end/instructions.md` in full. Follow its matching, aging and section rules exactly.

2. **Run the script** with the run date given (or the first working morning of the month if none given):
   ```
   python step-07-month-end-setup/work/month-end/build_report.py YYYY-MM-DD
   ```
   The script writes `october-report.md` (output name is fixed in the script for this setup).

3. **Check the report's totals add up:**
   - five bands + disputed line structure present;
   - Total still open equals sum of bands including disputed;
   - Total excluding disputed + disputed = total still open;
   - unallocated table total equals sum of its rows.

4. **List anything needing a person** (do not fix silently):
   - every unallocated payment and why;
   - every §4.1 hold candidate (proposal only — FM approves);
   - any invoice at the 45-day final-notice stage;
   - any corrections.csv row applied this run (who confirmed, when).

5. **Stop.** Output is DRAFT. A person checks figures against source before Rosa sees it. **Never send** email or messages (policy §5.3). Never change `invoices.csv` or `payments-week-44.csv`.

6. **If a figure is wrong:** do not hand-edit the report. Add or fix a row in `corrections.csv` only when a person has confirmed the payment→invoice link; otherwise stop and ask. Re-run the script after any corrections change.
