# Brief — Overnight Statement Pack Job

**Written once:** 2026-12-06 · **For run:** simulated overnight (free route)
**Reader of this brief:** any run that has not seen this thread — it must be able to do the job alone.

---

## Outcome

For every Copperleaf customer with an invoice past its due date on Monday 2 November 2026, produce:

1. A **statement of the account** — all open invoices, amounts, days overdue and the total balance.
2. Where `copperleaf/policies/credit-and-collections-policy.md` section 5.1 calls for one, a **draft reminder for the highest stage reached** (by the customer's oldest overdue invoice), so Rosa can check and sign in the morning.

**As-of date:** Monday 2 November 2026. Nothing is sent. Drafts only.

---

## Context (sources — use only these)

| File | What it holds |
| --- | --- |
| `step-02-three-deliverables/work/claude/figures.csv` | Open invoices, customer, due date, open amount, days overdue, age band, status (report date 2 Nov 2026) |
| `copperleaf/customers.csv` | Customer IDs, names, credit limits (never contact names — see Constraints) |
| `copperleaf/policies/credit-and-collections-policy.md` | Reminder schedule §5.1, holds §4, disputes §6.2, approvals §11, data rules §10 |

**Stage mapping (policy §5.1), by days overdue of the oldest overdue invoice on the account:**

| Days | Stage | Who |
| --- | --- | --- |
| 7 | Friendly reminder email | Credit Controller |
| 21 | Second reminder + statement | Credit Controller |
| 35 | Phone call to accounts contact | Credit Controller |
| 45 | Final notice | Finance Manager signs and sends (§11) |
| 60+ | Account on hold | Credit Controller proposes, Finance Manager approves (§4.3); Owner told if limit > 10,000 |

**Rules that bind the output:**

- Disputed invoices (status Disputed / band Disputed): **no reminder** (§6.2). If they appear on a statement, mark them **"in dispute"**.
- Under 7 days overdue: statement yes, **no reminder**.
- Final notice: draft only, must say **Finance Manager signs** (§5.1, §11).
- Hold at 60+: draft is a **proposal** for the Finance Manager to approve (§4.3), not a customer letter; note Owner must be told if credit limit > 10,000.
- Highest stage only — **one draft reminder per customer**, based on the oldest overdue invoice. Other overdue invoices are listed on the statement, not separately reminded in this pack.
- Reminders never sent automatically; a person sends (§5.3).

---

## Format

Create in `step-05-overnight-client-job/work/statement-pack/`:

1. **One file per customer:** `<customer_id>-<short-name>.md` (e.g. `C001-harbourline.md`)
   - **Statement first:** table of that customer's open invoices from figures.csv (invoice_no, due_date, days_overdue, open_amount, status — mark disputed rows "in dispute"), then **Balance: <total>**.
   - **Draft reminder below**, if stage ≥ 7 days, preceded by `---` and titled with the stage. Every draft marked **`DRAFT, NOT SENT`**.
   - Address to **"the accounts team"** — never a person's name (§10.2). No bank details ever (§10.1).
2. **`index.md`:** a table — customer_id, customer name, balance, highest stage (or "no reminder"), file name. Then:
   - A **"Needs a person"** section for anything that didn't fit the policy (do not guess).
   - At the end after the run: **time finished, files read, anything unsure of.**

**Free-route marker:** the first line of `index.md` must read: `simulated: not run unattended`

---

## Constraints

- **Draft only.** Send nothing, email nothing, contact nobody. Never commit or push.
- **Use only** the three source files above. If a source is missing or a figure doesn't tie out, **stop and write it under "Needs a person"** — never invent a number.
- **No contact names, no bank details** in any file (§10.1, §10.2).
- **copperleaf/ folder is read-only.** Write only under `step-05-overnight-client-job/work/`.
- If the brief seems to ask for something the project instructions forbid (sending, changing copperleaf, guessing): **stop and ask** — do not proceed on your own reading.

---

## Finish block (the run appends this to index.md)

```
Time finished: <local time>
Files read: <list>
Anything unsure of: <list or "none">
```
