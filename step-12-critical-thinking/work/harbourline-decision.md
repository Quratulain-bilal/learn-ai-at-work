# Decision note — Harbourline Hotels Group (C001): keep delivering or stop?

**To:** Amira, Owner · **From:** Finance AI lead · **Date:** 2 November 2026 (figures as of this date)  
**Files:** `customers.csv` · `figures.csv` (ledger after week-44 payments) · `01-harbourline-payment-delay.md` · `credit-and-collections-policy.md` v4.0  
**Prepared with AI assistance; every figure re-checked by a person against the files.**

---

## 1. The decision and who makes it

**Decision:** Whether Copperleaf **stops credit deliveries** to Harbourline now (hold), or keeps delivering without a signed plan.

**Who decides:**
- **Rosa (Finance Manager)** approves placing the hold — **§4.3** (Ben/CC proposes).
- **Amira (Owner)** is **told the same day** because the limit (25,000) is **above 10,000** — **§4.3**.
- **Business call** on signing a payment plan vs a delivery stop, and on any **departure** from the default policy path, sits with **Amira**, with Rosa's recommendation — not with the AI.
- **Only Rosa** may later **lift** a hold — **§4.4**.

**Policy baseline (not optional):** §4.1 already requires a hold (72 > 60 days overdue). §4.2: while on hold, **no new orders on credit**.

---

## 2. Facts (each traced; only what was checked in `claims.md`)

| Fact | Source |
| --- | --- |
| 5 open invoices; balance **10,211.79** | `figures.csv` C001 Open (sum re-done) |
| Credit limit **25,000**; **not** over limit (10% trigger would be >27,500) | `customers.csv` + §4.1 |
| Oldest **INV-4141** due 2026-08-22 → **72 days** overdue on 2 Nov 2026 | `figures.csv` + date math |
| Status **Active - under review** (no separate hold record in our files) | `customers.csv` |
| No week-44 payment clears INV-4141 | `payments-week-44.csv` |
| Customer email asks to keep delivering; offers end-Nov full pay or 2-part Nov/Dec | `01-harbourline-payment-delay.md` — **Harbourline's statement**, not verified performance |
| Hold: CC proposes, **FM approves**, Owner told if limit >10,000 | **§4.3** |
| Lift: **only FM**, only if cause cleared **or** **written payment plan agreed** | **§4.4** |
| On hold: **no credit deliveries** | **§4.2** |

**Trap avoided:** Station Square INV-4118 looked like 85 days overdue on the raw invoice list, but **PAY-9016 (511.09, 29 Oct)** paid it in full — **not** a second hold candidate.

---

## 3. Options

| Option | What policy says | Effect |
| --- | --- | --- |
| **A. Hold now** (recommended path under policy) | §4.1 already met; §4.3 approval; §4.2 stops credit deliveries until lifted | Stops new credit orders immediately; Rosa can lift under §4.4 when cause cleared or plan signed |
| **B. Hold now **with** a route to lift** = Option A + invite a **written** payment plan Rosa accepts | §4.4 explicitly allows lift when "a written payment plan has been agreed" | Same as A, plus a documented path back to normal supply |
| **C. Keep delivering with no hold and no signed plan** | **Departs from §4.1–4.2** if we knowingly skip a required hold; would need Amira to accept a **documented departure** | Preserves relationship short-term; breaches our own policy unless recorded as an Owner exception |

---

## 4. Recommendation

**Recommend Options A + B together: place the hold (Rosa approves, Amira told same day), and immediately agree a written payment plan with Harbourline so Rosa can lift the hold under §4.4 once the plan is signed and first instalment lands.**

**Why:** The days-overdue trigger is already true (72 days). Doing nothing contradicts §4.1. Deliveries on credit while on hold contradict §4.2. The customer's own email is the opening for the §4.4 **written plan** path — better than an open-ended "keep delivering" with no paper trail. Balance vs limit is **not** the problem (10,211.79 / 25,000); **age of debt** is.

**If Amira chooses C:** the note records that it **departs from the policy** (§4.1 hold not placed; §4.2 not used as designed) and needs a written Owner decision with an end date — otherwise the next audit asks why 72-day debt shipped on credit.

---

## 5. Assumptions (labelled)

1. figures.csv is the correct post-week-44 ledger for 2 Nov 2026.  
2. Harbourline's payment promises in the email are **sincere but unverified** — treated as a proposal, not fact.  
3. No hold approval already exists outside these files (status still "Active - under review").  
4. INV-4141 remains unpaid and undisputed as of the decision date.  
5. "Stop deliveries" means **credit** deliveries under §4.2, not emergency COD if Amira separately authorises it (not in policy — would be an Owner exception).

---

## 6. What would change the recommendation

- **Signed written payment plan** with dates/amounts → lift path under §4.4 (softens urgency of long stop once first payment clears).  
- **Payment of INV-4141** (or dispute under §6.2 with evidence) → re-test §4.1.  
- **Balance > 27,500** → second hold trigger.  
- **Owner written exception** to ship despite hold → Option C becomes controlled departure, not drift.  
- Proof **figures.csv is stale** → re-run the numbers before any customer message.

---

## 7. Objections considered (counter-argument) and answers

| Objection | Answer |
| --- | --- |
| "Harbourline is loyal; a hard stop hurts more than 72 days of debt" | Relationship is real; policy still triggers. **Written plan (B)** is the compromise that keeps a path to resume credit supply without silent breach of §4.1–4.2. |
| "Balance is fine vs limit — why hold?" | §4.1 is **either/or**: 60+ days **or** 10% over limit. Days trigger alone is enough. |
| "Email already is a payment plan" | §4.4 needs a plan **agreed** (with Rosa). An AP email is a **request** — not yet agreed, no instalments locked. |
| "Just keep delivering until they pay" | That is Option C = **departure** from policy unless Amira documents the exception. |
| "Station Square is worse — why not them?" | **Trap:** INV-4118 already paid **PAY-9016**; no >60-day open invoice on C018 after week-44. |

---

**Decider:** Amira (business) with Rosa (hold approve/lift under §4.3–4.4).  
**Recommendation owner:** this note — prepared for Amira; **not** an AI decision.  
*End of one-page note.*
