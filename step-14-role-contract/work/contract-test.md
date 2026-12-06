# Contract test — four checks for a first draft (2.6)

**Contract:** `work/role-contract.md` Draft 1 · **Tested:** 2026-12-06 · Contract **not** changed by this file until fixes below.

## The four checks

| # | Check (2.6) | Pass/Fail | Quote / evidence |
| --- | --- | --- | --- |
| 1 | Every field has an entry or an open question | **PASS** | All six headings filled; KPIs/Evaluations/triggers marked open or drafted; `## Open questions` used |
| 2 | Owner is a **person**, not a team | **PASS** | "Owner: Rosa, Finance Manager" |
| 3 | Authority written as **verbs, one per action** | **PASS** (after fix) | "Observe… execute (in files only)… recommend… draft… **never**" for send/pay/bank/hold |
| 4 | **No vendor/model name outside Runtime needs** | **PASS** | Model names appear only under `Runtime needs` (Sonnet/Haiku + date) |

## Portable: could someone else run this worker on another vendor's app using only this page?

**Yes, as a definition** — mission, responsibilities, knowledge **file paths**, authority verbs, escalation to Ben/Rosa, and "continuity = files not chat memory" are vendor-neutral.  
**Caveat:** implementation would need retesting (evaluations rerun); "Claude project" under Runtime needs is an example surface, replaceable per 2.3 — the contract already says runtime is a need, not the identity.

## Failures found in Draft 1 and fixes applied

| Issue | Fix (applied to `role-contract.md`) |
| --- | --- |
| Authority line mixed "execute" with unclear scope | Split: execute **only in files**; never send/pay/bank/hold |
| Trigger line could be read as "scheduled = standing worker" | Clarified: today person-started; schedule is a **trigger** not the kind (2.1) |
| Identity said only "shared login" | Added **Target: own account** (2.6 identity guidance) |

**Post-fix:** re-ran checks 1–4 → **all pass**.
