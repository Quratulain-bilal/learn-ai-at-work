# De-identify check — customers-for-analysis.csv

**Source:** `copperleaf/customers.csv` (30 rows)  
**Output:** `work/de-identified/customers-for-analysis.csv`  
**Original:** unchanged  
**As of:** 2026-12-07 · **Purpose:** Rosa’s payment-behaviour analysis pattern (no contact needed) · **Route:** approved Claude project (yellow data)

## What was removed

| Column | Why removed | Policy |
| --- | --- | --- |
| `name` | Identifies the company — analysis needs pattern by id/type/limit, not who | §10.2: names removed or replaced before AI tool unless Owner approved tool for that data |
| `contact_role` | Contact person role — not needed for limit/terms/status analysis | §10.1 contact details confidential; least data |
| `contact_email` | Direct contact identifier | §10.1–§10.2 |

## What was kept

`customer_id`, `type`, `credit_limit`, `payment_terms_days`, `account_status` — enough to compare limits, terms and status across types.

## Self-check (opened the new file)

- Header: `customer_id,type,credit_limit,payment_terms_days,account_status` — no `name`, no email  
- **No `@` anywhere** in the file  
- 30 data rows preserved (same count as source)  
- Free-text: none in kept columns  

## Can the analysis still be done with customer_id alone?

**Yes** for: distribution of limits by type, terms uniformity (all 30), status counts, join to figures.csv by `customer_id` for limit-vs-overdue.  
**No** for: calling a customer or addressing a letter — that needs the original file, used outside the AI route (Ben’s system), not this extract.

**Verdict:** clean for approved-route analysis. Still **yellow** (business-sensitive aggregates) — stay in finance project; do not post publicly.
