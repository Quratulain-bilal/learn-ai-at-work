# Review Rounds — Bank Summary

**Goal:** `work/goal.md` · **Summary under review:** `work/bank-summary.md`
**Stop rule:** every criterion ≥ 2, or three rounds, whichever first.

---

## Round 1

**Reviewer:** Claude reviewer thread (separate from writer; did not see writer's grades)

| Criterion | Grade | Evidence quoted |
| --- | --- | --- |
| C1 Totals and bands | **2** | "Total open (excluding disputed) 35,794.19" and "Total still open 36,878.25" — bands add correctly; disputed shown separately. |
| C2 Largest exposure | **2** | "Harbourline Hotels Group owes 10,211.79… credit limit 25,000… roughly 41% of limit." Correct customer, balance and limit. |
| C3 Policy accuracy | **2** | Schedule matches §5.1 (7/21/35/45/60); hold at §4.1; §5.3 and §6.2 cited correctly. |
| C4 Figure fidelity | **2** | Spot-check: band totals and 36,878.25 match figures.csv; 10,211.79 matches customer total. |
| C5 Bank-ready clarity | **1** | Opens with title block, not a headline number in the first two lines; "about 28%" and "roughly 41%" are approximations a bank officer might want exact. |

**Three changes that would most improve it (in order):**
1. **C5:** Put the headline total and overdue figure in the first two lines — before the title block details.
2. **C5:** Replace approximations ("about 28%", "roughly 41%") with exact percentages (27.7%, 40.8%).
3. **C3:** Add the action due *now* for the worst account (Harbourline, oldest invoice 72 days → hold territory per §4.1/§5), which criterion C3 "exceeds" asks for.

**Overall Round 1: 9/15 (all criteria at 2 except C5 at 1).**

---

## Round 2

**Writer applied Round 1 changes 1, 2 and 3:** headline number moved to first two lines; approximations replaced with exact 27.7% / 40.8%; hold action for Harbourline added under largest exposure (§4.1).

**Reviewer:** Claude reviewer thread (re-grade)

| Criterion | Grade | Evidence quoted |
| --- | --- | --- |
| C1 Totals and bands | **2** | "Total open (excluding disputed) 35,794.19… Total still open 36,878.25" — unchanged, still correct. |
| C2 Largest exposure | **3** | "10,211.79 — 27.7% of all receivables… 40.8% of limit… past the 60-day threshold… section 4.1 places an account on hold." Exact, contextualised, action named — exceeds. |
| C3 Policy accuracy | **3** | "oldest by 72 days — past the 60-day threshold at which policy section 4.1 places an account on hold" — action due now for the worst account, tied to days overdue, cited. Exceeds. |
| C4 Figure fidelity | **2** | Re-checked: 27.7% = 10,211.79/36,878.25 ✓; 40.8% = 10,211.79/25,000 ✓; all band totals still match figures.csv. |
| C5 Bank-ready clarity | **2** | Opens "Customers owe 36,878.25 in total; 17,765.64 of that is overdue." Exact percentages, no approximations, one page. Meets. |

**Three changes that would most improve it (in order):**
1. **C1 (to reach 3):** Show the arithmetic for the disputed split at a glance (e.g. a single "35,794.19 + 1,084.06 = 36,878.25" line) so the bank officer doesn't add it themselves.
2. **C4 (to reach 3):** Name the exact figures.csv columns used in the Sources line (open_amount, age_band).
3. **C5 (to reach 3):** One sentence of trend context if figures.csv supports it — otherwise leave as is (do not invent).

**Overall Round 2: 12/15 (C2 and C3 at 3; C1, C4, C5 at 2).**

**Stop check:** every criterion ≥ 2 → **stop condition met.** (Round 3 not needed.)

---

## Final grades

| Round | C1 | C2 | C3 | C4 | C5 | Total |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 2 | 2 | 2 | 1 | 9/15 |
| 2 | 2 | 3 | 3 | 2 | 2 | 12/15 |

---

## Second opinion (after stop) — ChatGPT

Stop condition met at Round 2, so **no Round 3**. Instead the required independent second opinion was run in **ChatGPT** (separate app, saw only goal.md + bank-summary.md + figures.csv + policy — not these grades). Full findings and disposition: `chatgpt-review.md`.

ChatGPT did not grade against the criteria; it found **4 clarity/completeness problems** (disputed vs overdue headline, both §4.1 hold triggers, "places on hold" → proposal/approval, §6.2 same-account rule) and **verified all arithmetic independently**. All four accepted and applied to `bank-summary.md`; **no source figure changed**. Human fact-check re-run after: F16, P6b, P6c added.
