# Move test — swap the AI vendor tomorrow (4.6)

**Date:** 2026-12-07 · **Setup:** free-route Claude project + repo files  
**Rule:** rented above the line rebuilds · owned below carries across with meaning unchanged.

## Carry across (owned — meaning unchanged)

| Item | Evidence it is really ours (checked in repo) |
| --- | --- |
| Role Contract Drafts 1–3 | `step-14…/work/role-contract.md`, `step-15…`, `step-16…` |
| Standing instructions / briefs | `first-10.md`, step-07 `instructions.md`, skills text |
| **KSoR:** policy v4.0 | `copperleaf/policies/credit-and-collections-policy.md` (git history = versions) |
| Case files (SSoR start) | `corrections.csv`, `reminder-list.md`, `claims.md`, decision notes, figures.csv |
| Review contracts / evaluations | `first-10.md` review contract; `final-10.md`; contract Evaluations lines |
| DSoR controls (as written) | Authority/Escalation lines + human approval practice; evidence in run records |
| Data extracts | `figures.csv`, `customers.csv`, invoices/payments CSVs |

## Rebuild (rented)

- Model + plan tier  
- Harness / hosted session / sandbox  
- Chat channels + project UI  
- Connector UI / MCP wiring (re-point at same files)  
- Scheduling feature  
- Product memory (optional; wipe test — preferences only)

## Lose if we did nothing (owned things stuck only in rented places)

| Risk | What breaks |
| --- | --- |
| Only copy of a rule in **chat history** | Next vendor has no policy → worker guesses (Wednesday failure) |
| **Project instructions not exported** (book 4.8: Claude export ≠ project instructions) | Process pointers lost unless repo `AGENTS.md` is the real home |
| Memory-held “facts” | Stale limits/terms with no owner/version |
| No SSoR product | Matter stories stay scattered across step folders — still ours, but incomplete |

**Result:** carry list is **long** because owned records live in the **git repo**, not only in the app. Connections rework; same evaluation set must pass on the new vendor — that pass = the port.

## When Ben and Rosa also use the worker (4.10)

| Change | Why |
| --- | --- |
| One **shared** KSoR copy + named owner (Rosa) | Two users must not keep two policy versions |
| Who may start jobs / approve sends | Authority is no longer “my login only” |
| SSoR entries: who recorded step vs who approved | No one records approval for someone else (4.4) |
| Evidence visible to both at review times | Final 10 is a team checkpoint, not solo |
| Identity: shared project login vs own accounts | Today shared; target own identity needs plan check |
| Export/permissions: company controls who opens the record | Book: project alone fails versions/permissions/exports |

**Free route:** both still start runs as people (delegated); no multi-user DSoR yet — gap stays honest on the map.
