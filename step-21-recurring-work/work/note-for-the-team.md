# Note for the team — what runs, and who still checks

**To:** Rosa Alvarez, Ben  
**From:** Receivables worker setup (step 21)  
**Re:** Two recurring jobs — plain words  

## 1. What runs, and when

- **Every Monday at 7:00**, the worker prepares the aged-debt report (open totals, bands, who needs a person). On the free route we start it by hand at that time and label it *simulated*.
- **Whenever a new payments file is dropped in** `work/inbox/`, the worker checks each payment against open invoices and the case file, and either **proposes** a match with evidence or holds it as **unallocated for Ben**.

## 2. What it reads

The case file first (what earlier runs found, with dates), then the named source files (`figures.csv` or the payments CSV), the brief, and the five approved rule concepts (payment terms, limits/holds, reminder stages, disputes/credit notes, write-off approval).

## 3. What it never does

It **never** allocates a payment, sends anything to a customer, approves a hold, refunds money, or changes bank details. It does not edit the ledger or delete files. Drafts only.

## 4. What a person still checks (by name and by when)

- **Rosa** — Monday report by **10:00 Monday**: totals and the person-list.
- **Ben** — payment-check output **the same day** a payments file arrives: apply approved matches; chase missing remittance advice; anything unallocated after 2 days goes to Rosa.
- **Ben** — sends all reminder messages (wording may be drafted).
- **Rosa** — every hold, credit note beyond limits, write-off.
- **Ben** — any bank/payee change, with verified callback.

## 5. How we will know it failed

- Report missing from `work/runs/monday-report/` by **08:00 Monday** → Rosa builds it by hand that morning.
- Payment-check leaves no result in `work/runs/payment-check/` → Ben treats the inbox file as unprocessed and does it by hand.
- STOP message on missing/stale input → do not use partial numbers; fix the file and re-run.
- Totals disagree with last checked figures → treat as failure until re-derived.

## 6. What it is worth, measured

**Not yet measured in parallel weeks.** Baseline estimate: weekly receivables work ≈ **150 minutes** by hand (estimate, not stopwatch). After three parallel weeks we compare time, corrections, and errors that reached a person — keep the new way only if those numbers are better. (No “fully automated / by itself / hands-free” claims.)

## Limits (plain)

It only knows what we give it. It can produce a tidy report that is wrong if the source file is wrong. It will not notice anything outside its files unless a person puts it in the case file. On holidays the clock trigger still matters — someone must look for the 08:00 check.

## Who may ask the worker for what (shared room)

- **Rosa (owner):** change job sheets, KSoR concepts, envelope, approve holds/refunds.  
- **Ben:** request re-runs, add case-file facts, confirm payer aliases.  
- **Others / interns:** read-only asks; **cannot** change shared files — drafts go to Rosa as named owner (9.6).
