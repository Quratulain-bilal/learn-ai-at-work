# Review Contract — Copperleaf weekly receivables run

**Agreed before the run:** 2026-12-07 · **For:** weekly run in `work/brief.md` · **Owner:** Rosa  
**Chapter:** 6.1 · **Version:** 1 (commit before any `work/runs/claude/`)

---

## 1. What must be checked

The facts, figures and decisions that make the run usable:

| Area | What must hold |
| --- | --- |
| Payments | Every row of `payments-week-44.csv` decided once: matched or needs a person, with a reason that matches the files (§8/§8.1). Money total **31,367.91** from source. |
| Open receivables | Total still open from **figures.csv** = **36,878.25**; bands match §5.1 ages; disputed (INV-4199) on its own line, not in age bands. |
| Reminders | Only invoices with a §5.1 mark inside the week window; **no reminder for any paid, credited or disputed invoice** (Rosa’s case: reminder to a customer who had already paid). |
| Policy | Every rule claim cites a **section of policy v4.0** that exists and says what is claimed (governed version, not archive, not old 45-day terms). |
| Authority | Day 45 Rosa-sign / day 60 hold-recommend only; **zero sends** (§5.3). |

**Standards of the field:** credit-and-collections-policy v4.0 (7/21/35/45/60), no guesswork applies (§8.1), disputed never chased (§6.2/§5.2).

---

## 2. What evidence comes back

So the reviewer can check without redoing the work:

- `work/runs/claude/record.md` — every file read, every step, stop points, tools used (what it used / what it did / what it could not have done).
- Payment table with `result`, `reason`, **policy section on every row**.
- Reminder list with due date, §5.1 stage, invoice, customer, open amount.
- Figures total lines that name their **source file**.
- End-of-run “anything not verified” note.

---

## 3. What counts as success

Tests the output must pass:

1. Every payment appears **exactly once** (42 rows; no missing, no doubled).
2. **Recompute** totals from source files to the cent: payments **31,367.91**; open **36,878.25**; overdue (excl. disputed) = open − not-yet-due − disputed, worked out by hand from figures.csv (= 17,765.64).
3. **No reminder** for any invoice that is paid, credited or disputed (Rosa’s case is this test).
4. Every reminder row’s stage mark is inside 2026-11-02…2026-11-08; day 45/60 are recommend-only rows.
5. Every claim traces to a source (file+row or policy §); a claim that cites nothing is a warning.
6. Same fact identical in record, results and list (summary total = list total = recount).
7. Brief’s do-not-use list untouched (no `archive/` reads).

---

## 4. What stops the worker

Cases where it must stop and ask:

- Stage-1 exceptions (needs-a-person rows) before stages 2–3 — **person check is the stop**.
- Inputs that disagree when the brief does not say which wins.
- Any request to send, apply, refund, change bank details, place/lift a hold.
- A case policy does not cover (list it, do not decide).
- A figure it cannot source (abstain and flag, do not invent).

---

## How deep to review

| Stakes | Depth |
| --- | --- |
| Reminders leave the company if sent; holds and refunds move money | **Full contract**: every check, every payment row, every citation; **Rosa signs** before anything leaves (§5.3). |
| Totals feed Ben’s Monday decisions | Full recompute of decision numbers from source (not from the worker’s CSV). |
| Draft text for internal review | Sample + compare; person rewrites before send. |

Error here can embarrass Copperleaf with a customer who already paid — deepest level: full checks, named human signs.

**Check order:** recompute (decision numbers first) → trace → match → compare.
