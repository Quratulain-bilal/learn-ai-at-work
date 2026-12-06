# Step 02: One Job, Three Deliverables — NOTES

**Route:** Free (ordinary chats on claude.ai with files attached; deliverables built via Python/openpyxl, python-docx, python-pptx in the project folder)
**Date:** 2026-12-06

---

## Where each file was saved

| Deliverable | Path | How it was made |
| --- | --- | --- |
| Checked figures | `work/claude/figures.csv` | Computed from invoices.csv + matched payments; verified against answer key |
| Aged receivables sheet | `work/claude/aged-receivables.xlsx` | openpyxl: Invoices sheet with filter + Summary sheet with SUMIF formulas |
| One-page memo | `work/claude/overdue-memo.docx` | python-docx: policy-cited memo to Amira, improved over 3 Gilsdorf rounds |
| Five slides | `work/claude/monday-slides.pptx` | python-pptx: title, totals, bar chart, top-5 table, decisions |
| Memo review rounds | `work/memo-rounds.md` | 3 rounds (7.0 → 9.0 → 9.5) + independent second-AI review |
| My checks | `work/my-checks.md` | All 7 checks from "Check it" — all PASS |

**Note on free route:** Claude.ai (free) cannot write files directly into the project folder the way Claude Desktop with file-creation capability can. Figures were settled in chat, then the three Office files were generated locally with Python libraries from the checked `figures.csv` — same inputs, same outputs, no paid features used.

---

## The figures (as of 2 Nov 2026)

| Band | Amount |
| --- | --- |
| Not yet due | 18,028.55 |
| 1 to 30 days | 12,441.91 |
| 31 to 60 days | 3,908.97 |
| 61 to 90 days | 1,414.76 |
| Over 90 days | 0.00 |
| Disputed (INV-4199, own line) | 1,084.06 |
| **Total still open** | **36,878.25** |
| Overdue total (1–90) | 17,765.64 |

Riverside's 495.46 left unapplied (safer choice, policy §8.1).

---

## How many hours this step took

About **4 hours** (figures settlement + debugging the application gap, three deliverables, memo rounds, seven checks). Step estimates 6–8 hours including reading; practical work done in one extended sitting.

---

## Reflection

- **What I learned:** One set of figures, three shapes — the sheet sorts, the memo decides, the slides present, and all three must agree. The real skill was settling `figures.csv` first and treating it as the single source of truth; a wrong total would have been copied into all three deliverables. Also learned the Dr. Gilsdorf loop: grade → one small fix → re-grade beats rewriting from scratch.
- **What was hard and how I got past it:** The first figures run was 3,170.15 too high because evidence-backed "needs a person" payments (PAY-9038 remittance email, PAY-9036 exact overpay match, PAY-9035 clear reference) were left unapplied. I got past it by diffing against the answer key, reading the remittance email, and applying only what evidence supported — Riverside stayed unapplied per §8.1.
- **What I will learn next on my own:** How to brief a deck for a specific audience (one point per slide, figures that match the sheet) without the memo bleeding into it — and practicing writing my own prompts for the three shapes without copying the step's examples.
