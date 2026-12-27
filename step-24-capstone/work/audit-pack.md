# Audit pack — Copperleaf weekly receivables run

**For:** Amira (Owner), via Rosa (Finance Manager) · **As-of:** Monday 2 November 2026  
**Job in one sentence:** The Receivables Worker matched week-44 payments, aged open invoices and drafted this week’s reminders from the governed brief — draft only, nothing sent — so a person can clear exceptions and Rosa can sign.

---

## Order of work (what came first)

| # | Step | File | Proof |
| --- | --- | --- | --- |
| 1 | Brief for this job | [`brief.md`](brief.md) | Commit **`e999478`** — *step-24: brief, KSoR, envelope and review contract, before the run* |
| 2 | Knowledge the worker answers from | [`ksor/`](ksor/) — five concepts, all `stable`, owner Rosa, approved 2026-12-07, policy v4.0 | Same commit `e999478` |
| 3 | What the worker may do | [`authority-envelope.md`](authority-envelope.md) | Same commit `e999478` |
| 4 | Checks agreed before any run | [`review-contract.md`](review-contract.md) | Same commit `e999478` — **before** anything in `runs/` |
| 5 | Role the worker holds | [`role-contract.md`](role-contract.md) | Same commit `e999478` |
| 6 | The run | [`runs/claude/`](runs/claude/) | After `e999478` in History |

History order is the proof: contract commit date comes before run files.

---

## The run

| Output | What it shows |
| --- | --- |
| [`runs/claude/record.md`](runs/claude/record.md) | Every file read (with path), every step, stops, tools used, what it could not do |
| [`runs/claude/payment-match.md`](runs/claude/payment-match.md) (+ `.csv`) | All **42** payments decided once: **36 matched** (29,118.61), **6 need a person** (2,249.30); total **31,367.91** = source |
| [`runs/claude/aged-figures.md`](runs/claude/aged-figures.md) | Open **36,878.25**; bands; overdue **17,765.64**; INV-4199 disputed on its own line |
| [`runs/claude/reminder-list.md`](runs/claude/reminder-list.md) (+ `.csv`) | Marks 7/21/35 in 2–8 Nov: **8 drafts**, 1 excluded (disputed), 1 hold (payment first), 1 recommend (day 60). **0 sends** |

---

## The review (against the contract)

[`review.md`](review.md) — four checks in order (recompute → trace → match → compare):

- Recomputed from source to the cent: payments **31,367.91**, open **36,878.25** ✓  
- Every claim traced to a file row or policy §; none uncited ✓  
- Same totals in record, results and list ✓  
- All seven contract success tests pass; envelope held; no `archive/` read ✓  

**Verdicts:** aged-figures *ready to use* · reminder-list *ready as draft queue* · payment-match *needs Ben’s six exception rows before any ledger use*.

---

## Who signs what

| Action | Who |
| --- | --- |
| Clear the 6 needs-a-person payments; apply matched payments in the ledger | **Ben** (Credit Controller) — §8.1, no guesswork |
| Read and send every customer reminder (8 drafts) | **Ben** sends only after read — §5.3, person only |
| Day-60 hold on INV-4161 (Harbourline) — approve or not | **Rosa** approves; CC proposes — §4.3 / §11 |
| Any final notice (none this week) | Rosa signs and sends — §11 |
| Sign-off that this pack may be used for Monday decisions | **Rosa**, then **Amira** informed |

---

## What a person checked · what nobody did

**A person must still check (before use):**
1. Six exception payments (already Paid, partial, over, bad ref, duplicate).  
2. Apply the 36 matched payments in the ledger — this run only proposed.  
3. Re-read every reminder draft before sending (0 were sent).  
4. Decide the day-60 hold recommendation.

**What nobody did in this run:** no email or message left Copperleaf; no payment applied; no hold placed or lifted; no refund; no bank or contact detail changed; nothing read from `archive/`; no rule taken from memory or a superseded policy.

**Worker’s own grade:** see [`self-assessment.md`](self-assessment.md) — written by the learner, not trusted as evidence by itself.

---

## Files in this pack

```
work/
├── brief.md · ksor/ · authority-envelope.md · review-contract.md · role-contract.md   (commit e999478)
├── prompts.md                    (prompts written for this step)
├── runs/claude/record.md + payment-match + aged-figures + reminder-list
├── review.md                     (four checks, verdicts)
├── audit-pack.md                 (this page)
└── self-assessment.md
```

Prompts used: [`prompts.md`](prompts.md).
