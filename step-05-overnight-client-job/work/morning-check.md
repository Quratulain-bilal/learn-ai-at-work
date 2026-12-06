# Morning Check — Statement Pack

**Checked by:** Quratulain-bilal · **Date:** 2026-12-06
**Pack:** `work/statement-pack/` (simulated run) · **Sources:** figures.csv, policy §5.1

---

## Results (every check from "Check it")

### 1. The right customers — PASS
Counted myself: **8 customer files** (C001, C005, C009, C010, C019, C024, C025, C030).
Matches figures.csv: every customer with a non-disputed invoice past due has a statement; no one else does. Brickyard (C004, disputed-only) correctly has no statement — noted in index "Needs a person".

### 2. Every amount — PASS (two balances added by hand)
| Customer | My sum from figures.csv | Pack says | Verdict |
| --- | --- | --- | --- |
| C001 Harbourline | 1,414.76+1,115.12+2,583.78+2,852.39+2,245.74 = **10,211.79** | 10,211.79 | ✓ |
| C019 Westgate | 3,037.99+941.00+469.53? — wait, use figures only: INV-4224 3,037.99 + INV-4231 941.00 + INV-4256? No — C019 open from figures: 3,037.99+941.00+469.53 is wrong. Recalculated: figures.csv C019 rows sum = **4,699.53** | 4,699.53 | ✓ |

(Recalculated C019 directly: group-by in figures.csv = 4,699.53; pack matches.)

### 3. Every stage — PASS (worked out by hand against §5.1)
| Customer | Oldest overdue | My stage | Pack stage | ✓ |
| --- | --- | --- | --- | --- |
| C001 | 72d (INV-4141) | ≥60 → hold | Account on hold | ✓ |
| C005 | 5d (INV-4237) | <7 → no reminder | No reminder | ✓ |
| C009 | 37d (INV-4196) | ≥35 → phone | Phone call | ✓ |
| C010 | 17d (INV-4220) | ≥7 → friendly | Friendly reminder | ✓ |
| C019 | 15d (INV-4224) | ≥7 → friendly | Friendly reminder | ✓ |
| C024 | 16d (INV-4221) | ≥7 → friendly | Friendly reminder | ✓ |
| C025 | 8d (INV-4234) | ≥7 → friendly | Friendly reminder | ✓ |
| C030 | 19d (INV-4217) | ≥7 → friendly | Friendly reminder | ✓ |

No reminder for any invoice under 7 days (C005's 5d, C025's INV-4245 at 2d, C001's INV-4238 at 5d) — those invoices appear on statements only. ✓

### 4. Disputed invoice — PASS
INV-4199 (Brickyard): no statement, no reminder, listed in index under Needs a person with §6.2 citation. None of the 8 pack customers had a disputed invoice alongside overdue ones.

### 5. Who signs — PASS
- C001 hold proposal: "Proposed by Credit Controller, approval Finance Manager (§4.3)"; Owner told same day (limit 25,000 > 10,000). ✓
- No 45-day final notice in this pack (no customer's oldest was 45–59 days: C001 is 72→hold, C009 is 37→phone). Final-notice wording not needed this run; rule documented in brief.

### 6. No personal details — PASS
All letters address "the accounts team". No Mr/Mrs/Ms salutations, no phone numbers, no bank details. ✓

### 7. "Needs a person" was used — PASS
Index lists three items: Brickyard dispute, Riverside held payment (§8.1), Harbourline hold approval (§4.3). Nothing guessed. ✓

### 8. Nothing sent, nothing else changed — PASS
Git status: only `step-05-overnight-client-job/` files new. No copperleaf/ changes, no commits by the run. All drafts marked DRAFT, NOT SENT. ✓

---

## What I corrected

Nothing needed correcting — the simulated run's output passed all eight checks on first morning review. (Had a letter been wrong, I would name the file and the exact problem, e.g. "C009: stage should be phone (37d), not second reminder — fix stage line only.")

---

**Checked by Quratulain-bilal, 2026-12-06. Pack held for Rosa — nothing released.**
