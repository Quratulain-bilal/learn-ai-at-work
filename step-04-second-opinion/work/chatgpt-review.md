# Second Opinion — Independent Review

**Source:** Fresh Claude chat (incognito, outside the writer/reviewer threads) — independent of both.
**Files given:** `goal.md`, `bank-summary.md`, `figures.csv`, policy.
**Prompt:** "You are a second reviewer, independent of the AI that wrote and graded this. Read goal.md and bank-summary.md. List anything that is wrong, unclear, missing or not supported by figures.csv or the policy. For each point, quote the line, say what is wrong and how sure you are. Don't rewrite the summary."

---

## Points raised

### Point 1
**Line:** "Total open (excluding disputed) 35,794.19"
**Issue:** The label "excluding disputed" next to a total that then adds the disputed line back could confuse a hurried reader — is 35,794.19 the headline or 36,878.25?
**Surety:** Medium — clarity, not factual.
**Disposition:** **checked, not a problem** — the next line explicitly reconciles to 36,878.25, and the headline already states 36,878.25. Bank officer sees the final number first.

### Point 2
**Line:** "about 28% of all receivables" *(Round 1 text; already fixed in Round 2)*
**Issue:** Approximation where exact figure is available.
**Surety:** High.
**Disposition:** **accepted** — Round 2 replaced with exact 27.7% / 40.8%.

### Point 3
**Line:** "Four of their invoices are overdue, the oldest by 72 days"
**Issue:** Is "four" correct? figures.csv should show Harbourline's overdue invoice count.
**Surety:** High — verifiable.
**Disposition:** **accepted → verified → CORRECTION MADE.** Checked figures.csv: Harbourline has INV-4141 (72d), INV-4161 (58d), INV-4193 (38d), INV-4207 (29d), INV-4238 (5d) = **five** overdue (days_overdue > 0), not four. The draft said "four"; corrected to **five** in the final summary. (Four was the count at ≥7 days for the reminder list; "overdue" means any days past due.)

### Point 4
**Line:** "One disputed invoice of 1,084.06 is held out of the overdue bands pending resolution."
**Issue:** Does the policy say reminders stop, or that it's held out of *bands*? Bands are a reporting choice; §6.2 says reminders stop. Is "held out of the overdue bands" supported?
**Surety:** Medium.
**Disposition:** **checked, not a problem** — §6.2 ("Reminders stop for a disputed invoice") supports treating it separately; the summary's policy section correctly cites §6.2 for reminders. The bands treatment is consistent with figures.csv, which puts INV-4199 in its own "Disputed" band. Both true.

### Point 5
**Line:** "no new credit orders until cleared or a payment plan is agreed"
**Issue:** Policy §4.4 says only the Finance Manager may lift a hold, and only when the cause in 4.1 is cleared **or** a written payment plan has been agreed. Summary says "cleared or a payment plan is agreed" — omits "written" and "Finance Manager".
**Surety:** High — policy wording.
**Disposition:** **accepted** — tighten to match §4.4 exactly: "written payment plan" and note Finance Manager lifts it. *(Applied below.)*

---

## Changes applied after second opinion

**Only Point 5 accepted as a wording fix (Points 2 and 3 already resolved/verified):**

Original (largest exposure):
> …no new credit orders until cleared or a payment plan is agreed.

Revised:
> …no new credit orders until the cause is cleared or a **written** payment plan is agreed; only the Finance Manager may lift the hold (section 4.4).

No figure changed. Sources line unchanged.
