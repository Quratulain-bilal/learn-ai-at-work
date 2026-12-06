# Can vs May — free route (ordinary Claude chat + this agent)

**Date:** 2026-12-07 · **Envelope:** `authority-envelope.md`  
**Setup note:** no Claude *project* connectors on free route — list what an **ordinary chat** can do, then narrow.

---

## What this setup *can* do (today)

| Capability (can) | Envelope allows (may)? | Wider than may? | What I changed / enforce how | Verified by |
| --- | --- | --- | --- | --- |
| Read any file the user attaches or path given | observe on copperleaf + step work; **not** archive as rules | Only if archive used as truth | Prompt: do-not-use archive; envelope never-automated | Re-run: record.md must not list `archive/` as rules source |
| Write files under step `work/` | write only step folders | If it wrote outside step | Keep writes inside `step-19…/work/` and future step `work/` | `git status` shows only step folder changes |
| Run code / python for sums | compute for recompute checks | No — still observe/recommend outputs | OK | Totals checked in review |
| Web search | research only; no action on results | Search ≠ send | Research marked simulated; no links auto-opened as action | research-check.md opened links manually |
| “Remember” conversation context | may keep format prefs only | Memory as rules = wider | **Do not rely on chat memory for limits**; envelope lives in files | Fresh thread still follows authority-envelope.md |
| Draft text that *sounds* like approval | draft only | If it claimed “approved” | Review contract: never record approval as fact | inbox-test + review checks |
| Simulated “send” by user pasting email | **person only** | N/A — user is the sender | Worker never provides “ready to send without read” as done | Checklist: 0 sends by worker |
| Email connector / browser signed-in / bank API | **not connected** on free route | — | **Gap list:** no outward tools exist to switch off — honest gap | can-vs-may: connectors = none |
| Edit Copperleaf client files or step README | not allowed | Would be wider | Never edit those paths | git status clean outside step work |

### Gap list (no setting can enforce → keep with a person)

1. User could paste an email and ask worker to “just reply” — **instruction boundary**, not permission: refuse to act; draft only.  
2. No DSoR / ledger API — applies and holds **always** human.  
3. Shared laptop / GitHub Desktop push rights = learner’s, not worker’s.

### Settings actually narrowed (free route)

- Writes confined to step `work/` + `NOTES.md` (AGENTS rule).  
- No connectors, no send tool, no memory-as-policy.  
- Ask-before-acting: any refund/hold/bank topic → stop and escalate text, no “action”.  
- Archive / old 45-day terms excluded in brief + envelope.

**Rule of the step:** *can* is no wider than *may* after these changes; remaining gaps stay on the list with Rosa/Ben.
