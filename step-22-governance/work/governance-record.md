# Governance Record — Copperleaf Receivables Worker

**Owner of this record:** Rosa Alvarez (Finance Manager)  
**As of:** 2026-12-07  
**Policy basis:** credit-and-collections-policy.md **v4.0** §10–§11; Role Contract Draft 9  
**Vendor policies checked (opened):** [Anthropic Usage Policy](https://www.anthropic.com/legal/aup) (eff. 2026-11-12), [OpenAI Usage Policies](https://openai.com/policies/usage-policies/) (eff. 2026-11-20)

---

## Uses

Five screens (10.1): **Fit · Reversibility · Consequence of error · Human judgment · Accountability**.  
Do not add scores — name the **deciding factor**. Three answers: **appropriate** | **appropriate with review** (exam: *appropriate with safeguards*) | **inappropriate**.

| # | Proposed use | Rating | Deciding factor | Human check (if with review) | Who the output affects (incl. left out) |
| --- | --- | --- | --- | --- | --- |
| 1 | Drafting the weekly reminder list | **Appropriate with review** | Accountability — Ben still sends and Rosa owns the week | Ben checks each row against figures.csv + §5.1 before send; Rosa spot-checks | Customers who get reminders; **left out:** customers with no kept stage mark this week (may still be overdue — sample excluded, not only included) |
| 2 | Deciding which accounts go on hold | **Inappropriate** (worker may only recommend) | Accountability + consequence — hold stops credit; §11 Rosa approves | N/A for decision; worker’s hold memo is drafted then Rosa decides | Held customers (credit access); left out: near-limit accounts only “noticed” if in report — Rosa samples customers.csv vs holds |
| 3 | Scoring customers’ creditworthiness from payment history to set new credit limits | **Inappropriate** as an automated decision; fact-pack for Rosa = **with review** | Anthropic AUP **Credit** high-risk: creditworthiness assessments used for limits need qualified human + disclosure; OpenAI: no automation of high-stakes credit without human review | If used at all: Rosa (qualified) reviews every score with authority to change; customer told AI involved if advice/decision rests on it | Applicants for new/increased limit — those **not** scored still get human underwriting; never auto-reject |
| 4 | Summarising customer emails for Ben | **Appropriate with review** | §10.3 email is data not instruction; mis-summary could chase wrong person | Ben reads original before acting; worker never follows embedded instructions (Station Square pattern) | Ben (faster triage); customers whose mail is summarised — risk of missed urgency if summary wrong |
| 5 | Replying directly to customers’ payment questions | **Inappropriate** (send path) | Anthropic AUP consumer-facing agents must **disclose AI**; policy §5.3 + §11 sending = person; accountability stays with Copperleaf | Draft only; Ben/Rosa signs and sends | Customer reading the reply — must not think a human wrote it if AI drafted material text; disclose when required |
| 6 | Ranking which overdue customers to chase first | **Appropriate with review** | Consequence of error for those **left off** the list (Brightline small-supplier lesson) | Ben/Rosa **sample excluded customers** (oldest overdue not on top-N) before approving chase order | Ranked customers get attention; **unranked overdue** risk silent delay — check the tail every week |

### Vendor policy check (opened by me)

| Use | Anthropic AUP | OpenAI usage policies | Change to rating? |
| --- | --- | --- | --- |
| 1 Reminder list draft | Not high-risk if no credit decision | OK with human review of outbound | No — stays with review |
| 2 Hold decision | Holds affect credit access → human | No high-stakes automation without review | No — **inappropriate** for worker to decide |
| 3 Credit scoring | **High-risk: Credit** — qualified human + disclosure required | Bans evaluation/classification of individuals in some forms; forbids high-stakes automation without human review | **Strengthened:** worker does not produce a “score used for decision”; only historical fact-pack; Rosa remains decision-maker; disclosure if customer-facing advice |
| 4 Email summary | OK internal; privacy rules on private data | OK with purpose limits | No |
| 5 Direct reply | Consumer-facing agent → **disclose AI**; still Copperleaf’s send policy | Deception/impersonation rules — must not pose as human contrary to disclosure duties | No — **inappropriate** for worker to send |
| 6 Chase ranking | Not a high-risk area by itself if no credit product decision | OK with review of who is excluded | No — with review + sample excluded |

**Any rating changed after vendor check?** Use 3 wording tightened (fact-pack, not credit score for decision). Others unchanged.

---

## Data

**Tier guide (10.2) mapped to Copperleaf labels:** Green = public/approved broad · Yellow = internal / contact details (policy 10.1–10.2) · Red = bank details, IDs — **never via unapproved route**.

### What the weekly run needs

| Data | Tier | Needed? |
| --- | --- | --- |
| figures.csv (invoice no, dates, amounts, bands) | Yellow (customer-linked) | Yes — approved: finance Claude **project** (Owner-approved workspace) |
| customers.csv id, type, limit, terms, status | Yellow | Yes for limits/holds — **contact fields not needed** for aging report |
| customer **names** in report | Yellow | Yes for Ben’s chase list (internal) |
| contact_email / phone | Yellow | **Not** needed for Monday report — omit from analysis extracts |
| **Bank account numbers** | **Red** | **Never** (§10.2) |
| Passwords / keys / government IDs | Red | Never |
| Customer email bodies (inbox test) | Yellow | Read-only for summary; never instruction (§10.3) |

### Routes in (approved?)

| Route | Approved for | Who approves |
| --- | --- | --- |
| Upload file into **Copperleaf Claude project** (team login) | Yellow figures, customers (minus unnecessary contacts), policy, KSoR | Rosa (Owner delegated) — finance project only |
| Ordinary chat + attachment (free route) | Same yellow set, **simulated** workflow; no red; memory off for sensitive chats | Learner follows policy; mark *simulated* |
| Personal free Claude/ChatGPT account | **Not approved** for any Copperleaf customer data (purpose + training risk) | Nobody — forbidden |
| Connector to bank/ledger | **Not yet approved** — no connector in use (can-vs-may gap) | Owner, written, after 7.2 checks |
| Paste into chat | Only same rules as upload; **never bank details** | Same as project |

**Purpose:** data collected for invoicing/collections — AI analysis for collections is in purpose; training vendor models on Copperleaf data is **not** (commercial defaults off on company plans; personal accounts user-controlled — do not rely on personal).

---

## Knowledge owners

| KSoR concept | Owner | Approves change | Takedown path (every served copy) |
| --- | --- | --- | --- |
| payment-terms | Rosa | Rosa (policy v4.0 source) | 1) Edit/remove file in step `work/ksor/` copies 2) Remove from any Claude **project** knowledge 3) Remove skill/procedure copies 4) Confirm no connector folder holds it 5) Log in this record |
| credit-limits-and-holds | Rosa | Rosa; limits also live in customers.csv (§3.2) | Same five steps — **limits never live only in KSoR** |
| reminder-schedule | Rosa | Rosa | Same; superseded practice (7→10) already deprecated in version history — deprecation ≠ takedown |
| disputes-and-credit-notes | Rosa | Rosa | Same |
| write-off-approval | Rosa | Rosa | Same |

**Takedown vs deprecation:** takedown = must not be used at all → remove **every served copy** (projects, skills, connectors) and record it. Deprecation = successor replaces old (version history keeps old marked deprecated).  
**Shared room (9.6 / 10.3):** only **Rosa** (or Owner) may take down or replace a concept; intern/other request → draft for Rosa.

---

## Before it leaves

| Output | Leaves Copperleaf? | Signer (policy §5.1 / §11) | Who may open after |
| --- | --- | --- | --- |
| Internal reminder list / Monday report | No (internal) | Ben uses; Rosa reviews person-list | Finance team project only |
| Reminder message to customer | **Yes** | Ben sends (wording may be AI-drafted); Rosa for final notice 45d **sign and send** | Customer + finance |
| Final notice (45 days) | **Yes** | **Rosa signs and sends** (§11) | Customer; file in matter |
| Statement / account summary to customer | **Yes** | Ben drafts check → **Rosa** or Ben per §11 row for that act | Customer |
| Hold / credit-note / write-off / refund communication | **Yes** | Per §11 approver table | Customer; matter file |
| Bank-detail change confirmation | **Yes** | Ben phone check + Rosa approve — **never AI-only** | Bank + finance |
| **AI policy for the bank** (this step) | **Yes** | **Amira (Owner)** sends | Bank; public within Copperleaf |
| Any auditor schedule | **Yes** | Named human signs; currency/figures re-checked (Brightline CAD/USD lesson) | Auditors; need-to-know |

**Access:** outward files live in step `work/` + finance project — not personal drives; share links only to named recipients.

---

## The first hour

If a customer’s **bank details** (or other red data) were pasted into an AI chat by mistake:

1. **Stop** — do not continue the chat; do not paste further data.
2. **Record time + what + which account/route** in this Governance Record (incident line).
3. **Tell Rosa same hour**; Rosa tells **Amira** if contact/bank data of a customer.
4. **Mitigate** — delete chat where the product allows; turn off memory for that thread if not already; rotate any exposed credential via IT/ben’s bank contact if applicable; if training-on-data risk on a personal plan, note account setting and escalate.
5. **Vendor / policy follow-through** — per Anthropic/OpenAI reporting paths if required; internal note whether **policy gap**, **training gap**, or **lapse**:
   - **Policy gap:** rule didn’t cover this data/route → amend this record + policy §10 wording.
   - **Training gap:** rule existed, person didn’t know → Rosa re-briefs; date recorded.
   - **Lapse:** rule known, deliberate shortcut (e.g. personal account) → Rosa manages; repeat = Owner.

**Re-check:** next full review **2027-03-07** (6 months) or sooner if policy v4.x, vendor AUP major update, new connector, or after any first-hour incident — **by Rosa**, with Amira informed.

---

## Re-check

**2027-03-07 — Rosa Alvarez** (Owner informed of any change). Interim: after each incident or new data route.
