# Feature choices — Copperleaf Receivables Worker

**Date:** 2026-12-06 · Rules from book **2.4** (and 2.3 for project vs knowledge).

| Job (from contract Responsibilities) | Needs | Doesn't need | Why (2.4) |
| --- | --- | --- | --- |
| Weekly reminder list | **Project** (standing files: figures, policy) + **code** (day marks / totals) | Research; connector (today) | Same background each run; numbers must be computed not guessed; no outside sources |
| Match payments / remittance | **Code** + project files | Memory for amounts | Exact add-up = code execution; policy §8 in project |
| Overdue / aged / month-end report | **Project** + **code** (+ existing step-07 **skill/procedure**) | Research | Figures from our ledger only; skill holds the steps |
| Draft reminders / customer replies | **Project** (templates + policy) + **skill** (template procedure) | Send connector; memory of "last tone" as rule | Draft-only (§5.3); steps live in skill not project-wide rules |
| Policy Q&A with quotes | **Project** (policy file as knowledge) | Web research | Answer from governed record; cite section |
| Decision notes (Harbourline-style) | **Project** + capable model effort | Connector to bank | Judgment + our files; person still decides |
| (Later) watch inbox for remittances | Would need **connector** or email channel | — | **Not in Draft 1 authority** — open with Rosa |

**Not using (yet):** research (no external fact job); memory as knowledge source; connectors (no live inbox/bank); always-on agent (free route / not approved).

## Runtime needs (fills contract line) — dated 2026-12-06

| Need | Choice |
| --- | --- |
| **Surface** | Claude **project** (standing context) for recurring jobs; one-off Q&A may use ordinary chat **with files attached** |
| **Continuity between runs** | **Repo files** (contract, policy, figures, corrections, outputs) — each run starts fresh and rebuilds from records (2.4: role continuity ≠ standing machine) |
| **Model & effort** | **Sonnet 5.5, default effort** for reports/decision notes; **Haiku 5.5, low/default** for simple extracts/lists — from step-09 Tested section, **chosen 6 Dec 2026** (re-test when menu changes) |
| **Features** | Code execution: **yes** (totals, day marks). Skill: reminder + month-end procedures. Research: no. Connector: no (Draft 1). Scheduled task: **target only** — *simulated* on free route until step 21 |

**Checked vs 2.4:** project ≠ knowledge (policy file is knowledge; project only loads it); skill ≠ project instructions; code for reported numbers; model is runtime need not identity.
