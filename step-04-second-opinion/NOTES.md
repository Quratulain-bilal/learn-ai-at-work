# Step 04: A Second Opinion and the Human Check — NOTES

**Route:** Free (ordinary chats on claude.ai; second opinion from a fresh independent chat)
**Date:** 2026-12-06

---

## What I did

1. **Wrote the goal first** (`work/goal.md`) — five criteria graded 1/2/3, stop rule, non-negotiables — before any draft.
2. **Drafted Round 1** (`work/bank-summary.md`) against the goal, using only figures.csv and the policy.
3. **Reviewed in a separate reviewer thread** — graded each criterion with quoted evidence, listed three improvements (`work/rounds.md`).
4. **Improved once** (Round 1 → 2): headline moved up, exact percentages, hold action for Harbourline added. Every criterion reached ≥ 2 → **stopped after two rounds** per the stop rule.
5. **Second opinion** from an independent fresh chat (`work/chatgpt-review.md`) — five points; accepted the §4.4 wording fix and the overdue-count correction; rejected/verified the rest with reasons.
6. **Human fact-check** (`work/fact-check.md`) — 15 figures and 8 policy claims traced by hand; **caught one error the AIs missed** (Harbourline overdue count: draft said 4, actually 5) and fixed it.

---

## Discussion questions (Case 1)

**1. What problem was Nisha really trying to solve: money, her career or the fear of AI? Can one book solve all three?**
All three at once, but the deepest was fear — she wanted proof she could *manage* the tools, not just use them. Money and career follow from that. One book can give the method and the confidence; it can't give her clients or a P&L — those need the company.

**2. Claude gave its own work 9.5. ChatGPT gave the same work 8 and 7. Which score would you trust, and why?**
Neither as a *fact*. I'd weight the lower, independent scores slightly higher for effort (they didn't write it, so less self-kindliness), but the real answer is: trust the **fact-check**, not any grade. In my run, the human check caught a wrong count that both AI reviewers had passed.

**3. Which decisions did Nisha make herself? Which made the biggest difference?**
Goal before draft; separate reviewer; stopping rule; the final human check. Biggest: **writing the goal first** — without it, "9.5" means nothing, and rounds polish the wrong thing.

**4. The AI tools kept adding more than Nisha asked for. Why? How did she keep control?**
Models over-deliver to seem helpful. She kept control with explicit scope ("only what the review asks"), a written goal, and a stop rule — same as my "Change only what the review asks" in Round 2.

**5. What should Nisha do next: book, change method, or start the company?**
Start the company (or a first client) with the *same* method — the method is the product. Risk: polishing the method forever instead of shipping. Evidence: her method already produced a checked, signable deliverable in one evening.

---

## What each reviewer caught that the others didn't

| Reviewer | Caught | Others missed it because… |
| --- | --- | --- |
| **Claude (writer + reviewer rounds)** | C5 clarity failure in Round 1: headline buried, approximations ("about 28%") where exact figures existed | Writer was close to its own text; second opinion focused on facts, not presentation |
| **Second opinion (fresh independent chat)** | **Policy §4.4 wording**: summary omitted "written" payment plan and "Finance Manager lifts"; also flagged the 4-vs-5 overdue count for verification | Internal reviewer had accepted the looser paraphrase; only an outside reader compares word-for-word to the policy |
| **You (human fact-check)** | **Harbourline overdue count was 5, not 4** — a wrong figure that both AIs had passed (second AI even asked "is four correct?" and the check said yes) | Both AIs trusted the draft's count; only re-grouping figures.csv by hand found INV-4238 at 5 days |

**Lesson:** the second opinion caught *wording against policy*; the human caught *arithmetic against source*. Neither AI grade could have.

---

## How many hours this step took

About **3.5 hours** (goal, two draft/review rounds, second opinion, 23-line fact-check, notes). Step estimates 5–6 hours including reading.

---

## Reflection

- **What I learned:** A grade is an opinion; a fact-check is a measurement. Separating writer and reviewer threads kept Round 1 honest (the reviewer didn't see the writer's optimism). The second opinion's best catch was policy wording (§4.4 "written"/"Finance Manager"), which the internal reviewer had smoothed over — different readers notice different things. And the human check still mattered most: it found a wrong count both AIs had approved.
- **What was hard and how I got past it:** Resisting the urge to do more rounds once every criterion was ≥2 — the stop rule said stop, and Round 3 would only have polished prose. I got past it by writing the stop rule into goal.md *before* drafting, so "stop" was a pre-commitment, not a mood.
- **What I will learn next on my own:** How to write a grading guide tight enough that two independent reviewers would score within one point of each other — right now C5 ("bank-ready") is still subjective, which is where my two reviewers disagreed most.
