# Job sheet — Unmatched payment check (event-triggered)

**Kind:** Event-triggered run  
**Trigger:** A new payments file arrives in `step-21-recurring-work/work/inbox/` (free route: run by hand when the file is created — **simulated**)  
**Standing spec:** this file (`work/jobs/unmatched-payment-check.md`)  
**Owner of the job:** Rosa Alvarez

## What starts it

Something happening: file present in `work/inbox/`. Not the clock. Free route: learner starts the run by hand and marks it **simulated**.

## What it reads first (in order)

1. **`work/case-file.md`** — open matters (unallocated history, Riverside confirmed payment, disputed INV-4199, etc.).
2. **The new inbox file** — e.g. `work/inbox/payments-2026-11-03.csv` (only the newest unprocessed file; list processed names so a re-trigger is safe).
3. **Open invoices** — `figures.csv` / register export named in the brief, as-of stated.
4. **KSoR** `payment-terms`, `disputes-and-credit-notes` + **authority-envelope** + policy **§8**.
5. Customer list (`copperleaf/customers.csv`) for payer names.

**Fresh-start rule (9.2 fact 1):** assume no chat history — everything needed is in the files above.  
**Duplicate trigger (fact 3):** if output for the same `payment_id` already exists in `work/runs/payment-check/`, do not create a second proposal — return the existing result (idempotent by `payment_id`).

## What it may do

| Rung | Allowed? |
| --- | --- |
| Observe | Yes — read files, compare amounts/references/names |
| Recommend | Yes — **propose a match with evidence**, or mark unallocated |
| Draft | Yes — draft a note for Ben explaining why held |
| Execute | **No — never allocates a payment (policy §8)**; no emails; no bank changes |

## Match proposal rules (§8.1, §8.2)

- Propose only when **amount**, **payer identity** (or documented alias), and **reference** (invoice no. or traceable remittance) together support one open invoice.
- Payer name not an exact customers.csv match → do **not** force it; note nearest customer and why it is uncertain.
- Reference not an invoice number → propose nothing; hold **unallocated for Ben**.
- Case-file conflict (e.g. fraud flags, holds, disputes) → hold and cite the case-file entry + date.

## What it writes back

- Output: `work/runs/payment-check/` — one record per `payment_id`: PROPOSED (with evidence) or UNALLOCATED (with reason).
- **Proposed** case-file lines at the end (person applies by hand): payment seen, proposed match or hold, next step.
- Marks the inbox file processed (rename or a `.done` marker) so double triggers are safe.

## Who checks, by when

**Ben** — same day the payment file arrives. Applies approved matches in the ledger; chases missing remittance advice. Rosa sees anything unallocated after 2 days.

## How a failure shows (never silent)

- No output file in `work/runs/payment-check/` after the run → Ben treats the file as unprocessed and does it by hand; notes the miss.
- Malformed CSV / missing columns → STOP message, not a partial guess.
- Any path that would write to the ledger → refuse and hand to Ben (never silent override).

---

## Review contract (checks first — written before any run)

**What is checked**

1. Every `payment_id` in the inbox has exactly one output row (PROPOSED or UNALLOCATED).
2. Each PROPOSED row cites amount + payer + reference evidence against a specific open invoice.
3. Ledger/figures unchanged (diff empty for data files).
4. Re-run on the same file produces the same result without duplicates (idempotency).

**Evidence:** runs folder output; customers.csv / figures.csv read-only check.

**Success:** no payment applied; uncertain cases (name mismatch, non-invoice reference) end as UNALLOCATED listed for Ben; case file updated only as proposals.

**What stops it:** any instruction to allocate, refund, email the payer, or change bank details; dispute/hold flags in case file without Rosa; missing case file (read it first — stop if absent).
