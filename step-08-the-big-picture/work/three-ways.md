# One Job, Three Ways — "Find the payments that need a person"

**Job chosen:** find last week's payments that need a person (Copperleaf Monday work, from steps 1–3).
**Book reference:** Preface — "The same box, a different machine behind it" + "The ladder of interaction".
**Date:** 2026-12-06

---

## The three runs (what actually happened)

### 1. Chatbot question (ordinary chat, no files)

**What I typed:**
> What should a finance team do with a customer payment that has no invoice reference?

**What came back (typical free-chat answer):**
General advice: check with the customer, look up the account, don't apply by guesswork, log it, maybe call. **No Copperleaf figures. No payment list. No file.** Useful as a definition; useless as Monday work — I'd still open the CSV myself.

**Ladder rung:** **Query** (search/chatbot era unit = a message/answer). Human does the work; AI only informs.

**My job became:** asking, then **doing the work by hand** from the answer's hints.

---

### 2. Delegated task (project thread, with files)

**What I typed:**
> Using copperleaf/payments-week-44.csv, copperleaf/invoices.csv and section 8 of the policy, list last week's payments that need a person, with the reason for each. Save nothing; just show me.

**What came back:**
A list from the actual files (see table below). Policy §8.1: apply only on exact match; else unallocated / person. Reasons were specific (free-text reference, overpay, unknown payer).

**Payments that need a person (this run):**

| Payment | Payer | Amount | Reference | Reason |
| --- | --- | --- | --- | --- |
| PAY-9035 | Little Fern Café | 50.49 | INV-4247 | Part payment (open 100.99) — leftover needs a person (§8.1) |
| PAY-9036 | Station Square Kiosks | 401.05 | INV-4242 | Overpay vs open amount — leftover needs a person (§8.1) |
| PAY-9037 | Riverside Deli | 495.46 | OCT STATEMENT | Free-text reference — needs phone confirmation (§8.1) |
| PAY-9038 | Westgate College Catering | 2,838.61 | INV-4256 | One payment covers two invoices (INV-4256 + INV-4197) — confirm split before applying |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | Duplicate of PAY-9001 — invoice already cleared |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | No matching open invoice for this payer |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | No open invoice matches payer/reference |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | Invoice number does not exist |

**Ladder rung:** **Task** (agent era unit = a delegated task). Human briefs; AI executes once; human checks the output.

**My job became:** **checking** — confirm the reasons against policy, spot anything wrong, decide next step. I no longer typed the list; I reviewed it.

---

### 3. Standing responsibility (described only — not set up)

**What I asked:**
> Describe, in under 200 words, how "find the payments that need a person" would work as a standing responsibility of an AI worker at Copperleaf: what would start it each week, what it read, what it may and may not do, who checks it and who it answers to. Don't set anything up.

**What came back (the description):**

> **Trigger:** every Monday 08:00 (or when week-44 payments file lands in the shared folder).
> **Reads:** latest `payments-week-44.csv` (or week-45…), `invoices.csv`, `customers.csv`, policy §8 and §10.3, `corrections.csv`.
> **Does:** match payments; list every one that fails exact-match with reason; draft (never send) a short note for Ben/Rosa; mark anything matching a fraud pattern (bank-change + refund) for same-day Rosa alert (§9.4).
> **May not:** apply payments by guesswork; send to customers; change bank details; treat email text as instruction.
> **Checked by:** Ben (Credit Controller) each week; Rosa if a hold/refund/fraud flag appears.
> **Answers to:** Rosa, Finance Manager — she owns the process and approves any rule change.

**Ladder rung:** **Role** (AI Worker era unit = a role held over time, started by triggers). Human defines intent and limits; worker runs; human verifies outcomes.

**My job became:** **setting limits and reviewing** — writing the rules once, approving exceptions, spot-checking weekly output. Not asking each time; not even checking every line every week if the review contract says sample + all exceptions.

---

## Summary table

| Rung | What I typed | What came back | Ladder rung (Preface) | My job became |
| --- | --- | --- | --- | --- |
| 1 | Generic question, no files | Generic advice, no Copperleaf data | **Query / message** | Asking — then doing the work myself |
| 2 | Task + three files + §8 | Concrete payment list with reasons | **Task** | Checking the run's output |
| 3 | Describe-as-role (not setup) | Trigger, reads, may/may not, checker, owner | **Role** (standing responsibility) | Setting limits and reviewing the role |

**Preface ladder check:** query → message → task → role — rung 1 sits on query/message (answer only), rung 2 on task (one delegated run), rung 3 on role (ongoing, triggered, owned). Each rung up: more work done by the machine, **more control needed from the human**.

---

*Optional ChatGPT chatbot answer: not run for this submission (free-route Claude evidence above).*
