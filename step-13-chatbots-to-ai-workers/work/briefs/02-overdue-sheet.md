# Brief 02 — Sheet for Ben: customers with overdue invoices

**Prompt:** From `step-02-three-deliverables/work/claude/figures.csv`, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as `step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx`.

## Result file

`work/briefs/02-overdue.xlsx` — columns: customer_id, customer_name, balance_open, overdue_amount, oldest_days_overdue.

**8 customers with overdue > 0. Total overdue = 17,765.64**

| customer_id | overdue_amount | oldest_days |
| --- | --- | --- |
| C001 Harbourline | 10,211.79 | 72 |
| C019 Westgate | 3,978.99 | 15 |
| C024 Maple Court | 1,487.44 | 16 |
| C010 Riverside | 495.46 | 17 |
| C030 Seven Bridges | 341.14 | 19 |
| C009 Pocket Espresso | 339.22 | 37 |
| C025 Fig & Honey | 708.88 | 8 |
| C005 Morning Tide | 202.72 | 5 |
| **Total** | **17,765.64** | |

## Check prompt (abridged)

Only `figures.csv` named for figures; xlsx is a new file under briefs/; no other file changed; no guesses — days from `days_overdue` column as of 2 Nov 2026.

## My independent check

- Re-summed overdue column → **17,765.64** (matches step 02 / answer key)  
- Opened C001 rows in figures.csv → 10,211.79, oldest 72 ✓
