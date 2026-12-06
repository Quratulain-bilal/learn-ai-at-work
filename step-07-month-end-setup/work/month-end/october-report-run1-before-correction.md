# Copperleaf Supply — Month-end receivables report

**Run date:** 2026-11-02
**Inputs:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (Version 4.0), `work/month-end/corrections.csv`
**Policy version:** 4.0

---

## Total open

**36878.25** across 40 open invoices (includes disputed).

## Balances by age

| Band | Amount |
| --- | --- |
| Not yet due | 18028.55 |
| 1-30 | 12441.91 |
| 31-60 | 3908.97 |
| 61-90 | 1414.76 |
| Over 90 | 0.00 |
| **Total excluding disputed** | **35794.19** |
| Disputed (INV-4199, out of bands) | 1084.06 |
| **Total still open** | **36878.25** |

## Unallocated payments (policy §8.1 — never applied by guesswork)

| Payment | Payer | Amount | Reason |
| --- | --- | --- | --- |
| PAY-9040 | Quarry Lane Café | 152.91 | no matching open invoice for payer/reference |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | no matching open invoice for payer/reference |
| PAY-9036 | Station Square Kiosks | 120.00 | overpay or invoice already fully paid |
| PAY-9037 | Riverside Deli | 495.46 | no matching open invoice for payer/reference |
| PAY-9042 | Little Fern Café | 212.40 | no matching open invoice for payer/reference |
| PAY-9039 | Sunny Side Diner | 792.45 | overpay or invoice already fully paid |
| **Total unallocated** | | **2413.22** | |

## Five largest balances vs credit limit

| Customer | Balance | Credit limit | % of limit | Oldest days overdue |
| --- | --- | --- | --- | --- |
| Harbourline Hotels Group (C001) | 10211.79 | 25000.00 | 40.85% | 72 |
| The Lantern Room (C015) | 6484.91 | 7000.00 | 92.64% | 0 |
| Westgate College Catering (C019) | 4699.53 | 15000.00 | 31.33% | 15 |
| Maple Court Care Home (C024) | 2417.84 | 7000.00 | 34.54% | 16 |
| Saltmarsh Inn (C007) | 2157.01 | 10000.00 | 21.57% | 0 |

## Accounts meeting hold rule (policy §4.1)

| Customer | Trigger |
| --- | --- |
| Harbourline Hotels Group (C001) | invoice INV-4141 is 72 days overdue (>60) |

**Hold candidates:** C001. Credit Controller proposes; Finance Manager approves (§4.3).

## Invoices at 45-day final-notice stage (45 ≤ days < 60)

| Invoice | Customer | Days overdue | Open amount |
| --- | --- | --- | --- |
| INV-4161 | Harbourline Hotels Group | 58 | 1115.12 |

---

*DRAFT — a person checks every figure before Rosa sees it. This worker never sends (policy §5.3).*
