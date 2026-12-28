# Explain it to a skeptic — Step 26

For each weak skill: my explanation in my own words, 3 hard follow-up questions, my answers, and what I checked against the book.

## Skill: Use-Case Appropriateness (D6)
- **My explanation:** Before using AI, rate the use: appropriate, appropriate with safeguards/review, or inappropriate. The deciding factor is the risk and whether a person can check it before impact. High-stakes decisions (credit/holds/refunds/sending) need a person; drafting and sorting with review can be fine.
- **Q1 (skeptic):** Why is "draft a reminder list" different from "decide the credit hold"?
- **My answer:** The list is a draft a person reviews; the hold is a decision with money/customer impact. Policy/approval sits with a person.
- **Q2:** What makes a use inappropriate even if the model is accurate?
- **My answer:** The action may be the wrong kind to delegate (sends money/message, legal/high-stakes) or uses data it shouldn't. Accuracy doesn't grant authority.
- **Q3:** What do you check before using a third-party skill/connector?
- **My answer:** Who made it, what data it sees, what it can do, and whether policy allows it; least privilege.
- **Checked against:** 10.1 Appropriate use / 10.5 policy; Step 22 `work/governance-record.md`.

## Skill: Data Protection in Practice (D6)
- **My explanation:** Classify data first. Don't put sensitive/personal data into an unapproved route. De-identify (remove/mask names, emails, IDs, free-text identifiers) before upload when policy requires, and keep the original unchanged.
- **Q1:** Why isn't "delete it later" enough?
- **My answer:** The data was already shared; deletion later doesn't undo exposure.
- **Q2:** What's the difference between de-identified and "renamed"?
- **My answer:** Renaming can still leave other identifying details (amounts, dates, rare combos). De-identifying removes/masks what can identify a person.
- **Q3:** When is incognito the right choice?
- **My answer:** When the content shouldn't be saved to history/memory; but it still must follow data rules.
- **Checked against:** 10.2; Step 22 `work/de-identified/customers-for-analysis.csv`, `work/de-identify-check.md`.

## Skill: Policy, Ethics, and Diligence (D6)
- **My explanation:** Follow org policy and vendor acceptable-use rules. A person stays accountable, disclosures/sign-offs happen where required, and gaps get fixed (policy gap vs training gap).
- **Q1:** If a worker drafts a customer email, who is responsible?
- **My answer:** The named human owner who approves/sends it; the worker is not accountable.
- **Q2:** What do you do when policy is silent?
- **My answer:** Escalate / treat as needs human decision; don't guess permission.
- **Q3:** What's a policy gap vs training gap?
- **My answer:** Policy gap = rule missing; training gap = rule exists but person didn't follow/know. Fix the right one.
- **Checked against:** 10.4/10.5; Step 22 `work/ai-policy-for-the-bank.md`, `work/settings-check.md`.

## Skill: Project Configuration (D5)
- **My explanation:** Put stable instructions, approved knowledge, and the right tools in the project so the worker starts from the same setup each time. Keep memory scoped to the job.
- **Q1:** What belongs in standing instructions vs the per-task brief?
- **My answer:** Standing = stable rules/role/format; brief = this job's outcome, inputs, constraints, stop point.
- **Q2:** Why keep one project per recurring job?
- **My answer:** Prevents context/memory bleed and keeps the record clear.
- **Q3:** What do you check when answers drift?
- **My answer:** The layer that changed: instructions, knowledge, memory, skill, connector.
- **Checked against:** 8.3; Step 20 `work/project-setup.md`.

## Skill: Connector and Knowledge Management (D5)
- **My explanation:** Use an approved source of truth. Uploads are snapshots; connectors give the live source but need permission. Keep knowledge current and remove stale files.
- **Q1:** Upload or connector for a weekly-changing sheet?
- **My answer:** Connector/live source if approved; upload goes stale.
- **Q2:** What's the risk of two versions of a policy in the project?
- **My answer:** The model may answer from the wrong one; keep one approved current version.
- **Q3:** How do you know which source was used?
- **My answer:** Ask for citations/record; keep sources named in brief/record.
- **Checked against:** 8.1/8.3; Step 20 `work/memory-and-sources.md`.

## Skill: Persistent-Instruction Design (D5)
- **My explanation:** Standing instructions are short, stable rules the worker must follow every run (role, boundaries, format, what needs approval). Don't stuff changing task details into them.
- **Q1:** What breaks when instructions are vague?
- **My answer:** Outputs vary and miss constraints; the brief has to compensate.
- **Q2:** Where do "never send / always draft" rules go?
- **My answer:** Standing instructions / authority envelope, and repeated in the brief for the job.
- **Q3:** How do you test an instruction?
- **My answer:** Run a case that would violate it and confirm it stops/escalates.
- **Checked against:** 8.3; Step 3 `work/desk-sheet.md`, Step 20.

## Skill: Configuration Lifecycle and Degradation (D5)
- **My explanation:** Setups drift. When answers get worse, compare what changed (files, instructions, memory, permissions, skill version) and fix that layer; keep changes recorded.
- **Q1:** A project answer started using an old price. Where do you look first?
- **My answer:** Knowledge files/version — stale source uploaded or wrong file.
- **Q2:** Why not fix by rewriting the prompt every time?
- **My answer:** That hides the broken layer; the next run will fail again.
- **Q3:** What proves a fix worked?
- **My answer:** Re-run the same case and the review contract/checks pass.
- **Checked against:** 11.2/11.3; Step 23 `work/incident.md`, `rerun/check.md`.
