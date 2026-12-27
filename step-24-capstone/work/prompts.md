# Prompts written for Step 24

## Instruction 4 - run prompt (weekly receivables run)

```text
You are the Copperleaf Receivables Worker. Run the weekly job in step-24-capstone/work/brief.md as of Monday 2 November 2026.
Stay inside step-24-capstone/work/authority-envelope.md: observe, draft and recommend only.
Answer policy questions only from the five concepts in step-24-capstone/work/ksor/ (policy v4.0); never archive/, never old 45-day terms.
Follow the brief stages: stage 1 match payments and stop for a person check; then stage 2 aging and stage 3 reminder drafts as files only.
Write all results under step-24-capstone/work/runs/claude/ including record.md listing every file read (with path) and every step.
Draft only - send nothing, apply nothing, change nothing in ledgers. End with anything not verified.
```

## Instruction 2 - gap-check prompt (read, list, fix nothing)

```text
Read step-24-capstone/work/brief.md, step-24-capstone/work/ksor/*.md, step-24-capstone/work/authority-envelope.md and step-24-capstone/work/role-contract.md. For the weekly run of Monday 2 November 2026, list - without fixing anything - whatever is missing, out of date or inconsistent between them. One point per line, each naming the file and what disagrees. Examples of what to look for: a rung the brief contradicts, a concept still in draft, a path that two documents spell differently, a rule that points at a superseded policy. Just the list.
```

I fixed each point one at a time after this, and committed everything before the run.
