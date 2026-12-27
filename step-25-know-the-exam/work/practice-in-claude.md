# Practice in Claude, as the guide asks

**Source:** the eight tasks in Anthropic's CCAO-F 1.1 exam guide, as listed in the README's [What this bootcamp practises for CCAO-F](../../README.md#what-this-bootcamp-practises-for-ccao-f) and Appendix C's *Practice in Claude, as the guide asks*. Every evidence file below was opened and confirmed to exist before this table was written.

**Legend:** **Live** = done in Claude itself on this route. **Simulated** = the paid/runtime feature wasn't available on the free route, so the same instruction was run by hand and labelled *simulated* in the step (Step 00, A9).

| # | What the guide asks you to do | Step | Evidence (opened to confirm) | Live or simulated |
| --- | --- | --- | --- | --- |
| 1 | Set up a project with instructions, knowledge and a skill for a recurring task | 7, and again 20 | `step-07-month-end-setup/work/month-end/` (SKILL.md + run instructions) and `work/test-and-approval.md`; `step-20-knowledge-and-state/work/project-setup.md` | **Simulated** — free route has no project-on-folder or Skills UI. Step 7: skill steps pasted into a fresh chat (labelled *simulated* in `NOTES.md`); step 20: project built as a zip of the same files. The instructions, knowledge and skill themselves were written and tested live. |
| 2 | Connect a workplace data source | 20 (optionally 2) | `step-20-knowledge-and-state/work/project-setup.md`, `work/memory-and-sources.md` | **Simulated** — no connector on the free route; the uploaded `figures.csv` snapshot stood in for the living copy, and `NOTES.md` says so. |
| 3 | Review, edit and delete memories, and use an incognito chat | 20 | `step-20-knowledge-and-state/work/memory-and-sources.md` | **Live** — `NOTES.md`: "memory + incognito live". Memory was reviewed, a wrong memory corrected/deleted, and an incognito chat used. |
| 4 | Find out why a prompt gave a generic or off-target answer | 17 | `step-17-four-part-brief/work/iterations.md` | **Live** — the failed prompt was diagnosed part by part (the four parts, then iterate on the part that failed) and re-run. |
| 5 | Check the claims and citations in a research report before using it | 18 | `step-18-review-contract/work/research-check.md`, `work/review.md` | **Live** for the checking task itself — claims traced to sources, uncited claims flagged, verdicts given. The *research that produced the report* was run with a **simulated** research feature (free route), noted in step 18's `NOTES.md`. |
| 6 | Choose among projects, skills, research and code for a task | 14 | `step-14-role-contract/work/feature-choices.md` | **Live** — a written choice with reasons for each option; no paid feature involved. |
| 7 | Decide which steps of a workflow Claude may do, and which a person keeps | 21 | `step-21-recurring-work/work/delegation-map.md` | **Live** — each workflow step marked Claude / person / both, with the reason. |
| 8 | Prepare sensitive data for analysis in line with a policy | 22 | `step-22-governance/work/de-identified/customers-for-analysis.csv`, `work/de-identify-check.md` | **Live** — synthetic Copperleaf data de-identified per the policy route, checked against the rule before use. |

## The two tasks that stay simulated — how they work in Claude

**1. Project with instructions, knowledge and a skill.** In Claude, a project gives a recurring job its own standing instructions and its own knowledge files, so every new thread in that project starts from the same approved record instead of the chat's memory ([8.3 The workspace and the official record](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/configure-the-workspace/)). A skill is a saved set of steps the project can follow for that job; on a plan with the feature you install it in the project's Skills page and it runs the steps itself, which is what step 7's pasted `SKILL.md` simulated.

**2. Connect a workplace data source.** A connector links an approved source (a drive, a database, a live sheet) to the project, so the worker reads the current copy at answer time rather than an uploaded snapshot that goes stale ([8.1 The five places an answer can come from](https://agentfactory.panaversity.org/managing-ai-workers/context-memory-knowledge-and-state/five-places/)). You approve which sources it may read, and answers cite what the connector returned — the reason step 20 labelled its `figures.csv` upload *simulated: snapshot, not live*.

## Gaps and options (for instruction 4's own follow-through)

- Tasks **1 and 2** can only come off *simulated* with a paid plan (project on a folder, connector). On this route they stay simulated; the description above is what the book says the feature does.
- Task **5**'s underlying research could be re-run live if web search is available on the account — the *checking* half, which the guide actually asks about, is already live.
