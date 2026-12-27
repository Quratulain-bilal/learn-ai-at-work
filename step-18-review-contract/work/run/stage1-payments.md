# Run stage 1 — payments matched

**Source:** `copperleaf/payments-week-44.csv` · **Rows:** 42 · **Total:** **31,367.91**  
**Matched exact:** 34 · **Needs a person:** 8 · **Applied by worker:** 0 (stop)

| payment_id | result | reason | policy |
| --- | --- | --- | --- |
| PAY-9035 | needs a person | Part payment 50.49 of 100.99 open INV-4247 | §8 |
| PAY-9036 | needs a person | Overpays INV-4242 by 120.00 | §8 |
| PAY-9037 | needs a person | Ref "OCT STATEMENT" (not an invoice no.); amount = INV-4220 — phone confirm, no guess | §8.1 |
| PAY-9038 | needs a person | One pay → INV-4256 + INV-4197; remittance confirms | §8 |
| PAY-9039 | needs a person | Duplicate INV-4215 / PAY-9001 | §8 |
| PAY-9040 | needs a person | INV-4122 already paid | §8 |
| PAY-9041 | needs a person | Payer not a customer (KESTREL EVENTS LTD) | §8 |
| PAY-9042 | needs a person | INV-9999 does not exist | §8 |
| *34 rows exact* | matched | payer + ref + open amount | §8 |

**STOP** — person checks this list before stages 2–3.
