# The five patterns behind the right answers (in my own words)

Source: Appendix C "How the questions think" + my own bootcamp work.

## 1) Verify independently
**What it means:** Don't trust the AI's answer just because it sounds sure. Check the numbers/claims against the real source (file, record, policy) yourself, and flag what you can't confirm. "Ask Claude to confirm" is not verification.
**My moment:** Step 4 (`step-04-second-opinion/work/fact-check.md`) — I traced every figure in the bank summary back to `figures.csv`/policy (F1–F16) and caught mistakes the draft made; the second opinion and the fact-check were separate from the writer.

## 2) Find the layer that changed, and fix that
**What it means:** When a good setup starts giving bad answers, don't rebuild everything. Find which layer drifted (instructions, knowledge file, memory, skill, connector) and fix only that layer.
**My moment:** Step 23 (`step-23-when-it-goes-wrong/work/incident.md` + `rerun/brief-fixed.md`) — the bad hold decision came from using the stale archive credit-limits file (wrong knowledge layer). The fix was in the brief/knowledge path (ban `archive/`, use `customers.csv`), not a new model.

## 3) Protect data before it is shared
**What it means:** Decide what data is allowed to go in, and remove or mask personal/sensitive data before upload when policy requires. Incognito or "delete later" doesn't undo sharing.
**My moment:** Step 22 (`step-22-governance/work/de-identified/customers-for-analysis.csv` and `de-identify-check.md`) — I stripped names/emails and kept only the fields needed for analysis, and checked the de-identified file before using it.

## 4) Size the action to the problem
**What it means:** Fix the real cause with the smallest right action. Don't delete everything that might be wrong, and don't switch tools/models when the cause is missing context or a wrong source.
**My moment:** Step 17 (`step-17-four-part-brief/work/iterations.md`) — when a run went off, I changed the part of the brief that failed (the specific instruction/constraint) instead of rewriting the whole job or blaming the model.

## 5) A person stays accountable
**What it means:** AI drafts and suggests; a named person reviews, decides, and signs before anything leaves the company or affects a customer/money.
**My moment:** Step 24 (`step-24-capstone/work/audit-pack.md` and `work/review.md`) — the run produced drafts (0 sends), I recomputed totals myself, and the pack names who signs what; Rosa/Ben remain the human owners.
