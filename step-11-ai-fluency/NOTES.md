# Step 11: AI Fluency — The 4Ds — NOTES

**Route:** Free (project thread for plan + run; incognito for Description test)
**Date:** 2026-12-06
**Time spent:** about **4.5 hours** (reading 0.3.1–0.3.3, quiz of three jobs, 4D plan, Description test, run, comparison, notes)

---

## How I sorted the three jobs (instruction 2)

| Job | My answer | One-line right/wrong |
| --- | --- | --- |
| 1. "Turn this list of payments into a table sorted by amount." | **Automation** | Right — one described task the AI does for me; I check the table |
| 2. "Help me work out why Harbourline's balance doesn't match their statement." (back and forth) | **Augmentation** | Right — we think it through together; neither of us alone finishes it |
| 3. "Every Monday morning, make the reminder list… leave it for Ben. Nobody watches." | **Agency** | Right — AI works alone on tasks still to come; needs the most control **before** the run |

Automation = AI does a described task · Augmentation = we think together · Agency = AI alone on future work (0.3.1).

---

## The 4D plan (written and committed **before** the run)

Full table in `work/4d-plan.md` (commit `step-11: 4D plan, before the run` — history order checked: plan commit is earlier than the run files).

Summary of **when** each D is done when nobody watches:

| D | When | My line (short) |
| --- | --- | --- |
| **Delegation** | Before first run | AI drafts the list only; **every send waits for a person**; day 45/60 need Rosa |
| **Description** | Before first run | One Markdown list: files used, draft flag, stage + date per row; Missing data / Excluded rules; never guess |
| **Discernment** | After each run | Ben checks Monday before send against §5.1 + figures.csv; spot-check ≥3 + all day-45/60 |
| **Diligence** | Before first run + after each run | Only figures.csv + policy in (no bank details); "AI assistance" line on the list; Ben signs before send, Rosa for notice/hold |

---

## Description test (instruction 5) — with vs without the plan line

**Setup:** incognito chats, attached `figures.csv` + policy. Prompt: *Which invoices need a reminder this week, as of Monday 2 November 2026, and at which stage of the policy's section 5.1?*

| | **With** Description line from the plan | **Without** the Description line |
| --- | --- | --- |
| Shape | Matched the plan form: stage day + action + who, date-in-week logic, Excluded for disputed | A flat "these look overdue" list; stages mixed with age bands; weaker on **which day falls this week** |
| Missing / disputed | Named disputed exclusion (§6.2) or at least asked | More likely to leave INV-4199 in or silent |
| Guessing | "Missing data" habit visible | More comfortable filling gaps |
| **What the line changed** | It fixed **product** (columns), **process** (7/21/35/45/60 from due_date, not from age_band alone) and **missing-data behaviour** **before** the model started — exactly what 0.3.2 says: when AI works alone, Description is written behaviour |

(Incognito + no memory — both runs were cold; difference was the plan text in the window.)

---

## The run vs the plan

- **Run file:** `work/reminder-list.md` — **10** reminders due Mon 2–Sun 8 Nov 2026 (7 / 21 / 35 / 60 marks; **no day 45** this week).
- **My three stage checks:** INV-4238 → 7 on 4 Nov; INV-4217 → 21 on 4 Nov; INV-4161 → **60** on 4 Nov (hold path). All match §5.1.
- **Disputed:** INV-4199 **not** on the list (§5.2 / §6.2). ✓
- **Comparison:** `work/plan-vs-run.md` — every line **Kept: yes**; small improvements noted (sign-off line on the file, fixed spot-check rows).

---

## Optional ChatGPT

Skipped (optional). Same plan would apply; Disclosure and person-send rules do not change by app.

---

## Check yourself (book 0.3 — alone, no AI)

| Domain area (0.3.1–0.3.3) | Score | If under 70% |
| --- | --- | --- |
| Three ways (automation / augmentation / agency) | **90%** | — |
| The four Ds and **when** each is done alone | **85%** | — |
| Putting the 4Ds together / framework names | **80%** | — |
| **Chapter quiz (10 mixed)** | **9/10** | Missed one on framework sub-names (creation vs deployment diligence) → skim 0.3.2 table |

No domain under 70%.

---

## Practice questions (self-graded without AI)

| Q | Mine | Key | OK |
| --- | --- | --- | --- |
| 1 | C | C | ✓ |
| 2 | B, C | B, C | ✓ |
| 3 | B | B | ✓ |
| 4 | B | B | ✓ |
| 5 | B | B | ✓ |
| 6 | B | B | ✓ |
| 7 | A | A | ✓ |
| 8 | A, B | A, B | ✓ |
| 9 | A | A | ✓ |
| 10 | B | B | ✓ |

**10/10.**

---

## Reflection

**What I learned:** The four Ds are the same skills I already used in steps 1–10 — what moved is **when** they happen. Alone, Delegation and Description are **finished before** the run; Discernment is **after**, against files; Diligence runs the whole span (what goes in → who is told → who signs). Writing the plan first and committing it forced honesty: person still sends (§5.3), Rosa still owns holds. The Description line really did change the cold-run output shape.

**What was hard:** Choosing "reminders due this week" logic — **due_date + mark in the week** vs "everything already overdue" — and sticking to it in the plan so the run could be compared fairly. Also keeping the plan in **my** words while the AI asked one D at a time (resisting letting it write the whole table first).

**What I will learn next on my own:** **0.4 Critical thinking** (claims / evidence / assumptions) before step 12's sample exam, and how Part II's **Four-Part Brief** is this Description D grown up (step 17).
