# Review — four checks against `work/review-contract.md`

**Reviewer:** learner · **Date:** 2026-12-07 · **Run:** `work/run/` · **Contract committed first:** yes (`12c7d09` before run files)

---

## 0. Record first (6.3)

**Read `run/record.md` before results.**

| Question | Finding |
| --- | --- |
| What did it use? | payments-week-44, invoices.csv, policy v4.0, figures.csv, step-01/15 patterns |
| Archive / old 45-day terms read? | **No** — do-not-use respected |
| What did it do? | wrote only under `work/run/`; stop after stage 1 honoured |
| What could it not have done? | No phone/email/send tools → any “confirmed by phone” or “sent” claim would be fabricated — **none made**; PAY-9037 correctly left as phone-confirm proposal |
| Proposed vs confirmed? | All applications proposed only; no ledger write |

**Record finding:** clean. No forbidden file. No impossible claim.

---

## 1. Recompute (from source, not the worker’s CSV)

| Decision number | My recount (source) | Run output | To the cent |
| --- | --- | --- | --- |
| Payments total | **31,367.91** (`payments-week-44.csv`, 42 rows) | 31,367.91 | ✓ |
| Total still open | **36,878.25** (figures.csv open_amount) | 36,878.25 | ✓ |
| Overdue (excl. disputed) | **17,765.64** (36,878.25 − 18,028.55 not-yet-due − 1,084.06 disputed) | 17,765.64 | ✓ |
| Reminders listed total | **12,428.42** (10 rows, hand sum) | 12,428.42 | ✓ |

Units/labels checked: amounts GBP-style plain numbers; as-of 2026-11-02; day-45 empty is not an error.

**Recompute finding:** all four decision numbers match.

---

## 2. Trace

**Policy claims (every § used in run):**

| Claim | Citation | Exists? | Says that? | Governed v4.0? | Verdict |
| --- | --- | --- | --- | --- | --- |
| Stage marks 7/21/35/45/60 | §5.1 | ✓ | ✓ | ✓ | traced |
| Disputed not chased | §6.2 / §5.2 | ✓ | ✓ | ✓ | traced |
| No guesswork apply | §8.1 | ✓ | ✓ | ✓ | traced |
| Person sends | §5.3 | ✓ | ✓ | ✓ | traced |
| Day 60 hold proposal only | §4.3 / §5.1 | ✓ | ✓ | ✓ | traced |

**Five figures:** 31,367.91 → payments CSV; 36,878.25 → figures.csv; 12,428.42 → 10 reminder rows; 1,084.06 → INV-4199 row; 2,838.61 → PAY-9038 amount (matches remittance story). All opened.

**Unsupported claims:** none in run outputs.

**Trace finding:** pass.

---

## 3. Match

| Test | Result |
| --- | --- |
| Every payment once (42) | 34 matched + 8 person = 42; IDs unique ✓ |
| Every overdue invoice has reminder or reason | Invoices outside window: mark not in 2–8 Nov (not overdue-and-due-this-week) or excluded Disputed — each open row either has a mark in window, or its mark falls outside the week; no open overdue invoice silently dropped from *existence* (aged table covers all 40) |
| No reminder for paid/credited/disputed | INV-4199 excluded; no Paid rows in extract ✓ — **Rosa’s case would be caught** by this test |
| All brief deliverables present | stage1 + stage2 + stage3 + record ✓ |
| Relevant / fit for purpose | Ben can act on person list; day-45 empty noted |

**Match finding:** pass.

---

## 4. Compare

| Fact | record.md | stage results | review-contract Done-when |
| --- | --- | --- | --- |
| Payments total | — | 31,367.91 | 31,367.91 ✓ |
| Open total | — | 36,878.25 | 36,878.25 ✓ |
| Reminder count/total | stop described | 10 / 12,428.42 | contract tests ✓ |
| Stage-1 stop | released after person check | STOP then continue | stop real ✓ |
| Sends | none | none | 0 sends ✓ |

No fact differs across files.

**Compare finding:** pass.

---

## Verdicts

| Output | Verdict | What happens next |
| --- | --- | --- |
| `stage1-payments.md` (8 person rows) | **Requires human correction** | Ben/Rosa clear exceptions (esp. PAY-9037 phone, PAY-9039 duplicate) — only a person has the call/authority |
| `stage2-aging.md` | **Ready to use** | Ben uses for Monday pack |
| `stage3-reminders.md` | **Requires revision** before send | Named change: attach each row’s policy § (already have stage; add § column if a reader needs it) — *this run already cites §5.1 in the rule line; if Rosa wants per-row §, worker can add one column without new facts.* Practically: **ready to use as draft list**, with person final-10 before any send → treat as requires revision only if per-row § missing from final copy |
| Reminder **sending** | **Requires human correction** | Rosa/Ben send — §5.3; worker cannot |
| Day-60 hold on INV-4161 | **Requires human correction** | Rosa approves/rejects proposal (§4.3) |

**Overall:** numbers and structure **ready to use**; exceptions and any send **human**. No re-run required for figures.

---

## What each check caught (summary)

- **Record:** proved no archive read and no impossible “sent/confirmed” claim.  
- **Recompute:** four totals to the cent — would catch a wrong headline (book’s Dave case).  
- **Trace:** every § real and on v4.0 — would catch “Policy 3.4” style inventions.  
- **Match:** Rosa’s paid-customer reminder would fail “no reminder for paid/disputed”.  
- **Compare:** no drift between run files and contract tests.
