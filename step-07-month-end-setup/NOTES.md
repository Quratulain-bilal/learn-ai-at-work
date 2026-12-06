# Step 07: One Setup for the Month-End — NOTES

**Route:** Free (skill install **simulated** by pasting SKILL.md steps; script run locally with Python)
**Date:** 2026-12-06
**Time spent:** about **6 hours** (reading Case 4, instructions + script, two runs, tests, approval, notes)

---

## Maine is step mein kya kiya (detail)

### 1. Setup ke 4 parts banaye (`work/month-end/`)

| Part | File | Kya karta hai |
| --- | --- | --- |
| Standing instructions | `instructions.md` | Inputs, matching rules (§8.1), aging, hold §4.1, 45-day stage, "never send" |
| Script | `build_report.py` | Arithmetic same har run — payments match/hold, bands, top-5, holds, 45-day list |
| Corrections | `corrections.csv` | Person-confirmed payment→invoice fixes; har run apply hoti hain |
| Skill | `skill/copperleaf-month-end/SKILL.md` | Steps: read instructions → run script → check totals → list unallocated/holds → stop → never send |

### 2. Run 1 — October (run date 2026-11-02), empty corrections

**Results (checked against step 02):**

| Figure | Run 1 | Step 02 | Match |
| --- | --- | --- | --- |
| Total open | 36,878.25 | 36,878.25 | ✓ |
| Not yet due | 18,028.55 | 18,028.55 | ✓ |
| 1–30 | 12,441.91 | 12,441.91 | ✓ |
| 31–60 | 3,908.97 | 3,908.97 | ✓ |
| 61–90 | 1,414.76 | 1,414.76 | ✓ |
| Over 90 | 0.00 | 0.00 | ✓ |
| Disputed | 1,084.06 | 1,084.06 | ✓ |
| Unallocated | 2,413.22 | 2,413.22 (step 01) | ✓ |

**Hold list check (§4.1, step 2 se alag test):** Script ne sirf **C001 Harbourline** diya — INV-4141 = 72 days > 60. Maine figures se independently confirm: koi aur invoice >60d nahi; koi balance 110% limit ke upar nahi. **PASS.**

**Saved:** `october-report-run1-before-correction.md`

### 3. Correction + Run 2

Ben ne Riverside ko phone kiya → PAY-9037 ("OCT STATEMENT") **INV-4220** pays confirm. Ek row `corrections.csv` mein:

```text
PAY-9037,INV-4220,Ben,2026-11-02,Confirmed by phone - Riverside pays INV-4220
```

**Dobara run — sirf ye badla:**

| Figure | Run 1 → Run 2 | Expected |
| --- | --- | --- |
| Total open | 36,878.25 → **36,382.79** | −495.46 ✓ |
| 1–30 | 12,441.91 → **11,946.45** | −495.46 ✓ |
| Unallocated | 2,413.22 → **1,917.76** | −495.46 ✓ |
| Baaki bands / hold / disputed | unchanged | ✓ |

**Answer key se match:** 36,382.79 · 11,946.45 · 1,917.76 — teeno sahi. INV-4220 open list se gaya (40→39 invoices).

### 4. Skill test (simulated)

Free route: Skills UI nahi — `SKILL.md` steps fresh chat mein paste kiye. Prompt: `Run the Copperleaf month-end report for the run date 2026-11-02.` → same script → **same figures** (run 2 ke barabar). Label: **simulated**.

### 5. Rosa approval (`work/test-and-approval.md`)

Naam ke saath: 4 files covered, date 2026-12-06, scope = report banane/check karne tak, **any change = new approval**, never send.

---

## Final assessment: four questions (Books for All charity) — my answers

### Part A. Is the work good? (2)

**Three checks before Amara approves:**

1. **Script re-run + total tie-out** (AI/tool): Chen's list total + Bilal's sorted total must equal the report's money-spent figure; share % recalculated from the same two numbers. *Owner: the setup itself, every run.*
2. **Person-without-AI spot check** (Bilal, no Claude): pick 10 random bank lines from the download, confirm books/other classification against the grant letter's definitions. *This is the human check.*
3. **Cross-document consistency** (Amara or Bilal, before send): document %, slides %, and the one source table must be identical — one number written once and referenced, not retyped.

**Would any catch van repairs?** Check 2 **would**, if the sample hit the $1,200 repair (definition says repairs = other costs). Check 3 **would not by itself** — both docs could still say 82% consistently wrong. Honest answer: **only the human classification check is guaranteed** if the sample includes that payment; better: **100% review of anything coded "moving" over $500** (person, no AI).

### Part B. Whose name is on it? (1)

- **From:** charity's own shared mailbox (e.g. `reports@booksforall.example.org`), **not** Bilal's personal address — so access is the charity's, not one volunteer's.
- **Bank access:** Bilal's credentials, **read-only** download of statements; the tool may read lines, **may not pay or transfer**. That must be a **setting** (bank portal role = view-only, or connector permission = read), **not** a sentence asking people to behave.
- **Setting vs sentence:** "the download account cannot initiate payments" is a setting; "please don't send payments" is only a sentence.

### Part C. Whose word does the worker take? (2)

**Amara's approval, word for word:**
> "Approved: Books for All monthly donor report for March 2027 — document `march-2027-donor-report.pdf` and slides `march-2027-slides.pdf`. Total spent $40,000.00; books share **79%** ($31,600.00). Open items: none. Send once from the charity mailbox to the twelve donors on the list."

**Who else may approve:** Bilal (treasurer) as named alternate, only in the same format (file + month + figure + open items), only from the shared channel/approval log — not a口头 "ok".

**If neither is there on the day:** the report **waits**. Do not send on schedule alone; next available approver sends with a one-line note to donors that the pack is a day late. Availability is not authority.

### Part D. The setup (3)

**1. Table (no projects on Team plan — design around it like Nisha):**

| Need | Part | What you put in it | Rules for this charity |
| --- | --- | --- | --- |
| Sort method books vs other | **Skill** `books-vs-other` | Grant-letter definitions, examples (fuel/van/driver = books; repairs = other), never invent a third bucket | Definitions only from the grant letter; ambiguous → "needs a person" list |
| Month's files | **Shared folder** `/charity/monthly/2027-03/` | bank-download.csv, chen-list.csv, corrections.csv, outputs | One folder per month; nothing lives only on Bilal's laptop |
| Sort + add 300 payments | **Script** `build_report.py` | Reads the two CSVs + corrections; writes totals and % | Same script every month; checked by results on known rows first |
| Report itself | **Artifacts from one run** (doc + slides) | One source table → both outputs; no retyped numbers | One run writes both; manual edits go to corrections.csv then re-run |
| Time it runs | **Scheduled task** first of month 07:00 | Runs script + drafts pack into the folder | Draft only; approval still required before send |

**2. Bank lines location:** not only on Bilal's laptop — copy to the **shared monthly folder** (or a shared drive the job can read) **before** the first-of-month run, via a standing calendar reminder the day prior. Why: the job must run without him; his disk is not an input the worker can reach.

**3. Van repairs found a week later — step by step:**
1. Bilal logs the correction: payment $1,200 → category **other** (not books), with grant-letter cite.
2. Fix lives in **corrections.csv** (or reclass file the script reads) — not only in last month's slides.
3. **Re-run** the script for March → books $31,600.00, share **79%**.
4. **New approval** naming the revised files and the 79% figure (Amara or Bilal per C).
5. Send **one** correction pack from the charity mailbox: "Please replace the March figures: books share is 79%, not 82%." Same recipients, same files' names with `-r1` suffix; both document and slides updated together — **never** only one.

### Part E. What stays with people? (1)

**Setup does:** download/read lines, classify by written rules, add, draft doc+slides, re-run after corrections, list ambiguous items, hold until approval.

**Person must:** confirm ambiguous classifications; sample-check without AI; approve by name (file + figure); send from charity mailbox; tell donors when something changes.

**Send by itself?** **No.** An 80% grant condition is a compliance claim; a wrong send reaches twelve funders including the $30k foundation. Draft + named approval costs minutes; a wrong send costs trust and possibly the grant. Same rule as Copperleaf §5.3.

### Part F. What your design still trusts (1)

1. **Trusts Bilal** to download statements honestly and to the shared folder on time — cost of stopping: hire or volunteer a second downloader + dual-control on the bank portal (~small cash + scheduling overhead for a five-person charity).
2. **Trusts the skill's definitions** to match the grant letter until someone re-reads it — cost of stopping: lawyer/foundation officer review every year before the skill is edited (hours + possible fees).

---

## Discussion questions (Case 4) — core answers

**1. 17 hours by hand — what did the setup remove/shorten/leave?**
Removed: re-typing figures into three places (same number written once). Shortened: matching (script) and drafting (skill+script → minutes). Left as was: Bilal's judgment on ambiguous lines, Amara's read-and-approve, the actual send. **Time was mostly in copy-paste and re-explanation, not in judgment** — that's what a setup should eat.

**2. Two parts, what breaks Wednesday without each?**
- **Shared drive folder:** files only on Hamza's laptop → Wednesday 9 a.m. nobody else can open the pack; stale copies multiply.
- **Corrections file:** someone fixes the figure only in slides → document keeps the wrong number (exactly what happened in the story). Without corrections.csv the fix evaporates next run.

**3. Rule behind both of Sana's stops? When is hand-fix right?**
Rule: **don't type a number the source doesn't support; don't change a figure outside the agreed path.** Hand-fix is right when a **person has confirmed** the correction and it goes into **corrections.csv + full re-run**, not when someone edits one output in place.

**4. What could each approver know?**
Nisha/Sana each: the pack files, the run's totals vs source, open items list, prior approval format. How: reading the report header + test-by-results + corrections log — **not** because Claude said "looks good."

**5. Hamza's test designed wrongly?**
Checking 20 matched pairs out of 3,395 only proves the happy path; it misses **systematic** errors (wrong column, wrong date window). Reconciliation approval needs **independent evidence**: control totals (count + sum of all lines) and a sample of **unmatched/exception** rows, not only matched ones.

**6. Friday evening — what to Walter Monday?**
Choose **send if READY** (report passes checks + named approval) at a **fixed monthly fee** (not per-hour — hours will fall again). Still could go wrong: a late bank line after the download → caught by the next morning's unallocated list / person before send. Who catches it: Bilal on the daily glance, or the approval step.

---

## Practice questions (self-graded without AI)

| Q | Mine | Key | OK |
| --- | --- | --- | --- |
| 1 | A | A | ✓ |
| 2 | A | A | ✓ |
| 3 | D | D | ✓ |
| 4 | B, D | B, D | ✓ |
| 5 | B | B | ✓ |
| 6 | B | B | ✓ |
| 7 | D | D | ✓ |
| 8 | A, D | A, D | ✓ |
| 9 | B | B | ✓ |
| 10 | C | C | ✓ |

**10/10.**

---

## Check yourself (book round) — scores

*To fill after sitting solo (without AI):*

| Domain | Score | Re-read if <70% |
| --- | --- | --- |
| Domain 2: Output Evaluation and Quality Control | _(pending solo sitting)_ | |
| Domain 4: Workflow Design and Integration | _(pending solo sitting)_ | |
| Domain 5: Configuration and Knowledge Management | _(pending solo sitting)_ | |
| Domain 6: Responsible Use, Data Protection, and Governance | _(pending solo sitting)_ | |

---

## Defence (milestone 1) — outline for recording

*(Link to recording to be added when recorded — privacy checklist first.)*

**5-minute outline:**
1. **Show the setup running:** `python build_report.py 2026-11-02` → october-report.md opens with header + totals (1 min).
2. **Trace one figure:** total open 36,382.79 = sum of band rows + disputed; INV-4220 gone after corrections row from Ben's phone call (1.5 min).
3. **One thing it may never do:** send a customer message — skill step 5 + instructions rule 9 + no send tool; verified by reading footer "DRAFT" on the report (1 min).
4. **One change I made to Claude's output:** matching logic initially left multi-invoice refs and overpays wrong; I corrected the script's apply-up-to-open + leftover-to-unallocated behavior until totals matched step 02 (1.5 min).

---

## Optional: in your own field (made-up example)

**Job that repeats:** monthly branch cash summary for a fictional retail chain (synthetic data only).

**Standing instructions (short):** Inputs = till CSV + safe-count sheet (shared folder); rules = variance >50.00 flagged, no personal names in output, draft only; never = never email the summary from the tool.

**Test by results:** last month's known total cash 12,480.00 — re-run script on that month's files; if total ≠ 12,480.00, stop. Sample five tills whose counts I already re-added by hand.

---

## Reflection

**Jo seekha:** Ek recurring job = **project instructions + skill + script + corrections file**. Script ko "calculator ki tarah" check kiya — jin answers ko pehle se jaanta tha (step 02), unse compare; code padhna nahi pada. Corrections file ka matlab: haath ki fix agla run bhi dekhti hai — chat mein "theek kar do" next month gayab ho jata hai. Approval **naam + file + figure** ke saath warna "Approved" ka koi pata nahi kis version pe tha.

**Jo mushkil tha:** Payment matching ka logic — exact amount match pehle nahi baitha tha (partial, overpay, multi-invoice references). Answer key (36,878.25 / 2,413.22) tak tab pahuncha jab "apply up to open, leftover unallocated" wala rule likha; phir run 1 match hua. Doosra: correction ke baad **sirf** 495.46 wala farak — har band ka unchanged rehna bhi test tha, sirf total nahi.

**Jo agla seekhunga (apne aap):** Script ko "check by results" se aage — small unit fixtures (chhota CSV jiska answer pehle likha ho) ta har naye rule pe pehle test chale, warna har run pe answer key dhundhna padta hai. Aur milestone defence ka recording practice — outline ready hai, ab actual 5-minute take chahiye.
