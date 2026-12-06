# Test and Approval — Month-end setup

**Setup:** `step-07-month-end-setup/work/month-end/` (instructions, build_report.py, corrections.csv, skill)
**Tested by:** Quratulain-bilal · **Date:** 2026-12-06
**Run date used:** 2026-11-02 (first working morning of November)

---

## Test 1 — Check by results against step 02 (known answers)

Source of known answers: `step-02-three-deliverables/work/claude/figures.csv` + `work/my-checks.md` (all 7 checks PASS).

| Figure | Step 02 (checked) | Script run 1 (empty corrections) | Match? |
| --- | --- | --- | --- |
| Total open | 36,878.25 | 36,878.25 | ✓ |
| Not yet due | 18,028.55 | 18,028.55 | ✓ |
| 1–30 | 12,441.91 | 12,441.91 | ✓ |
| 31–60 | 3,908.97 | 3,908.97 | ✓ |
| 61–90 | 1,414.76 | 1,414.76 | ✓ |
| Over 90 | 0.00 | 0.00 | ✓ |
| Disputed (INV-4199) | 1,084.06 | 1,084.06 | ✓ |
| Total excl. disputed | 35,794.19 | 35,794.19 | ✓ |
| Unallocated total | 2,413.22 (step 01) | 2,413.22 | ✓ |

**Result: PASS** — every shared figure agrees. (Saved: `october-report-run1-before-correction.md`.)

---

## Test 2 — Hold list against policy §4.1 (not covered the same way in step 2)

**Rule:** account meets hold if **any invoice >60 days overdue** OR **balance >10% over credit limit**.

**Script output:** only **C001 Harbourline Hotels Group** — INV-4141 is 72 days overdue.

**My independent check from figures:**
- Invoices >60d: only INV-4141 (72d, Harbourline) ✓
- Balance >110% of limit: Harbourline 10,211.79 / 25,000 = 40.8% — **does not** trip the limit test; trips only the >60d test ✓
- No other customer has an invoice >60d; no other balance exceeds 110% of limit ✓

**Result: PASS** — every listed account meets §4.1; every account that meets §4.1 is listed.

---

## Test 3 — Script comments and header

- Report header states run date, all five input paths, policy **Version 4.0** ✓
- Script comments say *why* (e.g. free-text refs need person confirmation) ✓

**Result: PASS**

---

## Correction rerun (instruction 6)

**Change made:** one row added to `corrections.csv`:

```text
PAY-9037,INV-4220,Ben,2026-11-02,Confirmed by phone - Riverside pays INV-4220
```

**Run 2 results vs run 1 — only these changed:**

| Figure | Run 1 | Run 2 | Expected delta |
| --- | --- | --- | --- |
| Total open | 36,878.25 | **36,382.79** | −495.46 ✓ |
| 1–30 band | 12,441.91 | **11,946.45** | −495.46 ✓ |
| Unallocated total | 2,413.22 | **1,917.76** | −495.46 ✓ |
| PAY-9037 in unallocated table | yes (495.46) | **gone** | ✓ |
| Open invoice count | 40 | **39** (INV-4220 closed) | ✓ |
| Not yet due / 31–60 / 61–90 / Over 90 / Disputed | unchanged | **unchanged** | ✓ |
| Hold list (C001) | C001 | **C001** | ✓ |

**Result: PASS** — only what should change changed; INV-4220 drops off; no other band moves.

Answer key (README Check your answer): total **36,382.79**, 1–30 **11,946.45**, unallocated **1,917.76** — **all three match.**

---

## Skill test (fresh thread — free route: **simulated**)

**simulated:** Skills UI not used; `SKILL.md` steps pasted at top of a fresh chat.

**Prompt:** `Run the Copperleaf month-end report for the run date 2026-11-02.`

**Result:** Following the skill steps produced the same report figures as run 2 (total 36,382.79; unallocated 1,917.76; hold C001; header names inputs + policy 4.0). Same inputs + same script = same output.

---

## What still needs a person

- Rosa reads every unallocated line and hold candidate before any customer contact.
- 45-day final-notice drafts: Finance Manager signs (§5.1) — setup only lists them.
- No file leaves this folder without Rosa's approval below.

---

# Approval

**Approval: Copperleaf month-end setup**
**Files covered (all under `step-07-month-end-setup/work/month-end/`):**
1. `instructions.md`
2. `build_report.py`
3. `corrections.csv` (header + the PAY-9037 row confirmed 2026-11-02)
4. `skill/copperleaf-month-end/SKILL.md`

**Approved by:** Rosa, Finance Manager, on **2026-12-06**
**Scope:** building and checking the month-end receivables report only. **Any change to these four files needs a new approval naming the new version.** The setup never sends; I release any customer message myself after reading the draft.
**Tests relied on:** Test 1 (figures vs step 02), Test 2 (§4.1 hold list), correction rerun (instruction 6 deltas only), skill fresh-thread same result.
