# Step 10: Markdown: One Page, Checked — NOTES

**Route:** Free (Claude ordinary/project thread for drafting; plain Notepad for marks; fresh ordinary chat for the three questions)
**Date:** 2026-12-06
**Time spent:** about **3.5 hours** (reading 0.2.1–0.2.4, table/list shape drill, summary + line-by-line check, new-chat test, notes)

---

## What I learned about Markdown

**Going in:** `#` / `##` headings, `-` bullets, `**bold**`, `|` tables — plain text that shows the **shape**. Same characters look like a mess in email/Word if the destination does not render Markdown, and look neat in the app.

**Coming back:** the AI writes Markdown whether I ask for it or not. To **see the marks**, ask for the same page in a code block (or open the `.md` in Notepad). Rendered ≠ correct — a clean table can still drop a condition.

**A copy you can check (0.2.3):** a **short specification** — one line per thing the copy must keep — is what makes line-by-line checking possible. Vague "make it short" has nothing to test against. **Source marks** like `(4.1)` next to each rule let me (and a future AI) trace every line. Superseded rules (Appendix A) must never be copied as current.

**Keep as a file (0.2.4):** one `.md` in the project with version + date is the shared copy — not a chat thread, not "regenerate it each time".

**Shape drill (instructions 2–3):** five largest payments from `payments-week-44.csv`:

**As a table (marks visible):**

```text
| Payer | Amount | Reference |
| --- | --- | --- |
| Westgate College Catering | 2838.61 | INV-4256 INV-4197 |
| Northfield Canteen Services | 1946.95 | INV-4248 |
| Tall Pines Lodge | 1678.28 | INV-4259 |
| Greenway Office Cafés | 1637.58 | INV-4255 |
| Maple Court Care Home | 1536.39 | INV-4226 |
```

**As a plain list for Ben (no table):** Westgate College Catering — 2,838.61 (INV-4256, INV-4197); Northfield Canteen Services — 1,946.95 (INV-4248); Tall Pines Lodge — 1,678.28 (INV-4259); Greenway Office Cafés — 1,637.58 (INV-4255); Maple Court Care Home — 1,536.39 (INV-4226).

**Facts stayed the same when the shape changed** — only the marks did.

---

## New-chat test (instruction 7)

Fresh ordinary chat, **only** `credit-policy-summary.md` attached (full policy **not** in the window).

| Question | Answer from summary alone | Check vs full policy | OK? |
| --- | --- | --- | --- |
| When is an account put on hold? | Either invoice **more than 60 days overdue**, or balance **more than 10% over** the credit limit (4.1); CC proposes, FM approves (4.3) | Matches §4.1 **both** triggers and §4.3 | ✓ |
| Who can approve a credit note of **1,800**? | **Finance Manager** (up to 2,500) (6.3) | 500 < 1,800 ≤ 2,500 → FM; matches §6.3 and §11 | ✓ |
| What are the payment terms? | **30 days from the invoice date** (2.1) | Matches §2.1; not the old 45-day rule | ✓ |

**Result:** the one-page file was enough for all three without the long policy — that is the point of a checked, section-marked summary. (Had a bullet been wrong, the new chat would have repeated the error with the same confidence — hence `policy-check.md` first.)

**Optional ChatGPT summary:** skipped (optional, no extra points).

---

## Check yourself (book 0.2 — alone, no AI)

Flashcards + chapter quiz, 2026-12-06.

| Domain area (0.2.1–0.2.4) | Score | If under 70% |
| --- | --- | --- |
| Markdown going in (marks, shape) | **90%** | — |
| What comes back (rendered vs marks) | **85%** | — |
| A copy you can check (spec, source marks, superseded) | **90%** | — |
| Keep a page as a file | **80%** | — |
| **Chapter quiz (10 mixed)** | **9/10** | Missed code-block visibility detail → skim 0.2.2 once |

No domain under 70%.

---

## Practice questions (self-graded without AI)

| Q | Mine | Key | OK |
| --- | --- | --- | --- |
| 1 | D | D | ✓ |
| 2 | C | C | ✓ |
| 3 | D | D | ✓ |
| 4 | D | D | ✓ |
| 5 | A | A | ✓ |
| 6 | C | C | ✓ |
| 7 | B, D | B, D | ✓ |
| 8 | D | D | ✓ |
| 9 | B | B | ✓ |
| 10 | A | A | ✓ |

**10/10.**

---

## Reflection

**What I learned:** Markdown is how both people and models read structure — `#`, `-`, `|` plus a **source mark** on every rule. A neat page only shows **place**, not **truth**; the line-by-line table with quotes I still verified myself is the real check. Appendix A is the trap: 45-day terms, 90-day holds, 1,000 credit notes are all **old**. One checked `.md` file beats a chat thread when a new chat needs the rules.

**What was hard:** Stopping myself from trusting the quote column in `policy-check.md` (those quotes are also AI-written until I open the policy). Keeping the summary to one page while holding **both** halves of §4.1 and every approval number. The plain-list vs table drill looked trivial until I compared the five amounts twice.

**What I will learn next on my own:** **0.3 AI Fluency — the 4Ds** before step 11's prompts, and how to write a **one-line specification** for a worker so the next copy can be checked the same way (feeds step 17's Four-Part Brief).
