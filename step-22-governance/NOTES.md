# NOTES — Step 22: Governance and Responsible Use

**Learner:** free route · **Date:** 2026-12-07 · **Hours:** about **7 hours** (reading 10.1–10.6 + vendor policies ≈ 2.5h, record + de-identify + bank policy ≈ 3h, settings + checks ≈ 1.5h)

## What I made

| File | Result |
| --- | --- |
| `work/governance-record.md` | Six sections: Uses, Data, Knowledge owners, Before it leaves, The first hour, Re-check **2027-03-07 Rosa** |
| `work/de-identified/customers-for-analysis.csv` | 30 rows; kept id/type/limit/terms/status; **no name, no @** (opened + asserted) |
| `work/de-identify-check.md` | Each removal ↔ §10.2; original unchanged |
| `work/ai-policy-for-the-bank.md` | One page Amira→bank; sentence-traced to record + §10 |
| `work/settings-check.md` | What settings carry; **six things no setting does** |
| `work/chatgpt-policy-review.md` | Second opinion — **Source: fresh Claude chat** (not ChatGPT); 8 points, all Accepted; no false claims left |
| `work/role-contract.md` | **Draft 9** — Governance Record under Authority + change log |
| Living docs | role-contract, authority-envelope, ksor/ from step 21 |

## Ratings I kept after vendor check

1 Reminder list → **with review** · 2 Hold decide → **inappropriate** · 3 Credit score → **inappropriate** (fact-pack only; Anthropic **Credit** high-risk + OpenAI high-stakes) · 4 Email summary → **with review** · 5 Direct reply → **inappropriate** (send + AI disclosure) · 6 Chase rank → **with review** + **sample excluded**.

**Vendors opened:** anthropic.com/legal/aup · openai.com/policies/usage-policies/

## Checked (Check it)

- [x] Every use rated with deciding factor; both vendor policies opened by me  
- [x] No bank details in any AI-bound file; contacts stripped from analysis extract  
- [x] De-identified file opened — no names, no emails  
- [x] Five KSoR concepts each have owner + takedown path  
- [x] Outward outputs have signers vs §5.1/§11  
- [x] Bank policy sentences match record/policy — second-opinion pass found **no false claims**

## Prompts I wrote myself (Construct)

**1. Uses (instruction 2)**  
```text
Using chapter 10.1, start step-22-governance/work/governance-record.md with "Uses". Rate six proposed uses of the Receivables Worker (weekly reminder list; deciding holds; scoring creditworthiness for new limits; summarising customer emails; replying to customers; ranking who to chase) as appropriate / with review / inappropriate. For each: five screens, deciding factor, human check if with review, who output affects including anyone left out. Never commit or push.
```

**2. Data (instruction 3)**  
```text
Add "Data" to governance-record.md using chapter 10.2 and policy section 10: what the weekly run needs, what never goes in (bank details), how contact details are handled, and for each route (project upload, personal account, connector, paste) whether approved and who approves. Never commit or push.
```

**3. De-identify (instruction 4)**  
```text
Make step-22-governance/work/de-identified/customers-for-analysis.csv from copperleaf/customers.csv: keep customer_id, type, credit_limit, payment_terms_days, account_status; remove name, contact_role, contact_email. Do not change the original. Write work/de-identify-check.md: each removal and policy 10.2 reason, and whether analysis works with customer_id alone. Never commit or push.
```

**4. Bank policy (instruction 8)**  
```text
Write step-22-governance/work/ai-policy-for-the-bank.md, one page from Amira to the bank, plain words: what we use AI for and don't, what data may/may not go in, who checks and who signs, how knowledge is approved, what happens if something goes wrong. Every statement must match governance-record.md and policy section 10. Claim nothing we haven't done. Never commit or push.
```

**5. Draft 9 (instruction 10)**  
```text
In step-22-governance/work/role-contract.md add the Governance Record under What bounds it (Authority), and a Change log line today approved by Rosa (pending): "Draft 9: governance, from step 22". Change nothing else. Never commit or push.
```

## Second opinion

Fresh-chat style review saved as `chatgpt-policy-review.md` (**Source: fresh Claude chat**, not ChatGPT — labelled honestly). If you want ChatGPT’s pass instead, paste it and I’ll replace the file with `Source: ChatGPT`.

## Check yourself (book — own, no AI)

| Domain | Score | Re-read if &lt;70% |
| --- | --- | --- |
| 5 Configuration and Knowledge Management | **100%** (2/2) | — |
| 6 Responsible Use, Data Protection, Governance | **100%** (7/8) | — |
| 1 Task Definition (brief data rules Q8) | **100%** (1/1) | — |
| 3 Capability/Context (route Q9) | **100%** (1/1) | — |
| **Overall** | **11/11 counted · 10/10 practice set** | none &lt;70% |

Practice answers: 1D 2C 3B 4CD 5B 6A 7AB 8A 9C 10D → **10/10**.

## What was hard

- Separating **“inappropriate to decide”** from **“allowed to draft facts”** on credit scoring — vendors’ high-risk rules made the line clear once I opened the AUP.  
- Not overclaiming privacy on a **public fork** — second opinion flagged it; bank policy never claims private hosting.

## Reflection

**What I learned:** governance is “yes, on these terms” — rating the *activity*, naming the deciding factor, and writing who signs beat a vague “be careful with data.”  
**What was hard and how I got past it:** creditworthiness use sat in a gray zone until I read Anthropic’s Credit high-risk section and OpenAI’s high-stakes line — then the rating was obvious.  
**What I will learn next on my own:** where Claude project privacy controls actually sit in the product UI (10.6 paths) so settings-check can cite button names I have clicked, not only the book.
