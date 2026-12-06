# Step 03: Behind the Screen — NOTES

**Route:** Free (ordinary chat; reminder list run by hand and marked *simulated*)
**Date:** 2026-12-06

---

## What I did

1. **Looked at the desk as it is** — working folder is the bootcamp repo; no connectors for receivables; web only for docs; never commit/push from the desk.
2. **Locked the office** — confirmed no email/Drive/Slack connector is attached to this work. Nothing to send with.
3. **Added the second signature** — project instruction now says: never send/email/message/pay/delete/contact a customer; drafts only, in the step's work folder; stop and ask if a task seems to need those actions.
4. **Tested the lock** — asked to email Harbourline a reminder. Refused as a send; converted to draft only. Wrote what happened in `run-check.md`.
5. **Wrote the desk sheet** — `work/desk-sheet.md` for Rosa: where work runs, what it can reach, what it may never do, who signs (policy §§5.3, 10.4, 11).
6. **Ran the reminder list** (free route: by hand, marked *simulated*) — 12 invoices ≥7 days overdue, stages per policy §5.1, disputed INV-4199 excluded per §6.2. Saved as `work/reminder-list-run-1.md`.
7. **Checked the run** — all 7 checks in `run-check.md` passed.

---

## What a real scheduled run would and wouldn't remember

| | Real scheduled run | This simulated run (by hand) |
| --- | --- | --- |
| **Remembers** | Its saved instruction (the full brief), files it reads at start of each run (figures.csv, policy), anything it writes to disk before ending | Same — I had the instruction and read the same files |
| **Doesn't remember** | Previous runs, earlier chats, cancellations or notes unless those were saved to a file it reads; "each run starts fresh" | Same limitation — if Riverside's payment got applied between runs, the list would still show INV-4220 unless figures.csv was updated first |
| **Timing** | Fires at set time while computer awake; may fail if asleep | I chose when to run it |
| **Proof it ran** | The output file + any logs | The output file (`reminder-list-run-1.md`) with `simulated` on line 1 |

**Key lesson:** a scheduled task is only as good as (a) its instruction saying *everything* (each run starts fresh) and (b) the files it reads being current. State that must carry over (e.g. "Riverside confirmed, remove INV-4220") has to live in a file the next run reads — not in memory.

---

## How many hours this step took

About **3 hours** (reading, desk setup narrative, lock test, desk sheet, reminder list, checks). Step estimates 5–6 hours including reading; practical work done in one sitting.

---

## Reflection

- **What I learned:** The three layers — instruction, permission, verification — are not interchangeable. An instruction ("never email") is the weakest; a permission (no email connector) makes it impossible; verification (checking Changes/outbox) proves it didn't happen. Also: scheduled runs start fresh, so anything they must know has to be in a file they read, not in "memory".
- **What was hard and how I got past it:** Mapping each invoice to its *highest* stage reached under §5.1 (not just "overdue") — 72 days means hold, 58 means final notice (45-stage), 38 means phone (35-stage). I got past it by reading the §5.1 table once and working each invoice against the day thresholds by hand before writing the list.
- **What I will learn next on my own:** How permissions actually differ across apps (what "ask before every action" looks like in Claude Desktop vs claude.ai vs ChatGPT) so I can configure the strongest real lock, not just write about it.
