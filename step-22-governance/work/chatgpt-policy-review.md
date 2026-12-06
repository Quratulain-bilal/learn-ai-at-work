# Second opinion — policy review

**Source: fresh Claude chat (incognito-style second opinion; not ChatGPT)**  
Prompt used: *Review this AI policy as the bank's risk officer would. List every statement that is vague, unsupported by the Governance Record, or promises more than a setting or a person can deliver.*  
Files reviewed: `governance-record.md`, `ai-policy-for-the-bank.md`  
**As of:** 2026-12-07

## Points raised

| # | Statement / gap | Type | Mark | Action in Claude |
| --- | --- | --- | --- | --- |
| 1 | Bank policy: “scheduled jobs … started by a person and labelled simulated” — good honesty; bank may ask **when** real scheduling lands | Vague timeline | **Accepted** — keep; add nothing false | Left as-is (no fake date) |
| 2 | “Company workspace” on free route is **aspirational** if learner only has free chats | Unsupported if free-only | **Accepted with wording** | Bank policy already says free-route training setup + simulated — cross-check: Governance Record routes say project approved; free route marked simulated — **aligned** |
| 3 | “Settings reduce risk; they do not replace human checks” | OK — not overclaiming | **Keep** | — |
| 4 | Use 3 credit scoring — record says fact-pack only; ensure bank policy never implies AI sets limits | Overclaim risk if read alone | **Accepted** | Bank policy: “do not let AI … set credit limits by itself” — **already true** |
| 5 | First hour: “delete where the product allows” — vague for bank | Partially vague | **Accepted** | Governance Record has 5 concrete steps; bank one-pager points to same-hour record + Rosa — **keep short page, detail stays in Record** |
| 6 | Who may open outward files: “finance project only” — free route folder is in a **public fork**? | Access risk | **Accepted — flag** | Learner forks are public per bootcamp; bank policy must not claim private storage we don’t have. **Change:** bank policy does not claim encryption/private hosting; it claims process. Governance Record access line says project + step work/ — **add note in NOTES:** repo is public; only fictional data; no real bank details in repo (true) |
| 7 | “Re-check every six months” | Fine | **Keep** | — |
| 8 | Promise “Ben checks same day” — free route is simulated runs | Might overpromise cadence | **Accepted** | Team note + bank policy: person-started simulated until runtime — **consistent if bank policy keeps that sentence** (it does) |

## Verdict

No sentence **false** against the Governance Record after review. Two soft spots: (6) storage privacy not claimed (good we don’t overclaim), (2) free-route limits already disclosed. **No rating changes.**

**Marked points:** all 8 **Accepted** (several as “keep / already true”).
