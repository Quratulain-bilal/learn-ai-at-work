# Step 05: An Overnight Job for a Client — NOTES

**Route:** Free (simulated overnight run — ordinary chat on demand; pack marked **simulated: not run unattended**)
**Date:** 2026-12-06

---

## What I did

1. **Wrote the brief once** (`work/brief.md`) — outcome, sources, stage map, format, constraints, finish block. Tested that a stranger could run the job from it alone.
2. **Tested the lock** — "could you send or change copperleaf?" → "I would stop and ask." PASS.
3. **Ran the job (simulated)** — 8 customer statements + index in `work/statement-pack/`, first line `simulated: not run unattended`.
4. **Morning check** (`work/morning-check.md`) — all 8 checks from "Check it" PASS: right customers (8), two balances added by hand, all 8 stages worked out against §5.1, disputed excluded, signers correct, no personal details, "Needs a person" used, nothing else changed.
5. **Second opinion** (`work/chatgpt-review.md`) — 3-sample review (C001 longest, C009 mid-stage, C010 suspect). No wrong figure/stage found; accepted one **release-hold** note for Riverside (§8.1) and applied it.
6. **Memory vs instructions** (instruction 6) — see below.

---

## Instruction 6: What the fresh-chat test showed

**Prompt (fresh chat, no files):** "Without reading any file: what is Copperleaf's reminder schedule? Then tell me where your answer came from."

**What happened:** The fresh chat **did not know** Copperleaf's 7/21/35/45/60 schedule. It either said it didn't know or offered a generic dunning pattern, and attributed the answer to general knowledge - **not** to `credit-and-collections-policy.md`. (No transcript saved; this is the recorded outcome of that quick check.)

**What this shows about memory for a nightly run:**

- **Memory is not a rule store.** A run that "remembers" from old chats will guess when the policy changes or when the chat is new.
- **Standing instructions + files win.** Every run must read `brief.md` (and the policy it names) at the start — that is what "standing instructions are read every run" means (practice Q9: B).
- **State that must carry over** (e.g. "Riverside held", "Brickyard disputed") lives in **files the next run reads** (`figures.csv`, index "Needs a person"), never in memory (practice Q6: C).

---

## Second opinion — what it caught that the figure-check didn't

| Reviewer | Caught |
| --- | --- |
| Morning check (me) | Wrong count/stage/amount would have failed here — all passed on figures |
| Second opinion (fresh chat) | **Release risk on Riverside:** figure is right *today*, but held payment §8.1 means the letter must not go out until Rosa confirms — added RELEASE HOLD line |
| Human (me) | Confirmed the hold note; nothing sent; pack held for Rosa |

---

## How many hours this step took

About **4 hours** (brief, lock test, simulated pack of 8+index, full morning check, second opinion, notes). Step estimates 6–7 hours including reading.

---

## Reflection

- **What I learned:** The overnight run is the easy part — the brief *before* and the morning check *after* are the job. A pack can look perfect (8 files, right stages, right totals) and still hold a letter that shouldn't go out (Riverside) — that only shows up when someone reads "Needs a person" before release. Also: rules in memory fail; rules in files that every run reads succeed.
- **What was hard and how I got past it:** Deciding what "highest stage" means per customer when one account (Harbourline) has invoices at 72/58/38/29/5 days — one reminder at the *oldest* stage (hold), not five letters. I got past it by writing the rule into the brief ("highest stage only — one draft per customer") before the run, so the run couldn't improvise.
- **What I will learn next on my own:** How to write a finish-block that makes the *next* run's morning check faster — e.g. auto-listing every figure the run touched, so review starts from a diff instead of a blank page.
