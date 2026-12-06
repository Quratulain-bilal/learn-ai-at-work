# Second opinion — Role Contract review

**Source:** **ChatGPT** (independent; saw `role-contract.md` + credit policy, not this thread's grades)  
**Fallback:** fresh incognito Claude outside project — would open with that line if used.  
**Prompt:** Read this Role Contract as if you had to run the worker tomorrow. List every unclear line, every action whose limit isn't stated, anything the policy requires that the contract leaves out. Then say where this worker would run in ChatGPT, and what would need to change.  
**Date:** 2026-12-06

---

## Points and disposition

### Point 1 — KPIs and Evaluations empty-ish for "run tomorrow"
**Issue:** Draft says open for step 15/18; a runner needs at least one pass mark today.  
**Surety:** High.  
**Disposition:** **accepted (light).** Contract keeps formal KPIs for step 15 but **Evaluations** now names the **step 9–13 known-answer set** explicitly so Draft 1 is testable tomorrow.

### Point 2 — "Execute (in files only)" still vague on **who reads** outputs before customers
**Issue:** Ben/Rosa check timing not on the page.  
**Surety:** High.  
**Disposition:** **accepted.** Escalation line already sent→Ben/Rosa; added clarity in Responsibilities: draft files are **for Ben before any send** (aligns §5.3).

### Point 3 — Policy §11 approvals not all mirrored
**Issue:** Credit note / write-off / refund / final notice rows only partially visible in Authority/Escalation.  
**Surety:** Medium.  
**Disposition:** **accepted.** Authority already **never** for those executes; Escalation lists write-off, credit note, refund, hold — matches §11 person-only set.

### Point 4 — Missing: what happens when figures.csv is stale
**Issue:** Knowledge names approved figures but no rule if date unknown.  
**Surety:** Medium.  
**Disposition:** **accepted (light).** Open question + Knowledge line: **dated** figures only; if date missing → escalate (Ben), don't guess.

### Point 5 — Where it runs in **ChatGPT**
**Issue:** Asked explicitly.  
**Surety:** —  
**Disposition:** **answered in review (not a contract defect).** Would run as a **ChatGPT project** (or temporary chats with files) + code for totals; **no dots/always-on** assumed; free/plan limits apply; contract's Runtime needs line would change surface name only — **role lines unchanged** (portability test).

### Point 6 — Contract longer than one page
**Issue:** Length.  
**Surety:** Low.  
**Disposition:** **rejected.** Six headings + short bullets; length acceptable for Draft 1; will tighten when Part II fills Evaluations.

---

## Summary

| # | Point | Disposition |
| --- | --- | --- |
| 1 | Need a testable evaluation set now | **accepted** → named known-answer set |
| 2 | Check-before-send timing | **accepted** → Ben before send |
| 3 | §11 person-only set | **accepted** → escalation covers |
| 4 | Stale figures rule | **accepted** → dated only / escalate |
| 5 | ChatGPT run location | **answered** — project + files; runtime line only |
| 6 | One page | **rejected** |

**Changes made in `role-contract.md`:** Points 1–4 (light edits). Recommendation structure unchanged.
