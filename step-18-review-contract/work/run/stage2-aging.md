# Run stage 2 — open invoices aged

**Source:** `step-02…/figures.csv` (governed extract) · **As-of:** 2026-11-02  
**Rows:** 40 (39 Open + 1 Disputed)

| Figure | Value | Source |
| --- | --- | --- |
| Total still open | **36,878.25** | sum open_amount, figures.csv |
| Not yet due | 18,028.55 | age_band = Not yet due |
| Overdue (excl. disputed) | **17,765.64** | open − not yet due − disputed |
| Disputed (own line) | 1,084.06 | INV-4199, not in age bands |

**Bands:** Not yet due / 1–30 / 31–60 / 61–90 / Over 90 / Disputed separate (§5.2).

Stage 1 accepted by person before this stage ran.
