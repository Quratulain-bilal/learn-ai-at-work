# Checkpoint — first draft: should Copperleaf stop Harbourline's deliveries?

**Draft reviewed:** half-page first draft (instruction 2), built from customers.csv, figures.csv (2 Nov 2026), Harbourline email, credit policy v4.0.  
**Checkpoint date:** 2026-12-06 · Not a defence of the draft — what the draft **does**.

## What exactly is claimed

- That Copperleaf should **place Harbourline (C001) on hold now** and **stop new credit deliveries**, because policy §4.1 hold conditions are already met (oldest invoice **72 days** overdue).
- That Harbourline's **balance is not over its credit limit** (open total **10,211.79** vs limit **25,000**), so the hold rests on the **days-overdue** trigger only, not the 10%-over-limit trigger.
- That the customer's email is a **request to keep delivering** while it pays late, with an informal plan (all by end November, or half November / half December).
- That a **written payment plan** is the route to lift a hold under §4.4, and that the email alone is **not** yet that written plan.
- That **Amira (Owner)** is the decider for this business call once the hold mechanics are proposed/approved under §4.3 (limit >10,000 → Owner told same day); **Rosa** approves the hold itself as Finance Manager.

## What it is based on

- `figures.csv` rows for C001: five Open invoices (INV-4141, 4161, 4193, 4207, 4238) and their due dates / open amounts.
- `customers.csv` C001: credit_limit **25000**, account_status **Active - under review**, terms 30 days.
- Policy **§4.1** (60 days or >10% over limit), **§4.2** (no credit deliveries while on hold), **§4.3** (CC proposes, FM approves, Owner told if limit >10,000), **§4.4** (only FM lifts; cause cleared or **written** payment plan), **§5.1** day-60 row.
- `01-harbourline-payment-delay.md`: customer's own account of late payment and ask to keep delivering.

## What is assumed

- That the **ledger in figures.csv is current** as of 2 Nov 2026 after last week's payments (checked: no Harbourline payment in week-44 that clears INV-4141).
- That "more than 70 days overdue" in Amira's ask matches INV-4141's **72** days to 2 Nov (assumed clock = due date → 2 Nov).
- That Harbourline's email promises are **sincere** but **not yet a written payment plan** under §4.4 (email is customer text; policy wants agreement in writing with Copperleaf — treated as **what Harbourline says**, not a checked fact).
- That **Active - under review** does **not** mean a hold is already formally placed (no hold approval record in the files) — assumption: hold still needs §4.3 process.
- That continuing to deliver **without** a hold/lift path would **depart from** §4.2 if a hold is placed, or would mean **not placing** a hold that §4.1 already triggers.

## What would change it

- A **signed written payment plan** (dates and amounts) agreed with Rosa → §4.4 path to lift / avoid long hold.
- Evidence INV-4141 was **paid or disputed** after 2 Nov (would kill the 72-day trigger).
- Account status flipped to a **formal hold already on file** (changes "propose now" to "already decided").
- Balance rising above **27,500** (10% over 25,000) → second §4.1 trigger; or a **dispute** on INV-4141 (§6.2 stops reminders on that invoice only — does not by itself ban all credit deliveries).
- Amira choosing a **documented departure** from policy (business call) — note must say so plainly.

## Who decides

| Decision | Who | Policy |
| --- | --- | --- |
| Place the hold | **Credit Controller proposes; Rosa (Finance Manager) approves**; **Amira told same day** (limit 25,000 > 10,000) | **§4.3** |
| Lift the hold | **Only Rosa**, when cause cleared **or** written payment plan agreed | **§4.4** |
| Whether to **stop deliveries** in practice | Follows hold under **§4.2** once placed; **business trade-off** of signing a plan vs long stop = **Amira** with Rosa | **§4.1–4.4**, **§11** |
| Customer message / final notice | Person sends; Rosa signs day-45 final notice | **§5.1**, **§5.3** |

*Checkpoint complete — not a defence of the draft; decision note is the defended version.*
