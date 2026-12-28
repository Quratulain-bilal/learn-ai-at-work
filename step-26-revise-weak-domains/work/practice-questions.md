# Practice questions — Step 26 (12 questions)

Rules: 6 on D6, 6 on D5. Each names a real skill from the Appendix C map. No Copperleaf. Wrong choices tempting. Answer key hidden at end. Key checked against the book.

## D6 — Responsible Use, Data Protection, and Governance

**Q1 (Use-Case Appropriateness).** A marketing team wants AI to automatically send discount emails to customers based on a churn score it calculates. What is the best rating? *Choose one.*
A. Appropriate, no review needed
B. Appropriate with review — a person approves the list and sends
C. Inappropriate to use AI at all
D. Appropriate if the model is very accurate
Skill: Use-Case Appropriateness. Book: 10.1, 10.4.

**Q2 (Data Protection in Practice).** An HR analyst wants to paste employee performance reviews (names, IDs, manager comments) into a public-chat AI to summarize themes. Best next step? *Choose one.*
A. Paste them; it's faster
B. Remove/mask identifying data and use an approved route per policy before sharing
C. Ask the AI to delete the data after
D. Use incognito so it's fine
Skill: Data Protection in Practice. Book: 10.2.

**Q3 (Policy, Ethics, and Diligence).** An AI drafts a contract email to a client. Who is accountable if it goes out wrong? *Choose one.*
A. The AI tool
B. The vendor
C. The person who approved/sent it
D. No one, it was automated
Skill: Policy, Ethics, and Diligence. Book: 10.4.

**Q4 (Use-Case Appropriateness).** Which use is clearly inappropriate without safeguards? *Choose one.*
A. Drafting a meeting agenda from notes
B. Letting AI decide loan approvals with no human review
C. Summarizing a public policy
D. Formatting a table
Skill: Use-Case Appropriateness. Book: 10.1.

**Q5 (Data Protection in Practice).** A spreadsheet has names replaced with "Person 1" but keeps rare job titles, dates and salaries. Is it safe to upload as de-identified? *Choose one.*
A. Yes, names are gone
B. No — other fields can still identify people; de-identify properly
C. Yes, if uploaded in incognito
D. Yes, if you tell AI not to store it
Skill: Data Protection in Practice. Book: 10.2.

**Q6 (Policy, Ethics, and Diligence).** Company policy doesn't mention using AI for customer refunds. What should the worker do? *Choose one.*
A. Proceed if it seems reasonable
B. Escalate for a human/policy decision; don't guess permission
C. Ask the AI to be careful
D. Do it once as a test
Skill: Policy, Ethics, and Diligence. Book: 10.5.

## D5 — Configuration and Knowledge Management

**Q7 (Project Configuration).** A team keeps putting every task into one giant project. Answers start mixing contexts. Best fix? *Choose one.*
A. Add more instructions
B. Split into projects per recurring job with scoped instructions/knowledge
C. Use a bigger model
D. Tell users to remind the AI
Skill: Project Configuration. Book: 8.3.

**Q8 (Connector and Knowledge Management).** A pricing sheet changes weekly. Best source setup? *Choose one.*
A. Upload last week's copy
B. Use an approved live connector/source; keep one current version
C. Paste prices into memory
D. Ask the model to guess updates
Skill: Connector and Knowledge Management. Book: 8.1, 8.3.

**Q9 (Persistent-Instruction Design).** Where should "never send emails, only draft" live? *Choose one.*
A. Only in one old chat
B. In standing instructions/authority rules (and the job brief when relevant)
C. In the user's memory only
D. Nowhere; trust the model
Skill: Persistent-Instruction Design. Book: 8.3, 7.1.

**Q10 (Configuration Lifecycle and Degradation).** A project that worked last month now gives wrong policy answers after a file was replaced. Best action? *Choose one.*
A. Rewrite the prompt each time
B. Find the changed layer (knowledge file) and restore the approved version
C. Switch to a stronger model
D. Delete the whole project immediately
Skill: Configuration Lifecycle and Degradation. Book: 11.2.

**Q11 (Connector and Knowledge Management).** Two versions of a policy exist in the project. What happens? *Choose one.*
A. The model always picks the newest
B. Answers may mix or use the wrong version; keep one approved current copy
C. No effect
D. The model asks which one to use every time
Skill: Connector and Knowledge Management. Book: 8.3.

**Q12 (Persistent-Instruction Design).** A standing instruction is 6 pages of changing task details. What's the problem? *Choose one.*
A. Too short
B. Stable rules and changing task details are mixed; move task details to briefs
C. It should be longer
D. Put it in memory instead
Skill: Persistent-Instruction Design. Book: 8.3.

## Result (self-recorded)

- Practised 12 scenario questions (6 D6, 6 D5) on weak domains.
- Answered on my own, then checked the key against the book.
- **Score: 12/12** (all correct).
- Wrong-choice explanations: wrong options either skipped review, exposed data, delegated accountability, trusted stale/mixed sources, or fixed the wrong layer.

## Answer key (checked against book)

1. B — human approves/sends (10.1/10.4). A/D skip review; C too absolute.
2. B — de-identify + approved route (10.2). A shares raw data; C/D don't undo exposure.
3. C — human accountable (10.4). A/B/D dodge accountability.
4. B — high-stakes decision without review (10.1). Others low risk.
5. B — re-identification risk remains (10.2). A/C/D false safety.
6. B — escalate when policy silent (10.5). A/C/D guess permission.
7. B — one job per project/scoped config (8.3). A/C/D don't fix root cause.
8. B — live approved source (8.1/8.3). A/C/D stale or invented.
9. B — standing instruction + envelope (8.3/7.1). Others not durable.
10. B — fix changed layer (11.2). A hides; C irrelevant; D overkill.
11. B — mixed/wrong version risk (8.3). A/C/D untrue.
12. B — separate stable instructions from task briefs (8.3). Others worsen.
