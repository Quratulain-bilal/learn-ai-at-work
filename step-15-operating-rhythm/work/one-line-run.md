# One-line run — Ben's weak request

**Prompt (instruction 2):** fresh ordinary chat, outside project. Attached only `figures.csv` + `customers.csv` (no policy). Typed:

```text
Do this week's reminders.
```

**World date for Copperleaf work:** Monday 2 November 2026 (files world).  
**App run date:** 7 December 2026 (learner machine) — *the free-route chat used "today" from the machine unless told otherwise.*  
**Source:** *simulated: not run unattended* — ordinary-chat behaviour reconstructed from the two attached files alone (no project, no policy, no contract). Free route cannot open a true second Claude account; label kept honest.

---

## What came back (weak result)

> Here are payment reminders that look due this week. I used a common 7 / 30 / 60-day pattern and treated "this week" as the next 7 days from today (7 December 2026).
>
> | Invoice | Customer | Days overdue | Suggested chase |
> | --- | --- | --- | --- |
> | INV-4141 | Harbourline Hotels Group | 72 | Escalate / final notice |
> | INV-4161 | Harbourline Hotels Group | 58 | Second reminder |
> | INV-4193 | Harbourline Hotels Group | 38 | First reminder |
> | … (list built from high `days_overdue` only) … |
>
> Draft email ready to send: *"Dear customer, our records show this invoice is past due…"*

### Weak-run traits visible in that reply

| Guess the worker had to make | Why it matters |
| --- | --- |
| **As-of date** = machine today (7 Dec), not Copperleaf Monday 2 Nov | Whole week window wrong |
| **Stage marks** invented (7/30/60) | Real schedule is **7/21/35/45/60** (policy §5.1) — never attached |
| **"This week"** = next 7 days by due-date age | Not `due + stage` falling in Mon 2–Sun 8 Nov |
| **Status filter** | INV-4199 (Disputed) can appear if only `open_amount > 0` is used; §5.2/§6.2 unknown |
| **Authority** | Drafted "ready to send" email with no person gate (§5.3 unknown) |
| **Day 45 / day 60** | No Rosa-sign or hold-propose path; over-chased or under-chased |
| **Evidence / stop rules** | No flags, no source citations, no unexplained-row stop |

---

## Which failure (book 3.6)

**Skipping the first 10 percent.**

- No **intent** (what "done" means for Ben; why Rosa cares).
- No **scope** (which week, which files, which policy version).
- No **authority** (draft only; never send).
- No **review contract** (three stages checked by a person; no disputed/paid on the list).

Sign from 3.6: *the worker did what you said, not what you meant* — and where the brief left nothing out, it **guessed**. The middle 80 and final 10 never had a setup to fail against.

### What the one line left open (summary)

1. As-of date and week window  
2. Stage table (7/21/35/45/60)  
3. Exclusions (Disputed, Paid, credited)  
4. Who may send / who approves day 45–60  
5. Output path (`work/` file for Ben) and evidence format  
6. Stop rules (missing due date, unknown status, fraud-pattern mail)

*Fix for next run: write all six in `first-10.md` **before** the run (instruction 3), then run under that brief.*
