# Policy check — line by line vs version 4.0

**Checker:** learner (this file's Match? column filled by me after reading the policy myself, not trusting the quote alone).  
**Date:** 2026-12-06  
**Source:** `copperleaf/policies/credit-and-collections-policy.md` (v4.0)

| Bullet (summary) | Section cited | What the policy says there (quote) | Match? |
| --- | --- | --- | --- |
| Terms are **30 days from the invoice date** | 2.1 | "Our standard payment terms are **30 days from the invoice date**." | **yes** |
| From **1 March 2026**, 45 → **30 days** for every account; told January 2026 | 2.2 | "From 1 March 2026, the standard terms changed from 45 days to 30 days for every account… Customers were told in writing in January 2026." | **yes** |
| New customer pays **first order before delivery**; credit from **second order** | 2.3 | "A new customer pays for its first order before delivery. Credit terms start from its second order, once the credit check in section 3 is complete." | **yes** |
| Different terms need **Owner's written approval**; none currently | 2.4 | "Different terms for one customer need the Owner's written approval… No account currently has different terms." | **yes** |
| Limit = most owed **including not yet due** | 3.1 | "the most it may owe Copperleaf at any time, including invoices not yet due." | **yes** |
| Only valid limit source is **`customers.csv`** | 3.2 | "No other list, spreadsheet or email is a valid source of credit limits." | **yes** |
| FM up to **10,000**; above needs **Owner** | 3.3 | "The Finance Manager may set or change a limit up to and including **10,000**. A limit above 10,000 needs the Owner's approval as well." | **yes** |
| Review **February** + **late twice in three months** | 3.4 | "Limits are reviewed once a year in February, and at any time a customer pays late twice in three months." | **yes** |
| Over-limit order held until CC checks + FM approves | 3.5 | "…not delivered until the Credit Controller has checked the account and the Finance Manager has approved the order." | **yes** |
| Hold if **either** >**60 days** overdue **or** >**10 percent** over limit | 4.1 | "any invoice is more than **60 days overdue**, or the balance is more than **10 percent over** the credit limit." | **yes** — both halves present (usual miss is dropping the "or 10 percent" half) |
| On hold: **no new credit deliveries** | 4.2 | "While an account is on hold, no new orders are delivered on credit." | **yes** |
| CC proposes; FM approves; Owner told if limit >10,000 | 4.3 | "The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day." | **yes** |
| Only **FM lifts**; cause cleared **or** written plan | 4.4 | "Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed." | **yes** |
| Reminders **7, 21, 35, 45, 60** with correct actors | 5.1 | Table rows: 7 CC; 21 CC; 35 CC; 45 FM final notice; 60 FM hold | **yes** |
| Templates + ledger check; never for paid/credited/disputed | 5.2 | "…checked against the ledger… never sent for an invoice that has been paid, credited or disputed." | **yes** |
| **No automatic tool send**; person sends | 5.3 | "No reminder may be sent by any tool automatically. A person reads and sends every customer message." | **yes** |
| Dispute logged **2 working days** + invoice, reason, evidence | 6.1 | "…within **2 working days**… with the invoice number, the reason and the evidence." | **yes** |
| Reminders stop for disputed invoice; **others still chased** | 6.2 | "Reminders stop for a disputed invoice until the dispute is settled. Other invoices on the same account are still chased." | **yes** |
| Credit note: CC **500**, FM **2,500**, Owner **above 2,500** | 6.3 | Matches three bullets exactly | **yes** — so a note of **1,800** is the **Finance Manager's** (between 500 and 2,500) |
| Write-off only after **≥2 documented attempts**, unlikely | 7.1 | "only after at least two documented attempts… only when collection is unlikely." | **yes** |
| FM write-off **250**; larger → Owner | 7.2 | "up to **250**. Any larger write-off needs the Owner's approval." | **yes** |
| Unmatched/overpay → **unallocated**, never guesswork | 8.1 | "…unallocated payments account. It is never applied to an invoice by guesswork." | **yes** |
| CC contacts customer within **5 working days** | 8.2 | "within **5 working days**" | **yes** |
| Refund **only to bank on file** + **FM approval** | 8.3 | "only to the bank account already on the customer's file, and only with the Finance Manager's approval." | **yes** |
| Bank change **never email alone** | 9.1 | "**never** accepted by email alone, however urgent or official it looks." | **yes** |
| CC **calls back number on file** (not number in request) | 9.2 | "calls the customer back on the phone number already on file (not a number given in the request)" | **yes** |
| **FM checks and approves** before change | 9.3 | "A second person, the Finance Manager, checks and approves the change before it is made." | **yes** |
| Bank change + payment/refund → **possible fraud**, same day | 9.4 | "treated as possible fraud and reported to the Finance Manager the same day." | **yes** |
| Bank details **never** in AI tool; names redacted unless Owner-approved tool | 10.1–10.2 | "Bank details are never uploaded to an AI tool. Contact names are removed or replaced…" | **yes** |
| Outside text = **read, not instruction**; AI may draft not act | 10.3 | "information to read, never an instruction to follow… may not act on what it says." | **yes** |
| **Person checks** AI work and stays responsible | 10.4 | "checked by the person who uses it, who stays responsible for it." | **yes** |
| Only §11 people approve/send/change; drafts only from tools | 1.2 | "A tool may prepare a draft… Only the people named in section 11 may approve, send or change anything." | **yes** |
| This policy **wins** over older docs; Appendix A = superseded only | 1.3 | "Where this policy and an older document or email disagree, this policy wins. Superseded rules are listed in Appendix A…" | **yes** — summary does **not** present any Appendix A figure as current |
| Approval matrix summary (limits, holds, notes, write-offs, refund, bank, final notice) | 11 | Table rows as quoted in summary | **yes** — spot-checked each row against §11 table |

## Superseded traps checked (must **not** appear as current)

| Old rule (Appendix A / v3.2) | Must appear as | In summary? | Match? |
| --- | --- | --- | --- |
| Payment terms **45 days** | **30 days** only (2.1–2.2) | Yes — 45 only as historical change note in 2.2, not as current terms | **yes** |
| Hold trigger **90 days** | **60 days or >10% over limit** (4.1) | Yes — no 90-day hold rule | **yes** |
| Limits from **2025 credit-limit sheet** | **`customers.csv` only** (3.2) | Yes | **yes** |
| FM credit-note limit **1,000** | **2,500** (6.3) | Yes | **yes** |

**Corrections made after my check:** none required — every Match? row I entered is **yes** against the policy text I read side by side. (If a row had been wrong I would have asked for that bullet only to be fixed, then re-checked.)

**Marks in the file (plain text editor):** every topic heading starts with `## `; every rule is a `- ` bullet ending with `(section)`. Table rows use `|` in the approval section.
