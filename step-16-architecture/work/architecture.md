# Architecture — Copperleaf Receivables Worker (one page)

**Chapter:** 4.1–4.7 · **Date:** 2026-12-07 · **Contract:** Draft 2 → Draft 3  
**Claude column** filled from this bootcamp's free-route setup. **ChatGPT column:** *Optional — not run this step* (4.8 read only).

**Line rule:** rented **above** the dashed line · owned **below** · memory sits **on** the line (wipe test).

## Six layers, six verbs

| Layer | Verb | What it is at Copperleaf today | Where it lives (this setup) | Rented / Owned | Claude (app) | ChatGPT |
| --- | --- | --- | --- | --- | --- | --- |
| **Channels** | connect | Finance team starts jobs in Claude threads; results land as files in the fork | claude.ai / Claude Desktop project **threads** + GitHub repo as the file channel | **Rented** | Web/desktop/mobile apps; project threads | ChatGPT apps, @ChatGPT in Slack/Teams, API |
| **Runtime** | executes | Each run: Claude app session (harness) + model + **code execution** for figures; free route = ordinary chat with files when project UI missing | Anthropic-hosted session (sandbox); our code runs in-session | **Rented** | Conversation task / Cowork sandbox; Claude Code etc. | Work / chat sessions; dots (always-on) separate |
| **Memory** | remembers | **Allowed:** formatting prefs, “Appendix A superseded”, “policy lives in repo file”. **Never:** credit limits, hold rules, payment status as truth | Account + **project memory** in Claude settings (if on); repo files are the real continuity | **On the line** — wiped entry fails wipe test → belongs in record | Settings → memory; project notes; incognito chat = no memory | Settings saved memories; Temporary/Unpersonalized chat |
| **KSoR** (knows) | knows | **One winner:** `copperleaf/policies/credit-and-collections-policy.md` **v4.0** (owner: Rosa; approved copy in repo). Projections: step-10 one-page summary, skill text, project instructions — **copies only** | Repo path above; cited by section in answers | **Owned** (controlled: file in our git repo, versioned, exportable) | Custom connector/remote MCP, or uploaded file with version in name | File upload or custom MCP (plan-dependent) |
| **SSoR** (tracks) | tracks | **Partial / by hand:** no full case-file product. Start: `step-07…/corrections.csv`; step outputs (`reminder-list`, decision notes, `claims.md`) act as matter files; status “in figures.csv” is system fact, not story | Step `work/` files + corrections.csv; **not** one automated case file per invoice yet | **Owned** (files we control); gap: no single open/closed matter log | Same — files outside the app | Same — files outside the app |
| **DSoR** (acts) | acts | **Mostly missing as a system.** Today the “door” = Role Contract verbs + human clicks in the real accounting world. Worker has **no** send tool, **no** bank write, **no** own login. Checks = policy in brief + final-10 review (person) | No MCP write path; authority only in contract/brief; evidence = run records + approvals in files | **Owned intent, not yet built** — honest gap: controls are written + reviewed, not software-enforced | Read-only file access; no write connector in this setup | Same unless MCP actions on a paid/business plan |

**Above the line (rented, rebuild on move):** model+plan, harness/session, chat apps, connectors UI, scheduling, chat history.  
**Below the line (carry across):** Role Contract + standing instructions, KSoR policy v4.0, case files we keep, DSoR controls/evidence we enforce by people, review contracts + evaluations.

**Outside the six layers:** human principal (Rosa/Amira) owns first 10 + final 10; company systems (accounting, bank) stay the authority on money facts — door only governs access.

**Worker itself:** not one box — the **Role Contract** and the records it names (ties layers together).

## Governance rule (4.7) — one line each

- **KSoR** governs what it **may know** (cite or abstain).  
- **DSoR** governs what it **may do** (checks, approval, evidence).  
- **SSoR** governs **where the work stands** (last recorded steps).  

Memory never wins over KSoR/SSoR/company systems (4.3 precedence).

## Copy inventory (KSoR check)

| Copy | Role | Wins? |
| --- | --- | --- |
| `copperleaf/policies/…` **v4.0** | **Authoritative record** | **Yes — the one that wins** |
| step-10 `credit-policy-summary.md` | Projection / pointer | No |
| Project instructions (AGENTS/CLAUDE) | Pointer to paths + process | No (not policy text) |
| step-06/07 SKILL.md files | Procedure projections | No |
| `archive/` credit sheet / old terms | **Retired / wrong** | Never |
| App chat history | Not a record | Never |
