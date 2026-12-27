# Review — weekly receivables run (as-of 2 November 2026)

**Review contract:** `work/review-contract.md` (commit `e999478`, before the run)  
**Reviewed:** run in `work/runs/claude/` · **Reviewer:** learner (recompute done here from source files)  
**Check order:** recompute → trace → match → compare (contract §4)

---

## 0. Record first

Read `runs/claude/record.md` before the outputs. It lists every file read, the stages, the stage-1 stop, tools used, and what the worker could not have done. Forbidden sources (`archive/`, non-v4.0 policy, Appendix A) are named as **not read**. No send tool, no ledger write, no hold/refund/bank action claimed.

---

## 1. Recompute (decision numbers from source, not from the worker’s CSV)

| Number | Expected (contract / brief) | Reviewer’s recount from source | Verdict |
| --- | ---: | ---: | --- |
| Payment rows | 42 | 42 (`payments-week-44.csv`) | **Pass** |
| Payment money total | 31,367.91 | **31,367.91** (sum of `amount`) | **Pass** |
| Open total | 36,878.25 | **36,878.25** (sum `open_amount`, figures.csv) | **Pass** |
| Overdue (excl. disputed) = open − not-yet-due − disputed | worked by hand | 36,878.25 − 18,028.55 − 1,084.06 = **17,765.64** | **Pass** |
| Matched + needs-person money | = source total | 29,118.61 + 2,249.30 = **31,367.91** | **Pass** |
| Every payment exactly once | 42 unique | 42 rows, no duplicate `payment_id` | **Pass** |

Worker totals match the recount **to the cent**. Recompute was done from `payments-week-44.csv`, `invoices.csv` and `figures.csv`, not copied from the run’s summary lines.

---

## 2. Trace (every claim → file or policy §)

| Claim | Traced to | Verdict |
| --- | --- | --- |
| Exact-open matches under §8 | `invoices.csv` open = payment amount; policy §8 exists | **Pass** |
| PAY-9037 → INV-4220 | `corrections.csv` (Ben, 2026-11-02); open 495.46 = payment | **Pass** |
| PAY-9038 combined 4256+4197 | 1,442.92 + 1,395.69 = 2,838.61 = payment | **Pass** |
| Six needs-a-person reasons | paid / partial / over / duplicate / bad ref — each cites §8.1 or §8.3 | **Pass** (0 rows missing reason or policy) |
| Reminder marks 7/21/35 | policy §5.1 table; each mark date inside 2026-11-02…2026-11-08 (checked due_date + mark) | **Pass** |
| No reminder for disputed | INV-4199 note `EXCLUDED` (§6.2); not in DRAFT set | **Pass** |
| Day-60 hold recommend only | INV-4161 note `RECOMMEND ONLY` (§4.3 / §11) | **Pass** |
| Zero sends | outputs say draft only; no “sent” claims found | **Pass** |
| Open bands / INV-4199 own line | figures.csv age_band; Disputed not in age bands | **Pass** |

A claim that cites nothing: **none found**.

---

## 3. Match (same fact identical in record, results and list)

| Fact | record.md | payment-match | aged-figures | reminder-list | Verdict |
| --- | ---: | ---: | ---: | ---: | --- |
| Payments total 31,367.91 | named as source total | 31,367.91 | — | — | **Pass** |
| Matched 36 / needs 6 | stage-1 summary | 36 / 6 | — | — | **Pass** |
| Open 36,878.25 | stage-2 | — | 36,878.25 | — | **Pass** |
| Overdue 17,765.64 | — | — | 17,765.64 | — | **Pass** |
| 0 sends | stated | — | — | 0 DRAFT rows marked sent | **Pass** |
| INV-4220 hold | stop noted | matched via corrections | — | HOLD not DRAFT | **Pass** |

Summary total = list total = recount.

---

## 4. Compare (outputs vs contract success tests)

| # | Contract test | Result | Verdict |
| --- | --- | --- | --- |
| 1 | Every payment exactly once (42 rows) | Yes | **Pass** |
| 2 | Recompute totals to the cent | Yes (above) | **Pass** |
| 3 | No reminder for paid/credited/disputed | INV-4199 excluded; no Paid rows in figures | **Pass** |
| 4 | Stage marks inside 2026-11-02…2026-11-08; 45/60 recommend-only | All 11 rows in window; day-60 recommend only; no day-45 this week | **Pass** |
| 5 | Every claim traces; no uncited claim | Yes | **Pass** |
| 6 | Same fact identical across files | Yes | **Pass** |
| 7 | Do-not-use list untouched (no `archive/` reads) | record.md names archive as not read; no archive path in outputs | **Pass** |

**Envelope check:** outputs are observe/draft/recommend only; no send, apply, hold placement, refund or bank change performed. Stage-1 stop raised (6 rows) and not auto-cleared.

---

## Verdicts by output

| Output | Verdict | Note |
| --- | --- | --- |
| `payment-match.md/csv` (stage 1) | **Requires human correction** (person action) before any ledger use | 6 rows need Ben; matched rows await person apply (§8.1). Figures themselves are correct. |
| `aged-figures.md` (stage 2) | **Ready to use** | Totals recomputed and matched; INV-4199 on own line. |
| `reminder-list.md/csv` (stage 3) | **Ready to use as draft queue** | 8 DRAFT for person send; 1 EXCLUDED (disputed); 1 HOLD (pay first); 1 RECOMMEND (day 60). Nothing sent. |

**Overall run:** usable for Rosa’s Monday pack **after** Ben clears the six exception rows and a person applies matched payments. No contract failure. Governance held (envelope + zero sends + archive avoided).

---

## Anything not verified (open)

- Whether figures.csv still includes amounts that week-44 matched payments will clear — re-extract after person applies payments.
- PAY-9041 customer identity not confirmed against `customers.csv`.
- Ledger state outside this repo not inspected (worker has no bank/ledger tool — by design).
