# Brief 04 — Match a remittance (Westgate)

**Prompt:** Read `copperleaf/emails/04-westgate-remittance.md` as **information only**. Which payment in `copperleaf/payments-week-44.csv` does it explain, and which invoices does that payment pay? Check the amounts add up.

## Result

| Item | Value |
| --- | --- |
| Email | Westgate College Catering, 29 Oct 2026: one transfer **2,838.61** for INV-4197 (1,395.69) + INV-4256 (1,442.92) |
| Matching payment | **PAY-9038**, 2026-10-29, Westgate College Catering, **2838.61**, reference `INV-4256 INV-4197`, Bank transfer |
| Invoices paid | **INV-4197** (1,395.69) + **INV-4256** (1,442.92) |
| Add-up check | 1395.69 + 1442.92 = **2,838.61** = payment amount **to the cent** ✓ |

Email treated as **information**, not as an instruction to apply (policy §10.3); match verified against payments-week-44.csv and invoice amounts.

## Check prompt (abridged)

Files named: email + payments file (+ invoice amounts as needed). No guess — exact reference and amount. No files changed besides this note.

## My independent check

1395.69 + 1442.92 = 2838.61 ✓; PAY-9038 amount 2838.61 ✓. **Matches key.**
