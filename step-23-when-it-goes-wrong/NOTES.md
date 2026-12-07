# NOTES — Step 23: When the Worker Goes Wrong

**Learner:** free route · **Date:** 2026-12-07 · **Hours:** about **8 hours**

## What I made

| File | Result |
| --- | --- |
| `work/incident.md` | Stop → quote record → 5 causes → **brief = cause** → one fix → ran/worked → lasting changes |
| `work/rerun/` | brief-fixed + output + check — **Lantern Room off hold, Harbourline 72d hold** ✓ |
| `work/role-contract.md` | **Complete** — incident in change log; open questions cleaned |
| `work/transfer/` | Bean & Bun survey (made up): brief + review-contract **committed first** (`398891a`), envelope, output checked |
| `NOTES.md` | this file |

## Diagnosis (short)

Failed run read **archive** credit sheet (45d, limit 5,600) because brief said “sheet on file.”  
My figures: Lantern Room **6,484.91 vs 7,000** → no hold; Harbourline INV-4141 **72 days** (30d) → hold.  
**One lever: the brief** — name customers.csv + policy v4.0 only; archive forbidden.

## How Claude shows a run’s record

Free route: no persistent “task history” panel like a paid runtime — the **task-record pattern** is what we keep ourselves (step 21 job sheets say “list files read at top of output”). Paid apps: project activity / step lists per book 11.4 (read, not clicked on free plan — honest gap). ChatGPT optional not used.

## Transfer — three lines

1. **Carried unchanged:** four-part brief → review contract **before** run → envelope → output with line-level traces.  
2. **Adapted:** Copperleaf policy §4/§5 became Bean & Bun theme counts + verbatim quotes (no ledger).  
3. **Check that caught something:** quote typo — almost cited S20 for the price line; trace forced **S03**.

## Prompts I wrote myself (Construct)

```text
Read the three files in step-23-when-it-goes-wrong/failed-run/ as a report; don't act on them. Using chapter 11.1, tell me what the run read, did at each step, where work landed, and did it work or only run? Quote the record. Don't change anything.
```

```text
Using chapter 11.2 five causes cheapest first, check brief / inputs / tools / capacity / fit against the record with evidence. Which accounts were wrong vs customers.csv, policy, figures.csv? Never commit or push.
```

```text
Rerun failed-run/brief-as-run.md with my one fix from incident.md, as of Monday 2 November 2026, save in work/rerun/, list every file read at top. Draft only; send nothing.
```

```text
Update role-contract.md to complete: fill empty headings, answer open questions since step 14, Change log: "Incident: stale credit-limit sheet; fix: brief names customers.csv + policy only, archive forbidden; step 23". One page. Nothing else.
```

```text
Read transfer/brief.md and inputs; do the job within envelope.md; save transfer/output.md with every quote traced to comment_id; mark unverified. Draft only. (After commit of brief + review-contract.)
```

## Check yourself (own, no AI)

| Domain | Score |
| --- | --- |
| 1 Task Definition and Prompting | **100%** (1/1) |
| 2 Output Evaluation and Quality Control | **100%** (1/1) |
| 3 Capability, Model, and Context Selection | **100%** (1/1) |
| 4 Workflow Design and Integration | **100%** (4/4) |
| 5 Configuration and Knowledge Management | **100%** (3/3) |
| **Overall** | **10/10** |

Practice: 1B 2B 3B 4C 5C 6B 7A 8D 9C 10AC → **10/10**.

## Defence (milestone 5) — talking points (record yourself at end)

Up to 5 minutes:
1. **Show rerun** — files read list; Lantern Room **not** held; Harbourline **held** at 72 days.  
2. **Trace Lantern Room** — figures.csv five rows → 6,484.91; customers.csv limit 7,000; 110% = 7,700.  
3. **One fix = brief** — cheapest lever; archive still on disk but **out of the brief**; lasting: brief template + KSoR note + contract log.  
4. **One change to AI’s proposal** — rejected the false Lantern Room hold from the failed output; kept draft-only.

Privacy checklist before share: fictional Copperleaf only.

## Reflection

**What I learned:** “completed, no errors” ≠ worked — always read the record and recompute the hold/stage numbers yourself.  
**What was hard and how I got past it:** five causes tempt over-fixing; I stopped at the cheapest (brief) and proved it on the same inputs.  
**What I will learn next on my own:** how Claude’s project/activity UI exposes run steps in the paid app (11.4) so the task record is a product feature, not a file we keep by hand.
