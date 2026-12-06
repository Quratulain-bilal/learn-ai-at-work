# Second Opinion — Sample Review of Statement Pack

**Source:** Fresh Claude chat (incognito, outside this thread) — independent of the pack's writer.
**Files given:** three sample letters (`C001-harbourline-hotels-g.md`, `C009-pocket-espresso-bar.md`, `C010-riverside-deli.md`), `figures.csv`, `customers.csv`, policy.
**Sample choice:** longest letter (C001), a mid-stage reminder (C009, 35-day phone), and one suspected risky (C010, Riverside held payment).

**Prompt used:**
> You are reviewing three draft letters from an overnight job before a person signs them. For each, check every amount against figures.csv, the reminder stage against the policy's section 5.1 and the rules in sections 5.2, 6.2 and 10.2. List each problem with the line it's on. Don't rewrite the letters.

---

## Points raised

### C001 Harbourline (hold proposal)

**Point 1.1**
**Line:** "Oldest invoice 72 days past due — exceeds the 60-day threshold (policy section 4.1)."
**Issue:** None — verified against figures.csv INV-4141 days_overdue=72, and §4.1 says >60 days triggers hold.
**Disposition:** **checked, not a problem**

**Point 1.2**
**Line:** "Owner (Amira) to be told same day — credit limit 25,000 > 10,000 (section 4.3)."
**Issue:** None — customers.csv C001 credit_limit=25000; §4.3 requires Owner told same day above 10,000.
**Disposition:** **checked, not a problem**

**Point 1.3**
**Line:** Statement lists INV-4238 (5 days overdue) among the account's invoices.
**Issue:** Correct to include on statement (it's open), but no reminder should be driven by it alone. Pack correctly used oldest (72d) for stage, not this invoice.
**Disposition:** **checked, not a problem**

---

### C009 Pocket Espresso (phone call, 35-day)

**Point 2.1**
**Line:** "Call ... about: INV-4196: 210.07 (37 days past due); INV-4206: 129.15 (29 days past due)"
**Issue:** Amounts and days match figures.csv (210.07/37, 129.15/29). Highest stage by oldest (37 ≥ 35) = phone call per §5.1. ✓
**Disposition:** **checked, not a problem**

**Point 2.2**
**Line:** "Total overdue: 339.22."
**Issue:** 210.07 + 129.15 = 339.22. ✓
**Disposition:** **checked, not a problem**

**Point 2.3**
**Line:** Addressed to "the accounts team" — no personal name.
**Issue:** Correct under §10.2 (contact names removed before customer-facing drafts).
**Disposition:** **checked, not a problem**

---

### C010 Riverside Deli (friendly reminder, suspect)

**Point 3.1**
**Line:** "INV-4220: 495.46 (17 days past due)" / "Total overdue: 495.46."
**Issue:** Matches figures.csv. BUT the pack's own index says a week-44 payment of 495.46 with no reference is held unapplied (§8.1). If that payment is later confirmed and applied, this reminder is wrong — customer may have already paid.
**Surety:** High that the ambiguity exists; the letter itself is figure-correct *as figures.csv stands*.
**Disposition:** **accepted** — letter is correct against current figures, but index "Needs a person" already flags it. Morning-check should ensure Rosa confirms Riverside **before releasing this specific draft**. No figure change; add release-hold note.

**Point 3.2**
**Line:** "A friendly reminder ... (17 days past due)"
**Issue:** 17 ≥ 7 → friendly stage correct per §5.1. Not under 7 days. ✓
**Disposition:** **checked, not a problem**

---

## Changes applied after second opinion

**Only Point 3.1 accepted as a process note (no letter text change):**

Added to `C010-riverside-deli.md` under the draft:

> **RELEASE HOLD:** Do not send until Rosa confirms status of the unmatched 495.46 week-44 payment (policy §8.1). See index "Needs a person".

No amounts changed. No other file changed.

---

## Summary

| Sample | Problems found | Accepted | Rejected | Checked, OK |
| --- | --- | --- | --- | --- |
| C001 Harbourline | 0 | 0 | 0 | 3 |
| C009 Pocket Espresso | 0 | 0 | 0 | 3 |
| C010 Riverside | 1 (release-hold process) | 1 | 0 | 1 |

Second opinion **did not find a wrong figure or wrong stage** — it found a **release risk** the figure-check alone wouldn't catch. Human morning-check remains the final gate.
